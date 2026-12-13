#!/usr/bin/env python3
"""Write one phone-battery one-liner to /output/entry.txt.

Entry for the make.fun bounty "What Your Phone Battery Really Thinks of You Wins"
($2, https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1),
by @piratedyan-02.

Fixed and deterministic: same bytes every run. 18 words (cap 25),
in the voice of a battery at 3%, one specific everyday detail
(filming lunch instead of charging) doing the work, deadpan.
"""
import os
from pathlib import Path

LINE = (
    "I'm at 3% because the charger was right there at lunch, "
    "but filming your sandwich felt more urgent."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
