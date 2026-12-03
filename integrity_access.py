"""Data-integrity and access-control demonstrations.

Usage:  python integrity_access.py

Requires the 100k dataset to be loaded (orders_100k) and MongoDB running with
authentication enabled and the limited `bench_user` (see README).

Part 1 (integrity): unique index on order_id.
  - insert cost with a normal index vs a unique index on order_id
  - a duplicate insert is rejected (DuplicateKeyError, code 11000)
Part 2 (access control): what the limited user can and cannot do.
  - allowed: create index / read / write inside `bench`
  - denied:  access to another database, creating users, unauthenticated access

Outputs: results/integrity.csv, results/access_control.csv (also printed).
"""
import csv
import statistics

from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError, OperationFailure
from pymongo.uri_parser import parse_uri

from common import (DB_NAME, MONGO_URI, RESULTS_DIR, delete_inserted,
                    fresh_copy, get_db, load_insert_batch, timed_insert)

SIZE = "100k"
TRIALS = 5


def integrity(db):
    src = db[f"orders_{SIZE}"]
    scratch = db["integrity_test"]
    scratch.drop()
    list(src.aggregate([{"$out": "integrity_test"}]))  # server-side copy
    base = load_insert_batch(SIZE)
    rows = []

    for label, kwargs in (("non_unique_index", {}), ("unique_index", {"unique": True})):
        scratch.drop_indexes()
        scratch.create_index([("order_id", 1)], **kwargs)
        times = []
        for _ in range(TRIALS):
            docs = fresh_copy(base)
            times.append(timed_insert(scratch, docs))
            delete_inserted(scratch, docs)
        rows.append([label, "insert_10k_seconds_median",
                     f"{statistics.median(times):.4f}"])

    # Duplicate rejection under the unique index.
    existing = scratch.find_one({}, {"_id": 0})
    try:
        scratch.insert_one(dict(existing))
        outcome = "ACCEPTED (unexpected)"
    except DuplicateKeyError as e:
        outcome = f"REJECTED code={e.code}"
    rows.append(["unique_index", "duplicate_order_id_insert", outcome])
    scratch.drop()
    return rows


def attempt(label, fn):
    try:
        fn()
        return [label, "ALLOWED", ""]
    except OperationFailure as e:
        code_name = (e.details or {}).get("codeName", "")
        return [label, "DENIED", f"code={e.code} {code_name}"]
    except Exception as e:  # noqa: BLE001 - report anything else verbatim
        return [label, "ERROR", f"{type(e).__name__}: {e}"]


def access_control(db):
    client = db.client
    rows = []
    t = db["access_test"]
    rows.append(attempt("insert into bench.access_test", lambda: t.insert_one({"x": 1})))
    rows.append(attempt("create index on bench.access_test", lambda: t.create_index("x")))
    rows.append(attempt("read bench.access_test", lambda: list(t.find({}))))
    rows.append(attempt("insert into other_db.test",
                        lambda: client["other_db"]["test"].insert_one({"x": 1})))
    rows.append(attempt("read other_db.test",
                        lambda: list(client["other_db"]["test"].find({}))))
    rows.append(attempt("create user in bench",
                        lambda: db.command("createUser", "tmp_user", pwd="x", roles=[])))

    host, port = parse_uri(MONGO_URI)["nodelist"][0]
    anon = MongoClient(host, port, serverSelectionTimeoutMS=5000)
    rows.append(attempt("unauthenticated read of bench.orders_100k",
                        lambda: list(anon[DB_NAME]["orders_100k"].find({}).limit(1))))
    t.drop()
    return rows


def main():
    RESULTS_DIR.mkdir(exist_ok=True)
    db = get_db()

    irows = integrity(db)
    with open(RESULTS_DIR / "integrity.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["configuration", "measure", "value"])
        w.writerows(irows)
    print("--- Integrity ---")
    for r in irows:
        print(*r, sep=" | ")

    arows = access_control(db)
    with open(RESULTS_DIR / "access_control.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["action_as_bench_user", "result", "detail"])
        w.writerows(arows)
    print("\n--- Access control (as bench_user) ---")
    for r in arows:
        print(*r, sep=" | ")


if __name__ == "__main__":
    main()
