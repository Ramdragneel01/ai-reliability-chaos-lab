from __future__ import annotations

import json
from pathlib import Path

from backend.app.engine import SCENARIO_PROFILES, run_scenario


def main() -> None:
    output_dir = Path("artifacts")
    output_dir.mkdir(exist_ok=True)

    runs = [run_scenario(scenario_id, "balanced").model_dump() for scenario_id in SCENARIO_PROFILES]
    output_path = output_dir / "seeded_runs.json"
    output_path.write_text(json.dumps(runs, indent=2), encoding="utf-8")

    print(f"Wrote {len(runs)} seeded runs to {output_path}")


if __name__ == "__main__":
    main()
