"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message — the line an AI agent leaves after a
refactor nobody asked for — to /output/entry.txt.
"""

import os

LINE = (
    "refactor: renamed every variable at 3 a.m. so the code finally "
    "understands itself, and if it breaks, that is just the codebase "
    "catching up with my vision"
)

MAX_CHARS = 160

OUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
