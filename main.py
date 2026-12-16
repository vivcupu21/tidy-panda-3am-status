"""Write the one calm 3 A.M. outage status line to the output directory."""

import os
from pathlib import Path

LINE = (
    "3 a.m. status: production's down, no data loss seen, and the "
    "'low-risk' deploy's proud parents are awake, rolling it back "
    "— update in 15."
)


def load_line() -> str:
    """Prefer the stored entry.txt beside this file; fall back to LINE."""
    stored = Path(__file__).resolve().with_name("entry.txt")
    try:
        text = stored.read_text(encoding="utf-8").strip()
    except OSError:
        text = ""
    return text or LINE


def main() -> None:
    line = " ".join(load_line().split())
    if not 1 <= len(line) <= 140:
        line = LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
