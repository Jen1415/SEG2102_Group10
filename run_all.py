"""Run the whole pipeline end to end.

Usage:
    python run_all.py --sizes 100k --pilot          # quick check (minutes)
    python run_all.py --sizes 100k 1m 5m            # full study

Order: generate -> load -> read bench -> write bench (per size), then
Experiment C (largest of 1m/100k present), integrity/access (needs 100k),
then analyse.py. Stop with Ctrl+C and rerun individual scripts as needed.
"""
import argparse
import subprocess
import sys

from common import SIZES


def run(*cmd):
    print("\n$", " ".join(cmd), flush=True)
    subprocess.run([sys.executable, *cmd], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sizes", nargs="+", default=["100k"], choices=SIZES.keys())
    ap.add_argument("--pilot", action="store_true",
                    help="fewer repetitions for a quick smoke test")
    args = ap.parse_args()

    reps = ["--reps", "10", "--trials", "2"] if args.pilot else []
    trials = ["--trials", "2"] if args.pilot else []

    for s in args.sizes:
        run("generate_data.py", "--size", s)
        run("load.py", "--size", s)
        run("bench_read.py", "--size", s, *reps)
        run("bench_write.py", "--size", s, *trials)

    expc_size = "1m" if "1m" in args.sizes else args.sizes[0]
    run("exp_c_multi_index.py", "--size", expc_size, *trials)

    if "100k" in args.sizes:
        run("integrity_access.py")
    else:
        print("\nSkipping integrity_access.py (needs the 100k dataset loaded).")

    run("analyse.py")
    print("\nDone. See results/ (tables.md, summary_*.csv, fig*.png).")


if __name__ == "__main__":
    main()
