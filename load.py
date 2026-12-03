"""Load a generated dataset into MongoDB (drops the collection first).

Usage:  python load.py --size 100k
Loads with NO secondary indexes; bench_read.py builds each index itself.
"""
import argparse
import datetime as dt
import json
import time

from common import SIZES, collection_name, data_paths, get_db

BATCH = 10_000


def to_doc(line):
    d = json.loads(line)
    d["created_at"] = dt.datetime.fromtimestamp(d["created_at"], dt.timezone.utc)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", required=True, choices=SIZES.keys())
    args = ap.parse_args()

    db = get_db()
    coll = db[collection_name(args.size)]
    coll.drop()

    orders, _, _ = data_paths(args.size)
    t0, total, batch = time.time(), 0, []
    with orders.open() as f:
        for line in f:
            batch.append(to_doc(line))
            if len(batch) == BATCH:
                coll.insert_many(batch, ordered=False)
                total += len(batch)
                batch = []
                if total % 500_000 == 0:
                    print(f"  {total:,} loaded ({time.time() - t0:.0f}s)")
    if batch:
        coll.insert_many(batch, ordered=False)
        total += len(batch)

    print(f"Loaded {total:,} docs into {coll.name} in {time.time() - t0:.0f}s")
    print("Count check:", coll.count_documents({}))


if __name__ == "__main__":
    main()
