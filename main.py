# SPDX-License-Identifier: MIT
"""Write the funniest thing a phone would say to /output/entry.txt."""

from pathlib import Path

LINE = "I'm at 1%, you've ignored three warnings, and somehow I'm the dramatic one."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
