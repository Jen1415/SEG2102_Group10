"""Experiment A (read side): query latency, index size and explain() stats
for each index configuration on one dataset size.

Usage:
    python bench_read.py --size 100k                      # all configs, defaults
    python bench_read.py --size 1m --configs none single  # a subset
    python bench_read.py --size 100k --reps 10 --trials 2 # quick pilot

For each configuration the script: drops all secondary indexes, builds the
index (timed), records index size, runs explain("executionStats") once per
query, then times `reps` executions per query for each of `trials` trials
(after warm-up). Queries are fully fetched client-side (list(cursor)), so
latency includes deserialisation. Query parameters are seeded and identical
across configurations.

Outputs (results/):
    read_<size>.csv     one row per timed execution
    explain_<size>.csv  one row per (config, query)
    build_<size>.csv    one row per config (build time, index size)
"""
import argparse
import csv
import random
import statistics
import time
from collections import defaultdict

from common import (INDEX_CONFIGS, RESULTS_DIR, SIZES, collection_name,
                    get_db, load_meta)

# name -> filter builder. Q3 needs a text index and is skipped otherwise.
QUERIES = {
    "Q1_user_eq": lambda p: {"user_id": p["user_id"]},
    "Q2_cat_status_price": lambda p: {
        "category": p["category"], "status": "shipped",
        "price": {"$gte": p["price_lo"], "$lt": p["price_lo"] + 10}},
    "Q3_text": lambda p: {"$text": {"$search": p["word"]}},
    "Q4_user_range": lambda p: {
        "user_id": {"$gte": p["uid_lo"], "$lt": p["uid_lo"] + 10}},
    "Q5_active_price": lambda p: {
        "status": "active",
        "price": {"$gte": p["price_lo"], "$lt": p["price_lo"] + 5}},
}


def make_params(meta, qname, trial, rep):
    """Deterministic parameters: same (query, trial, rep) -> same values."""
    rng = random.Random(f"{meta['seed']}-{qname}-{trial}-{rep}")
    n_users = meta["n_users"]
    return {
        "user_id": rng.randint(1, n_users),
        "category": rng.choice(meta["categories"]),
        "price_lo": round(rng.uniform(1, 985), 2),
        "word": rng.choice(meta["vocab"]),
        "uid_lo": rng.randint(1, max(n_users - 10, 1)),
    }


def runnable(qname, cfg):
    return not (qname == "Q3_text" and cfg != "text")


def collect_stages(node, stages, index_names):
    """Walk an explain plan tree (classic or SBE `queryPlan`) top-down."""
    if not isinstance(node, dict):
        return
    if "stage" in node:
        stages.append(node["stage"])
    if "indexName" in node:
        index_names.append(node["indexName"])
    for key in ("inputStage", "queryPlan", "thenStage", "elseStage"):
        if key in node:
            collect_stages(node[key], stages, index_names)
    for child in node.get("inputStages", []):
        collect_stages(child, stages, index_names)


def explain_query(db, coll_name, flt):
    out = db.command({"explain": {"find": coll_name, "filter": flt},
                      "verbosity": "executionStats"})
    stages, index_names = [], []
    collect_stages(out["queryPlanner"]["winningPlan"], stages, index_names)
    es = out["executionStats"]
    return {
        "plan": ">".join(stages),
        "index_used": ",".join(dict.fromkeys(index_names)),
        "collscan": "COLLSCAN" in stages,
        "execution_ms": es["executionTimeMillis"],
        "keys_examined": es["totalKeysExamined"],
        "docs_examined": es["totalDocsExamined"],
        "n_returned": es["nReturned"],
    }


def index_stats(coll):
    s = next(coll.aggregate([{"$collStats": {"storageStats": {}}}]))["storageStats"]
    secondary = sum(v for k, v in s["indexSizes"].items() if k != "_id_")
    return secondary, s["size"], s["storageSize"]


def drop_secondary_indexes(coll):
    for ix in list(coll.list_indexes()):
        if ix["name"] != "_id_":
            coll.drop_index(ix["name"])


