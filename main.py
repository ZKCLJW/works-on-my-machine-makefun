"""Entry for It Works on My Machine: One Line Excuse.

Writes a single excuse line to entry.txt inside the output directory
the harness provides (MAKEFUN_OUTPUT_DIR, defaulting to /output).
"""

import os
from pathlib import Path

EXCUSE = (
    "It works on my machine — because mine is the only one still running "
    "the undocumented .env from March, Tuesday's cache, and a timezone "
    "where the demo hasn't happened yet."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
