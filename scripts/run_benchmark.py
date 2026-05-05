from __future__ import annotations

import json
from pathlib import Path

from backend.app.scorecard import build_scorecard


def main() -> None:
    output_dir = Path("artifacts")
    output_dir.mkdir(exist_ok=True)

    benchmark = {
        "strict": build_scorecard("strict").model_dump(),
        "balanced": build_scorecard("balanced").model_dump(),
        "latency-first": build_scorecard("latency-first").model_dump(),
    }

    output_path = output_dir / "benchmark_scorecards.json"
    output_path.write_text(json.dumps(benchmark, indent=2), encoding="utf-8")
    print(f"Wrote policy benchmark scorecards to {output_path}")


if __name__ == "__main__":
    main()
