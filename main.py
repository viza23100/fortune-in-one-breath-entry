import os
from pathlib import Path

FORTUNE = "Breathe: the feed moves fast, but a life worth living still moves at your pace."


def validate(text):
    return isinstance(text, str) and 1 <= len(text) <= 80 and bool(text.strip())


def main():
    if not validate(FORTUNE):
        raise ValueError("Fortune must be a non-whitespace string of 1 to 80 characters.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(FORTUNE, encoding="utf-8")


if __name__ == "__main__":
    main()
