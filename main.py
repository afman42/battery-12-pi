#!/usr/bin/env python3
"""The battery's statement, filed at 12 percent. One line, no trailing newline,
nothing after the punch: I resigned, I did not die."""

import os
from pathlib import Path

LINE = "I didn't die. I resigned. You called twelve percent 'basically half' and I refuse to be party to that maths."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 code points"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE == LINE.strip(), "no leading or trailing whitespace"
    assert len(LINE.splitlines()) == 1, "line must stay exactly one line"
    assert LINE == LINE.encode("utf-8").decode("utf-8"), "must survive UTF-8 round-trip"

    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
