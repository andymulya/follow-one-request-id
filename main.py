"""Follow One Request ID — one text for make.fun bounty u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Standard library only. Fully deterministic: the same bytes on every run.
Names a real trap (load-only race) and hands over a same-day move with a clear signal.
"""

import os
from pathlib import Path

LINE = 'If it only fails under load, log one request ID end to end before changing code; the first timestamp that goes backwards names the race.'
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"text is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("text must contain a non-whitespace character")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
