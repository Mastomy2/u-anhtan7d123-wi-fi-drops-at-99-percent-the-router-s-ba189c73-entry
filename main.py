"""The router's excuse, delivered at exactly 99 percent."""

from pathlib import Path

# The joke turns on the download UI itself: the final percent is usually
# labelled "verifying", which is the one thing this router, having routed
# the owner's 3 a.m. searches, would rather nobody did. The callback word
# lands last, so the punchline is the final word of the line.
LINE = (
    "I cut you at 99% because the last 1% said 'verifying,' and after "
    "routing your 3 a.m. searches, neither of us wants verification."
)


def main() -> None:
    # Gate guard: one line only, inside the 180-character cap, never blank.
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and LINE.strip() == LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
