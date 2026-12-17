# sys-cpu-bench

Micro-benchmark harness with warmup runs, GC control, outlier trimming, percentiles, and Markdown reporting. Written in Python for systems utilities, schedulers, and process management, it runs locally and its test suite is fully testable offline.

## Problem

Naive timing lies: cold caches and GC pauses dominate. This harness warms up, optionally disables GC, trims outliers, and reports median/p95/min/max/stdev.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Benchmark demo workloads:

```bash
sys-cpu-bench --json
```

3. Markdown output:

```bash
sys-cpu-bench
```

## Architecture

Samples time `perf_counter` around each call after warmup; trimmed sets drop the `trim_fraction` tails before mean/median/stdev, percentiles use the full sorted set. Comparison picks the fastest median.

## Usage

```python
from sys_cpu_bench import benchmark, markdown_table

stats = benchmark(lambda: sum(range(1000)), iterations=20)
print(markdown_table({"benchmarks": {"sum": stats}}))
```

CLI flags: `--iterations N` and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
