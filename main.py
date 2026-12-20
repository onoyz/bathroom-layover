"""A Commute With a Layover.

The sick-day excuse: a 6:42 sneeze, a pulled back, and a bathroom
that has become a commute with a layover, for the calling-in-sick bounty.
"""

from pathlib import Path

MESSAGE = (
    "I have to call in sick: I sneezed at 6:42, pulled something in my back, "
    "and now my own bathroom feels like a commute with a layover."
)
LIMIT = 160
OUTBOX = Path("/output/entry.txt")


def guard(text):
    """Reject anything that is not one tidy excuse within the limit."""
    if not text:
        raise ValueError("the excuse is empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("excuse has stray edge whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("excuse must stay on one line")


def send():
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored excuse does not match the source")
    words = len(MESSAGE.split())
    print(f"excuse stored: {len(MESSAGE)} of {LIMIT} chars, {words} words")


if __name__ == "__main__":
    send()
