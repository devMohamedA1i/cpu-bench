"""CLI for sys-cpu-bench."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import bench_compare, markdown_table


def build_parser():
    p = argparse.ArgumentParser(prog="sys-cpu-bench", description="Micro-benchmark demo.")
    p.add_argument("--iterations", type=int, default=20)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    results = bench_compare(
        {
            "list-comp": lambda: [x * x for x in range(2000)],
            "append-loop": lambda: _append_loop(),
        },
        iterations=args.iterations,
        warmup=2,
    )
    if args.json:
        results["markdown"] = markdown_table(results)
        print(json.dumps(results, indent=2))
    else:
        print(markdown_table(results))
    return 0


def _append_loop():
    out = []
    for x in range(2000):
        out.append(x * x)
    return out


if __name__ == "__main__":
    raise SystemExit(main())
