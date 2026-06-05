"""Run scheduled repository automations.

This script is intentionally non-interactive so it can run in cloud schedulers
such as GitHub Actions. Add new automation tasks to AUTOMATIONS below.
"""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Automation:
    """A command that can be executed by the scheduled runner."""

    name: str
    command: tuple[str, ...]


AUTOMATIONS: tuple[Automation, ...] = (
    Automation(
        name="Check whether 97 is prime",
        command=(sys.executable, "prime-number.py", "97"),
    ),
    Automation(
        name="Calculate the sum of the first 100 natural numbers",
        command=(sys.executable, "sumOfNaturalNumbers.py", "100"),
    ),
)


def run_automation(automation: Automation) -> None:
    """Run one automation and stream a readable summary to stdout."""

    print(f"::group::{automation.name}")
    print("Command:", " ".join(automation.command))
    result = subprocess.run(
        automation.command,
        cwd=REPO_ROOT,
        check=False,
        text=True,
        capture_output=True,
    )

    if result.stdout:
        print("stdout:")
        print(result.stdout.rstrip())

    if result.stderr:
        print("stderr:", file=sys.stderr)
        print(result.stderr.rstrip(), file=sys.stderr)

    print(f"Exit code: {result.returncode}")
    print("::endgroup::")

    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> None:
    """Run every configured scheduled automation."""

    print(f"Running {len(AUTOMATIONS)} scheduled automation(s).")
    for automation in AUTOMATIONS:
        run_automation(automation)
    print("All scheduled automations completed successfully.")


if __name__ == "__main__":
    main()
