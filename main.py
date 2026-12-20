"""One-sentence entry: the Wi-Fi-is-dead backup plan."""

from pathlib import Path

MAX_CHARS = 240
OUTPUT_PATH = Path("/output/entry.txt")
LINE = (
    "When the Wi-Fi dies, we light a candle, deal the cards, and "
    "finally meet the family that has been buffering in this house "
    "for years."
)


def check(text: str) -> str:
    """Return the entry only if it fits the one-sentence gate."""
    assert text == text.strip(), "entry must not have surrounding space"
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
