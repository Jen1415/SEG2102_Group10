"""Experiment C: how does the NUMBER of indexes affect insert cost and storage?

Usage:  python exp_c_multi_index.py --size 1m

Indexes are added cumulatively (levels 0, 1, 3, 5, 10). At each level the same
10K-document batch is inserted (and removed) `trials` times.

Output: results/expc_<size>.csv
"""
import argparse
import csv
import statistics
import time

from common import (RESULTS_DIR, SIZES, collection_name, delete_inserted,
                    drop_secondary_indexes, fresh_copy, get_db,
                    load_insert_batch, secondary_index_bytes, timed_insert)

INDEX_LIST = [
    [("user_id", 1)],
    [("category", 1)],
    [("price", 1)],
    [("status", 1)],
    [("created_at", 1)],
    [("category", 1), ("price", 1)],
    [("user_id", 1), ("created_at", 1)],
    [("status", 1), ("created_at", 1)],
    [("category", 1), ("status", 1), ("price", 1)],
    [("price", 1), ("created_at", 1)],
]
LEVELS = [0, 1, 3, 5, 10]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", default="1m", choices=SIZES.keys())
    ap.add_argument("--trials", type=int, default=5)
    args = ap.parse_args()

    coll = get_db()[collection_name(args.size)]
    base = load_insert_batch(args.size)
    drop_secondary_indexes(coll)
    RESULTS_DIR.mkdir(exist_ok=True)

    built = 0
    with open(RESULTS_DIR / f"expc_{args.size}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["size", "n_indexes", "trial", "docs", "insert_seconds",
                    "docs_per_sec", "index_bytes", "incremental_build_seconds"])
        for level in LEVELS:
            t0 = time.perf_counter()
            while built < level:
                coll.create_index(INDEX_LIST[built])
                built += 1
            build_s = time.perf_counter() - t0
            idx_bytes = secondary_index_bytes(coll)
            times = []
            for trial in range(1, args.trials + 1):
                docs = fresh_copy(base)
                secs = timed_insert(coll, docs)
                delete_inserted(coll, docs)
                times.append(secs)
                w.writerow([args.size, level, trial, len(docs), f"{secs:.4f}",
                            f"{len(docs) / secs:.1f}", idx_bytes, f"{build_s:.2f}"])
            f.flush()
            med = statistics.median(times)
            print(f"{level:2d} indexes: median {med:7.3f}s "
                  f"({len(base) / med:9.0f} docs/s), index size {idx_bytes / 1e6:8.1f} MB")
    drop_secondary_indexes(coll)


if __name__ == "__main__":
    main()
