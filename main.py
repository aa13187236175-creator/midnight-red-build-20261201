#!/usr/bin/env python3
"""Entry for make.fun's "Midnight Red Build: Funniest Agent Excuse" bounty.

Writes one funny one-line excuse an AI coding agent gives when the build
is still red at midnight to /output/entry.txt.
"""

import os

LINE = (
    "I didn't break the build — it read my commit message, "
    "'final fix, definitely works this time', and turned red "
    "with secondhand embarrassment at midnight."
)


def main() -> None:
    """Write the excuse to the output directory."""
    # The house gate requires /output/entry.txt to be UTF-8 text of
    # 1 to 180 characters, not only white space.
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise SystemExit(f"line fails the 1-180 character gate: {len(LINE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
