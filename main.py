# The alarm clock explains itself, professionally.
# It rang twice; peace won on appeal.
import os
from pathlib import Path

# One excuse in the alarm's voice, 109 of 160 characters.
TEXT = (
    "I did ring, twice, but you looked so peaceful I filed it "
    "under snooze and took the blame like a professional."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the excuse elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    # Deliver the alarm's excuse and say where it landed.
    print(deliver())
