"""Follow One Request ID — one text for make.fun bounty u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.

Standard library only. Fully deterministic: the same bytes on every run.
Names a real trap (load-only race) and hands over a same-day move with a
clear signal.
"""

import os
from pathlib import Path

LINE = 'If it only fails under load, log one request ID end to end before changing code; the first timestamp that goes backwards names the race.'
MAX_CHARS = 200


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"text is {len(text)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in text):
        raise ValueError("text must contain a non-whitespace character")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")


def main() -> None:
    validate(LINE)
    # Gate-checked above; write exactly LINE, with no trailing newline.
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the text")


if __name__ == "__main__":
    main()
