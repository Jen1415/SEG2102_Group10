"""Turn raw CSVs in results/ into summary tables and report-ready figures.

Usage:  python analyse.py

Reads (whatever exists): read_*.csv, explain_*.csv, build_*.csv, write_*.csv,
expc_*.csv. Writes to results/:
    summary_read.csv, summary_build.csv, summary_write.csv, summary_expc.csv,
    explain_summary.csv, decision_table.csv, tables.md
    fig1_latency_vs_size.png, fig2_index_size.png, fig3_build_time.png,
    fig4_insert_overhead.png, fig5_number_of_indexes.png
"""
import glob

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from common import RESULTS_DIR  # noqa: E402

SIZE_N = {"100k": 1e5, "1m": 1e6, "5m": 5e6}
SIZE_LABEL = {"100k": "100K", "1m": "1M", "5m": "5M"}
ORDER = ["none", "single", "compound", "text", "hashed", "partial"]
COLORS = {"none": "#555555", "single": "#0072B2", "compound": "#D55E00",
          "text": "#009E73", "hashed": "#CC79A7", "partial": "#E69F00"}
QUERY_TITLES = {
    "Q1_user_eq": "Q1: equality on user_id",
    "Q2_cat_status_price": "Q2: category + status + price range",
    "Q3_text": "Q3: text search",
    "Q4_user_range": "Q4: range on user_id",
    "Q5_active_price": "Q5: status=active + price range",
}

plt.rcParams.update({"font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True,
                     "grid.alpha": 0.3, "figure.dpi": 100})


def read_all(pattern):
    files = sorted(glob.glob(str(RESULTS_DIR / pattern)))
    if not files:
        return None
    return pd.concat([pd.read_csv(f) for f in files], ignore_index=True)


def md(df):
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join(str(v) for v in r.values) + " |")
    return "\n".join(lines)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(RESULTS_DIR / name, dpi=200)
    plt.close(fig)
    print("wrote", name)


def cfg_order(values):
    return [c for c in ORDER if c in set(values)]


def sizes_sorted(values):
    return sorted(set(values), key=lambda s: SIZE_N[s])


def summarise_read(read):
    per_trial = (read.groupby(["size", "config", "query", "trial"])["latency_ms"]
                 .median().rename("trial_median").reset_index())
    agg = per_trial.groupby(["size", "config", "query"])["trial_median"].agg(
        median_ms="median", std_ms="std").reset_index()
    pooled = read.groupby(["size", "config", "query"])["latency_ms"].agg(
        mean_ms="mean", p95_ms=lambda s: s.quantile(0.95), n="count").reset_index()
    out = agg.merge(pooled, on=["size", "config", "query"])
    out["qps"] = 1000.0 / out["mean_ms"]
    out["std_ms"] = out["std_ms"].fillna(0)
    return out.round(3)


def check_correctness(read):
    g = read.groupby(["size", "query", "trial", "rep"])["n_results"].nunique()
    bad = int((g > 1).sum())
    print(f"Correctness: {bad} of {len(g)} query executions returned different "
          f"result counts across index configs" if bad else
          f"Correctness: all {len(g)} query executions agree across index configs")


def fig_latency(summary):
    queries = [q for q in QUERY_TITLES if q in set(summary["query"])]
    fig, axes = plt.subplots(2, 3, figsize=(11, 6.2))
    for ax, q in zip(axes.flat, queries):
        sub = summary[summary["query"] == q]
        for cfg in cfg_order(sub["config"]):
            s = sub[sub["config"] == cfg].copy()
            s["n"] = s["size"].map(SIZE_N)
            s = s.sort_values("n")
            ax.errorbar(s["n"], s["median_ms"], yerr=s["std_ms"], marker="o",
                        ms=4, capsize=2, label=cfg, color=COLORS[cfg])
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(QUERY_TITLES[q], fontsize=9)
        ax.set_xlabel("Documents")
        ax.set_ylabel("Median latency (ms, log)")
    for ax in list(axes.flat)[len(queries):]:
        ax.axis("off")
    handles, labels = axes.flat[0].get_legend_handles_labels()
    for ax in axes.flat:
        h, l = ax.get_legend_handles_labels()
        if len(l) > len(labels):
            handles, labels = h, l
    axes.flat[-1].legend(handles, labels, loc="center", title="Index type", frameon=False)
    fig.suptitle("Figure 1. Query latency versus dataset size (error bars: std across trials)")
    save(fig, "fig1_latency_vs_size.png")


def grouped_bars(df, value_col, ylabel, title, fname, configs, log=False):
    sizes = sizes_sorted(df["size"])
    fig, ax = plt.subplots(figsize=(7, 4))
    width = 0.8 / len(configs)
    for i, cfg in enumerate(configs):
        vals = [df[(df["size"] == s) & (df["config"] == cfg)][value_col].mean()
                for s in sizes]
        xs = [j + i * width - 0.4 + width / 2 for j in range(len(sizes))]
        ax.bar(xs, vals, width, label=cfg, color=COLORS[cfg])
    ax.set_xticks(range(len(sizes)))
    ax.set_xticklabels([SIZE_LABEL[s] for s in sizes])
    ax.set_xlabel("Documents")
    ax.set_ylabel(ylabel)
    if log:
        ax.set_yscale("log")
    ax.legend(title="Index type", frameon=False)
    ax.set_title(title, fontsize=10)
    return fig


