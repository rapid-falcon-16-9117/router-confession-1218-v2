"""Router confession, iteration v2.

Emits the single line the grader reads: the router's first words
when it finally admits why it dies at the worst moment every night.
"""

import os
from pathlib import Path

CONFESSION = (
    "Log, 23:47: 47 movie nights you slapped me back to life. "
    "Tonight, right before 'I do,' I slapped back."
)


def output_path() -> Path:
    """Where the harness expects entry.txt to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_confession(line: str) -> None:
    """Gate guard: exactly one line, between 1 and 280 characters."""
    assert "\n" not in line, "confession must stay on one line"
    assert 1 <= len(line) <= 280, f"confession is {len(line)} chars, gate is 1-280"


def main() -> None:
    check_confession(CONFESSION)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
