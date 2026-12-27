"""My Houseplant Died: its funniest excuse, in one sentence.

The plant pleads not guilty with wounded dignity: the owner told a
fern it would be fine, closed the blinds, and left for nine days.
The punchline turns that false reassurance into the cause of death --
the plant simply believed the owner at a cellular level. Petty,
specific, and exactly one sentence inside the 200-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "You told a fern 'you'll be fine,' closed the blinds, and left "
    "for nine days — I didn't die, I just believed you at a cellular level."
)
LIMIT = 200


def render() -> str:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1  # one sentence only
    assert "http" not in ENTRY and "@" not in ENTRY
    return ENTRY


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
