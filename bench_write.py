"""Experiment A (write side): insert overhead of each index configuration.

Usage:
    python bench_write.py --size 100k
    python bench_write.py --size 1m --trials 5

For each configuration: build the index on the loaded collection, then insert
the 10K-document batch (insert_batch.jsonl) in 1000-document insert_many
calls, time it, and delete the inserted documents again (by _id). Repeated
`trials` times. Overhead (%) is computed in analyse.py against the "none"
baseline.

Output: results/write_<size>.csv
"""
import argparse
import csv
import statistics

from common import (INDEX_CONFIGS, RESULTS_DIR, SIZES, collection_name,
                    delete_inserted, drop_secondary_indexes, fresh_copy,
                    get_db, load_insert_batch, secondary_index_bytes,
                    timed_insert)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", required=True, choices=SIZES.keys())
    ap.add_argument("--configs", nargs="+", default=list(INDEX_CONFIGS),
                    choices=INDEX_CONFIGS.keys())
    ap.add_argument("--trials", type=int, default=5)
    args = ap.parse_args()

    coll = get_db()[collection_name(args.size)]
    base = load_insert_batch(args.size)
    RESULTS_DIR.mkdir(exist_ok=True)

    with open(RESULTS_DIR / f"write_{args.size}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["size", "config", "trial", "docs", "insert_seconds",
                    "docs_per_sec", "index_bytes"])
        for cfg in args.configs:
            drop_secondary_indexes(coll)
            if INDEX_CONFIGS[cfg] is not None:
                keys, kwargs = INDEX_CONFIGS[cfg]
                coll.create_index(keys, **kwargs)
            idx_bytes = secondary_index_bytes(coll)
            times = []
            for trial in range(1, args.trials + 1):
                docs = fresh_copy(base)
                secs = timed_insert(coll, docs)
                delete_inserted(coll, docs)
                times.append(secs)
                w.writerow([args.size, cfg, trial, len(docs), f"{secs:.4f}",
                            f"{len(docs) / secs:.1f}", idx_bytes])
            f.flush()
            med = statistics.median(times)
            print(f"{args.size} / {cfg:9s} median {med:7.3f}s "
                  f"({len(base) / med:9.0f} docs/s)")
    drop_secondary_indexes(coll)


if __name__ == "__main__":
    main()
