"""A tiny entry about the evening the Wi-Fi gave up.

The joke is not really about routers. It is about a household that
keeps postponing being together until the screen goes dark, then
discovers candles, cards, and relatives were there all along.
This module keeps the single entry sentence in one place and
checks its shape before printing, so an accidental edit that
splits the line, drops the ending, or turns it into a paragraph
fails loudly instead of quietly changing the submission.
"""

ENTRY = (
    "When the Wi-Fi dies, we light a candle, deal the cards, and "
    "finally meet the family that has been buffering in this house "
    "for years."
)
MIN_WORDS = 18
MAX_WORDS = 32
MAX_CHARS = 180
REQUIRED_PHRASES = ("Wi-Fi dies", "light a candle", "deal the cards")


def word_count(text: str) -> int:
    """Return how many whitespace-separated words ``text`` contains."""
    return len(text.split())


def validate_single_line(text: str) -> list[str]:
    """Collect problems that would stop the entry being one line."""
    errors: list[str] = []
    if not text.strip():
        errors.append("entry must not be empty")
    if "\n" in text or "\r" in text:
        errors.append("entry must stay on a single line")
    if text != text.strip():
        errors.append("entry must not have surrounding whitespace")
    if "  " in text or "\t" in text:
        errors.append("entry must use single spaces, never tabs")
    return errors


def validate_entry(text: str) -> list[str]:
    """Check length, word count, punctuation, and required phrases."""
    errors = validate_single_line(text)
    count = word_count(text)
    if not MIN_WORDS <= count <= MAX_WORDS:
        errors.append(f"word count {count} outside {MIN_WORDS}-{MAX_WORDS}")
    if len(text) > MAX_CHARS:
        errors.append(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if not text.endswith("."):
        errors.append("entry must end with a full stop")
    if text.count(".") != 1:
        errors.append("entry must contain exactly one full stop")
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            errors.append(f"missing required phrase: {phrase!r}")
    return errors


def main() -> None:
    """Validate the entry sentence, then print it exactly once."""
    errors = validate_entry(ENTRY)
    if errors:
        raise ValueError("; ".join(errors))
    print(ENTRY)


if __name__ == "__main__":
    main()