def main():
    tables = []
    read = read_all("read_*.csv")
    build = read_all("build_*.csv")
    write = read_all("write_*.csv")
    expc = read_all("expc_*.csv")
    expl = read_all("explain_*.csv")

    summary = None
    if read is not None:
        check_correctness(read)
        summary = summarise_read(read)
        summary.to_csv(RESULTS_DIR / "summary_read.csv", index=False)
        tables.append(("Read latency summary (ms)", summary))
        fig_latency(summary)

    if expl is not None:
        expl.to_csv(RESULTS_DIR / "explain_summary.csv", index=False)
        tables.append(("explain() summary", expl))

    if build is not None:
        build = build.copy()
        build["index_mb"] = (build["index_bytes"] / 1e6).round(1)
        build.to_csv(RESULTS_DIR / "summary_build.csv", index=False)
        tables.append(("Index build time and size", build[
            ["size", "config", "build_seconds", "index_mb"]]))
        b = build[build["config"] != "none"]
        save(grouped_bars(b, "index_mb", "Index size (MB)",
                          "Figure 2. Index size by type and dataset size",
                          "", cfg_order(b["config"])), "fig2_index_size.png")
        save(grouped_bars(b, "build_seconds", "Build time (s)",
                          "Figure 3. Index build time by type and dataset size",
                          "", cfg_order(b["config"])), "fig3_build_time.png")

    overhead = None
    if write is not None:
        med = (write.groupby(["size", "config"])["insert_seconds"].median()
               .rename("median_s").reset_index())
        base = med[med["config"] == "none"].set_index("size")["median_s"]
        med["overhead_pct"] = med.apply(
            lambda r: 100 * (r["median_s"] - base[r["size"]]) / base[r["size"]]
            if r["size"] in base.index else float("nan"), axis=1).round(1)
        med["docs_per_sec"] = (write["docs"].iloc[0] / med["median_s"]).round(0)
        med.to_csv(RESULTS_DIR / "summary_write.csv", index=False)
        overhead = med
        tables.append(("Insert overhead vs no index (10K-doc batch)", med.round(3)))
        w = med[med["config"] != "none"]
        save(grouped_bars(w, "overhead_pct", "Insert overhead vs no index (%)",
                          "Figure 4. Insert overhead by index type and dataset size",
                          "", cfg_order(w["config"])), "fig4_insert_overhead.png")

    if expc is not None:
        c = (expc.groupby(["size", "n_indexes"]).agg(
            median_s=("insert_seconds", "median"),
            index_mb=("index_bytes", lambda s: s.iloc[0] / 1e6)).reset_index())
        c["docs_per_sec"] = (expc["docs"].iloc[0] / c["median_s"]).round(0)
        c.round(3).to_csv(RESULTS_DIR / "summary_expc.csv", index=False)
        tables.append(("Experiment C: number of indexes", c.round(3)))
        fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
        for s in sizes_sorted(c["size"]):
            d = c[c["size"] == s]
            a1.plot(d["n_indexes"], d["docs_per_sec"], marker="o", label=SIZE_LABEL[s])
            a2.plot(d["n_indexes"], d["index_mb"], marker="o", label=SIZE_LABEL[s])
        a1.set_xlabel("Number of indexes")
        a1.set_ylabel("Insert throughput (docs/s)")
        a2.set_xlabel("Number of indexes")
        a2.set_ylabel("Total secondary index size (MB)")
        a1.legend(title="Dataset", frameon=False)
        fig.suptitle("Figure 5. Effect of the number of indexes on inserts and storage")
        save(fig, "fig5_number_of_indexes.png")

    if summary is not None:
        rows = []
        for (size, q), g in summary.groupby(["size", "query"]):
            base = g[g["config"] == "none"]
            best = g.loc[g["median_ms"].idxmin()]
            row = {"size": size, "query": q, "best_config": best["config"],
                   "best_median_ms": best["median_ms"]}
            if len(base) and best["config"] != "none":
                row["speedup_vs_none"] = round(base["median_ms"].iloc[0] / best["median_ms"], 1)
            else:
                row["speedup_vs_none"] = "n/a"
            if build is not None:
                bb = build[(build["size"] == size) & (build["config"] == best["config"])]
                row["index_mb"] = bb["index_mb"].iloc[0] if len(bb) else ""
            if overhead is not None:
                oo = overhead[(overhead["size"] == size) & (overhead["config"] == best["config"])]
                row["insert_overhead_pct"] = oo["overhead_pct"].iloc[0] if len(oo) else ""
            rows.append(row)
        decision = pd.DataFrame(rows)
        decision.to_csv(RESULTS_DIR / "decision_table.csv", index=False)
        tables.insert(0, ("Decision table: fastest index per query", decision))

    (RESULTS_DIR / "tables.md").write_text(
        "\n\n".join(f"### {title}\n\n{md(df)}" for title, df in tables))
    print("wrote tables.md and summary CSVs")


if __name__ == "__main__":
    main()
