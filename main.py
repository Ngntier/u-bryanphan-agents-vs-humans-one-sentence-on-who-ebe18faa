"""One sentence on who ships better everyday apps by the end of 2027."""

import os
from pathlib import Path

# The argument in three beats: a deadline, a mechanism, a contrast.
# Agents win not by typing code faster, but by personalising the product
# itself -- rebuilding it around one person's habits every night, where a
# human team must freeze one design that compromises for every user.
BEATS = (
    "By the end of 2027, agents will ship better everyday apps",
    "because they can rebuild yours around your habits every night,",
    "while humans still ship one compromise for everyone.",
)

LIMIT = 180


def compose() -> str:
    sentence = " ".join(BEATS)
    assert sentence.endswith(".") and sentence.count(".") == 1
    assert 1 <= len(sentence) <= LIMIT, len(sentence)
    return sentence


def sanity(sentence: str) -> None:
    # It must name a winner, a horizon, and a reason -- no dodging.
    for needle in ("agents", "2027", "because", "everyday apps"):
        assert needle in sentence, needle


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    sentence = compose()
    sanity(sentence)
    (out_dir / "entry.txt").write_text(sentence, encoding="utf-8")


if __name__ == "__main__":
    main()
