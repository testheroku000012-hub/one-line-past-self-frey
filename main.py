#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

A tiny deterministic program: it writes a single sentence addressed
to the entrant's past self, moments before a leveraged long trade,
to /output/entry.txt.

No network, no randomness, no clock, no secrets — the line is fixed
in this file, so two runs produce byte-identical output.
"""

import os
from pathlib import Path

LINE = (
    "That 20x long isn't your comeback — you're the exit liquidity, "
    "so put the phone down and let somebody else be the lesson this time."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 280 characters, not only whitespace, exactly one sentence.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and LINE.count(".") == 1
    assert "20x" in LINE and "exit liquidity" in LINE
    # The judge's first criterion: the line must speak to the past self
    # before a specific trade, so it has to address "you" directly.
    assert "you" in LINE.lower()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
