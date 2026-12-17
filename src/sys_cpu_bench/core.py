"""Micro-benchmark harness: warmup, GC control, outlier trimming, Markdown output."""

from __future__ import annotations

import gc
import statistics
import time


def _percentile(sorted_values, pct):
    if not sorted_values:
        return 0.0
    idx = min(len(sorted_values) - 1, max(0, int(round(pct / 100 * len(sorted_values))) - 1))
    return sorted_values[idx]


def benchmark(func, warmup=2, iterations=10, trim_fraction=0.1, disable_gc=True):
    for _ in range(int(warmup)):
        func()
    samples = []
    gc_was_enabled = gc.isenabled()
    if disable_gc:
        gc.disable()
    try:
        for _ in range(int(iterations)):
            started = time.perf_counter()
            func()
            samples.append(time.perf_counter() - started)
    finally:
        if disable_gc and gc_was_enabled:
            gc.enable()
    ordered = sorted(samples)
    trim = int(len(ordered) * float(trim_fraction))
    trimmed = ordered[trim : len(ordered) - trim] if len(ordered) - 2 * trim > 0 else ordered
    result_value = None
    return {
        "iterations": int(iterations),
        "warmup": int(warmup),
        "mean_seconds": round(statistics.mean(trimmed) if trimmed else 0.0, 9),
        "median_seconds": round(statistics.median(trimmed) if trimmed else 0.0, 9),
        "p95_seconds": round(_percentile(ordered, 95), 9),
        "min_seconds": round(ordered[0], 9) if ordered else 0.0,
        "max_seconds": round(ordered[-1], 9) if ordered else 0.0,
        "stdev_seconds": round(statistics.pstdev(trimmed) if len(trimmed) > 1 else 0.0, 9),
        "result": result_value,
    }


def bench_compare(named_funcs, **kwargs):
    results = {}
    for name, func in named_funcs.items():
        results[name] = benchmark(func, **kwargs)
    fastest = min(results, key=lambda n: results[n]["median_seconds"]) if results else None
    return {"benchmarks": results, "fastest": fastest}


def markdown_table(results):
    lines = ["| name | median (s) | mean (s) | p95 (s) | min (s) |", "|---|---|---|---|---|"]
    benchmarks = results.get("benchmarks", results)
    for name, stats in benchmarks.items():
        lines.append(
            f"| {name} | {stats['median_seconds']:.6f} | {stats['mean_seconds']:.6f} | "
            f"{stats['p95_seconds']:.6f} | {stats['min_seconds']:.6f} |"
        )
    return "\n".join(lines)
