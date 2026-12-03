"""Shared configuration for the MongoDB indexing benchmark.

Override anything with environment variables, e.g.
    export MONGO_URI="mongodb://bench_user:bench_pass@localhost:27017/bench?authSource=bench"
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"

MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb://bench_user:bench_pass@localhost:27017/bench?authSource=bench",
)
DB_NAME = os.environ.get("MONGO_DB", "bench")
SEED = int(os.environ.get("BENCH_SEED", "42"))

SIZES = {"100k": 100_000, "1m": 1_000_000, "5m": 5_000_000}

STATUSES_OTHER = ["pending", "shipped", "cancelled"]
N_CATEGORIES = 20

# name -> (key spec, createIndex kwargs). None = no index (baseline).
INDEX_CONFIGS = {
    "none": None,
    "single": ([("user_id", 1)], {}),
    "compound": ([("category", 1), ("status", 1), ("price", 1)], {}),
    "text": ([("description", "text")], {"default_language": "none"}),
    "hashed": ([("user_id", "hashed")], {}),
    "partial": (
        [("price", 1)],
        {"partialFilterExpression": {"status": "active"}},
    ),
}


def collection_name(size_label: str) -> str:
    return f"orders_{size_label}"


def data_paths(size_label: str):
    base = DATA_DIR / size_label
    return base / "orders.jsonl", base / "insert_batch.jsonl", base / "meta.json"


def load_meta(size_label: str) -> dict:
    return json.loads(data_paths(size_label)[2].read_text())


def get_db():
    from pymongo import MongoClient

    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    return client[DB_NAME]


# ---- helpers shared by the write-side experiments --------------------------
CHUNK = 1000  # documents per insert_many call in the insert tests


def load_insert_batch(size_label: str):
    """Documents from insert_batch.jsonl with created_at converted to a date."""
    import datetime as dt

    docs = []
    with data_paths(size_label)[1].open() as f:
        for line in f:
            d = json.loads(line)
            d["created_at"] = dt.datetime.fromtimestamp(d["created_at"], dt.timezone.utc)
            docs.append(d)
    return docs


def fresh_copy(docs):
    """Copy docs with new ObjectIds so they can be inserted again and later
    deleted through the always-present _id index (cheap cleanup)."""
    from bson import ObjectId

    return [{**d, "_id": ObjectId()} for d in docs]


def timed_insert(coll, docs):
    """Insert docs in CHUNK-sized insert_many calls; return elapsed seconds."""
    import time

    t0 = time.perf_counter()
    for i in range(0, len(docs), CHUNK):
        coll.insert_many(docs[i:i + CHUNK], ordered=True)
    return time.perf_counter() - t0


def delete_inserted(coll, docs):
    ids = [d["_id"] for d in docs]
    for i in range(0, len(ids), 5000):
        coll.delete_many({"_id": {"$in": ids[i:i + 5000]}})


def secondary_index_bytes(coll):
    s = next(coll.aggregate([{"$collStats": {"storageStats": {}}}]))["storageStats"]
    return sum(v for k, v in s["indexSizes"].items() if k != "_id_")


def drop_secondary_indexes(coll):
    for ix in list(coll.list_indexes()):
        if ix["name"] != "_id_":
            coll.drop_index(ix["name"])
