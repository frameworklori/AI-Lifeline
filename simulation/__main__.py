"""Run built-in synthetic fixtures locally: python -m simulation."""

import json
from pathlib import Path

from .model import FakeGateway, Mode, Request, Simulation


def main() -> None:
    scenarios = json.loads(Path(__file__).with_name("scenarios.json").read_text(encoding="utf-8"))
    for fixture in scenarios:
        sim = Simulation(Request(fixture["id"], Mode(fixture["mode"]), fixture["words"]))
        sim.start(FakeGateway(), now=0, timeout=3)  # Hypothetical test ticks only.
        sim.tick(3)
        print(f"{fixture['id']}: {sim.status}")


if __name__ == "__main__":
    main()
