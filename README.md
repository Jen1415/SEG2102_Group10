# MongoDB indexing benchmark (SEG2102)

Compares MongoDB index types (none, single-field, compound, text, hashed,
partial) across dataset sizes (100K, 1M, 5M) on read latency, index size,
index build time and insert overhead (Experiment A), the effect of the number
of indexes on inserts (Experiment C), and a short data-integrity and
access-control demonstration.

## 1. Start MongoDB with authentication

```bash
docker run -d --name mongo-bench -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=admin_pass \
  mongo:8.0 --wiredTigerCacheSizeGB 2
```

Create the limited user used by every script (access-control requirement):

```bash
docker exec -it mongo-bench mongosh -u admin -p admin_pass --authenticationDatabase admin --eval '
  db.getSiblingDB("bench").createUser({user:"bench_user", pwd:"bench_pass",
    roles:[{role:"readWrite", db:"bench"}]})'
```

Default connection string (override with `MONGO_URI`):
`mongodb://bench_user:bench_pass@localhost:27017/bench?authSource=bench`

## 2. Install

```bash
pip install -r requirements.txt
```

## 3. Run

Quick pilot first (a few minutes):

```bash
python run_all.py --sizes 100k --pilot
```

Full study (long: allow hours for 5M, mostly collection scans):

```bash
python run_all.py --sizes 100k 1m 5m
```

Or run the steps yourself:

| Script | Purpose |
|---|---|
| `generate_data.py --size S` | seeded synthetic data (+ 10K insert batch) |
| `load.py --size S` | load into `orders_S` with no secondary indexes |
| `bench_read.py --size S` | build each index, explain(), time Q1-Q5 |
| `bench_write.py --size S` | insert overhead per index type |
| `exp_c_multi_index.py --size 1m` | 0/1/3/5/10 indexes vs insert cost |
| `integrity_access.py` | unique index + limited-user permission checks (needs 100k) |
| `analyse.py` | summary tables and figures from `results/` |

Check free disk and RAM before 5M: roughly 1 GB of documents plus indexes
(the text index is the largest). `bench_read.py` has `--reps`, `--trials`,
`--scan-reps` to control run time.

## 4. Outputs (results/)

Raw: `read_*.csv`, `explain_*.csv`, `build_*.csv`, `write_*.csv`,
`expc_*.csv`, `integrity.csv`, `access_control.csv`.
Analysis: `tables.md`, `summary_*.csv`, `decision_table.csv`,
`fig1_latency_vs_size.png` ... `fig5_number_of_indexes.png`.

## Notes for the methodology section

- Single-threaded client on localhost; latency includes document fetch and
  deserialisation, so throughput = 1000 / mean latency (ms) per query stream.
- Warm cache: warm-up runs precede timing. For a cold-cache pass, restart
  `mongod` (`docker restart mongo-bench`) before a run.
- Queries an index cannot serve fall back to COLLSCAN; this is intentional
  and visible in the explain output. Q3 (text) runs only with the text index.
- Seeds are fixed (`BENCH_SEED`, default 42) so data and query parameters are
  identical across runs and configurations. Every run checks that all index
  configurations return identical result counts.
- Insert tests delete their documents by `_id` afterwards; this can leave some
  storage fragmentation, which is a stated limitation.
- Record your hardware (CPU, RAM, disk), OS, MongoDB and Python versions in the
  report's experimental-setup table.
