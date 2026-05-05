from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    artifacts = Path("artifacts")
    benchmark_file = artifacts / "benchmark_scorecards.json"
    if not benchmark_file.exists():
        raise SystemExit("benchmark_scorecards.json not found. Run scripts/run_benchmark.py first.")

    benchmark = json.loads(benchmark_file.read_text(encoding="utf-8"))
    report_lines = [
        "# AI Reliability Chaos Lab Benchmark Report",
        "",
        "| Policy | Average Reliability Delta | Highest Risk Scenario |",
        "| --- | ---: | --- |",
    ]

    for policy, payload in benchmark.items():
        report_lines.append(
            f"| {policy} | {payload['average_reliability_delta']:.4f} | {payload['highest_risk_scenario']} |"
        )

    report_path = artifacts / "benchmark_report.md"
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print(f"Wrote markdown report to {report_path}")


if __name__ == "__main__":
    main()