def p95(values):
    values = sorted(values)
    return values[min(len(values) - 1, int(round(0.95 * (len(values) - 1))))]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", required=True, choices=SIZES.keys())
    ap.add_argument("--configs", nargs="+", default=list(INDEX_CONFIGS),
                    choices=INDEX_CONFIGS.keys())
    ap.add_argument("--reps", type=int, default=30, help="timed runs per trial")
    ap.add_argument("--warmup", type=int, default=5)
    ap.add_argument("--trials", type=int, default=5)
    ap.add_argument("--scan-reps", type=int, default=5,
                    help="timed runs per trial when the plan is a COLLSCAN")
    ap.add_argument("--scan-warmup", type=int, default=1)
    args = ap.parse_args()

    meta = load_meta(args.size)
    db = get_db()
    coll = db[collection_name(args.size)]
    count = coll.estimated_document_count()
    if count != meta["size"]:
        raise SystemExit(f"{coll.name} has {count:,} docs, expected "
                         f"{meta['size']:,}. Run load.py first.")

    RESULTS_DIR.mkdir(exist_ok=True)
    read_f = open(RESULTS_DIR / f"read_{args.size}.csv", "w", newline="")
    expl_f = open(RESULTS_DIR / f"explain_{args.size}.csv", "w", newline="")
    build_f = open(RESULTS_DIR / f"build_{args.size}.csv", "w", newline="")
    read_w = csv.writer(read_f)
    expl_w = csv.writer(expl_f)
    build_w = csv.writer(build_f)
    read_w.writerow(["size", "config", "trial", "query", "rep", "latency_ms", "n_results"])
    expl_w.writerow(["size", "config", "query", "plan", "index_used", "collscan",
                     "execution_ms", "keys_examined", "docs_examined", "n_returned"])
    build_w.writerow(["size", "config", "build_seconds", "index_bytes",
                      "data_bytes", "storage_bytes"])

    counts = defaultdict(set)  # (query, trial, rep) -> result counts across configs

    for cfg in args.configs:
        print(f"\n=== {args.size} / {cfg} ===")
        drop_secondary_indexes(coll)
        build_s = 0.0
        if INDEX_CONFIGS[cfg] is not None:
            keys, kwargs = INDEX_CONFIGS[cfg]
            t0 = time.perf_counter()
            coll.create_index(keys, **kwargs)
            build_s = time.perf_counter() - t0
        idx_bytes, data_bytes, storage_bytes = index_stats(coll)
        build_w.writerow([args.size, cfg, f"{build_s:.3f}", idx_bytes,
                          data_bytes, storage_bytes])
        build_f.flush()
        print(f"  build {build_s:.1f}s, index size {idx_bytes / 1e6:.1f} MB")

        plans = {}
        for q, builder in QUERIES.items():
            if not runnable(q, cfg):
                continue
            info = explain_query(db, coll.name, builder(make_params(meta, q, 0, 0)))
            plans[q] = info
            expl_w.writerow([args.size, cfg, q, info["plan"], info["index_used"],
                             info["collscan"], info["execution_ms"],
                             info["keys_examined"], info["docs_examined"],
                             info["n_returned"]])
        expl_f.flush()

        for q, builder in QUERIES.items():
            if not runnable(q, cfg):
                continue
            scan = plans[q]["collscan"]
            warm, reps = ((args.scan_warmup, args.scan_reps) if scan
                          else (args.warmup, args.reps))
            medians = []
            for trial in range(1, args.trials + 1):
                for k in range(warm):  # warm-up uses separate parameters
                    list(coll.find(builder(make_params(meta, q, trial, -(k + 1)))))
                lat = []
                for rep in range(reps):
                    flt = builder(make_params(meta, q, trial, rep))
                    t0 = time.perf_counter()
                    n = len(list(coll.find(flt)))
                    ms = (time.perf_counter() - t0) * 1000
                    lat.append(ms)
                    counts[(q, trial, rep)].add(n)
                    read_w.writerow([args.size, cfg, trial, q, rep, f"{ms:.3f}", n])
                medians.append(statistics.median(lat))
            read_f.flush()
            print(f"  {q:22s} {plans[q]['plan']:<28s} "
                  f"median {statistics.median(medians):9.2f} ms  "
                  f"(p95 last trial {p95(lat):.2f} ms, reps={reps})")

    drop_secondary_indexes(coll)  # leave the collection clean
    for f in (read_f, expl_f, build_f):
        f.close()

    bad = [(k, v) for k, v in counts.items() if len(v) > 1]
    if bad:
        print(f"\nWARNING: {len(bad)} (query, trial, rep) combinations returned "
              f"different result counts across configs, e.g. {bad[0]}")
    else:
        print("\nCorrectness check passed: all configs returned identical result counts.")


if __name__ == "__main__":
    main()
