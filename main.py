# The alarm clock files its own defence, in its own voice:
# it rang, twice, and mercy did the rest.
import os
from pathlib import Path

# The excuse itself, 109 of the allowed 160 characters.
TEXT = (
    "I did ring, twice, but you looked so peaceful I filed it "
    "under snooze and took the blame like a professional."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local run send the excuse somewhere testable.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Hand the path back so the main block can report it.
    return target


if __name__ == "__main__":
    # Write the alarm's excuse out and print where it went.
    print(deliver())
