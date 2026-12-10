#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence dev horror story (183 characters, one sentence)
to /output/entry.txt. The scare is a real command typed in the wrong shell
at a real hour, with the second-act twist that the only backup had
silently failed for six months.
"""

import os
from pathlib import Path

STORY = (
    "Friday 11:47 PM, Maya typed `rm -rf /var/lib/prod/*` into the shell "
    "she thought was staging, and the pager woke her to a database whose "
    "only backup had silently failed for six months."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(STORY, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
