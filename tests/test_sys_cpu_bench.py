import json

from sys_cpu_bench import bench_compare, benchmark, markdown_table
from sys_cpu_bench.cli import main


def test_benchmark_stats_shape():
    stats = benchmark(lambda: sum(range(100)), warmup=1, iterations=5)
    assert stats["iterations"] == 5
    assert stats["median_seconds"] >= 0
    assert stats["min_seconds"] <= stats["max_seconds"]


def test_compare_and_markdown():
    results = bench_compare(
        {"fast": lambda: 1, "slow": lambda: sum(range(5000))}, warmup=1, iterations=3
    )
    assert results["fastest"] == "fast"
    table = markdown_table(results)
    assert "| fast |" in table


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["fastest"] in {"list-comp", "append-loop"}
