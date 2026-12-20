"""A Commute With a Layover.

One line about a 6:42 sneeze, a pulled back, and a bathroom commute with a layover, written to the entry file for the sick-day excuse bounty.
"""

from pathlib import Path

MESSAGE = 'I have to call in sick: I sneezed at 6:42, pulled something in my back, and now my own bathroom feels like a commute with a layover.'
LIMIT = 160
OUTBOX = Path("/output/entry.txt")


def guard(text):
    """Reject anything that is not one tidy line within the limit."""
    if not text:
        raise ValueError("the line is empty")
    if len(text) > LIMIT:
        raise ValueError(f"line runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("line has stray edge whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("line must stay on one line")


def send():
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored line does not match the source")
    print(f"line stored: {len(MESSAGE)} of {LIMIT} chars, {len(MESSAGE.split())} words")


if __name__ == "__main__":
    send()
