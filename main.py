#!/usr/bin/env python3
"""Write the final words of a laptop dying at one percent battery."""

from pathlib import Path


LINE = "1% left: delete my history — especially the 3 a.m. searches."


def main() -> None:
    # The whole joke must fit on one short line, even as the screen dies.
    assert 1 <= len(LINE) <= 120
    assert "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # One line, one newline: the confession, and then silence.
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
