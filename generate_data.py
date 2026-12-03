"""Generate a seeded synthetic e-commerce dataset as JSONL.

Usage:
    python generate_data.py --size 100k
    python generate_data.py --size 1m
    python generate_data.py --size 5m

Writes data/<size>/orders.jsonl, insert_batch.jsonl (extra docs for the
insert-overhead test) and meta.json (parameters the benchmark needs).
`created_at` is stored as epoch seconds; load.py converts it to a BSON date.
"""
import argparse
import json
import random
import time

from common import (N_CATEGORIES, SEED, SIZES, STATUSES_OTHER, data_paths)

SYLLABLES = ["ka", "to", "mi", "re", "su", "no", "la", "vi", "da", "po",
             "ne", "xu", "bi", "go", "ha", "ze", "fi", "mo", "ru", "ta"]
VOCAB_SIZE = 5000
TWO_YEARS = 2 * 365 * 24 * 3600
EPOCH_START = 1_704_067_200  # 2024-01-01


def build_vocab(rng):
    words = set()
    while len(words) < VOCAB_SIZE:
        words.add("".join(rng.choice(SYLLABLES) for _ in range(rng.randint(3, 4))))
    return sorted(words)


def make_doc(i, rng, n_users, categories, vocab):
    status = "active" if rng.random() < 0.10 else rng.choice(STATUSES_OTHER)
    return {
        "order_id": f"ORD{i:010d}",
        "user_id": rng.randint(1, n_users),
        "category": rng.choice(categories),
        "status": status,
        "price": round(rng.uniform(1, 1000), 2),
        "created_at": EPOCH_START + rng.randint(0, TWO_YEARS),
        "description": " ".join(rng.choice(vocab) for _ in range(rng.randint(8, 15))),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", required=True, choices=SIZES.keys())
    ap.add_argument("--extra", type=int, default=10_000,
                    help="documents for the insert test (default 10000)")
    args = ap.parse_args()

    n = SIZES[args.size]
    n_users = max(n // 10, 1)  # about 10 orders per user
    categories = [f"cat_{c:02d}" for c in range(N_CATEGORIES)]
    rng = random.Random(f"{SEED}-{args.size}")
    vocab = build_vocab(rng)

    orders, extra, meta_path = data_paths(args.size)
    orders.parent.mkdir(parents=True, exist_ok=True)

    t0 = time.time()
    with orders.open("w") as f:
        for i in range(1, n + 1):
            f.write(json.dumps(make_doc(i, rng, n_users, categories, vocab)) + "\n")
            if i % 500_000 == 0:
                print(f"  {i:,}/{n:,} ({time.time() - t0:.0f}s)")
    with extra.open("w") as f:
        for i in range(n + 1, n + args.extra + 1):
            f.write(json.dumps(make_doc(i, rng, n_users, categories, vocab)) + "\n")

    meta = {"size": n, "size_label": args.size, "n_users": n_users,
            "categories": categories, "vocab": vocab, "seed": SEED,
            "extra": args.extra}
    meta_path.write_text(json.dumps(meta))
    print(f"Wrote {n:,} docs + {args.extra:,} insert-batch docs in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
