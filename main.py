"""The session-expired message nobody wants to read.

One line, at most 199 characters. It twists the standard system
notice into an accusation: the form claimed to autosave, the
session died anyway, and the blank page is owed an explanation.
"""

from pathlib import Path

# The first half sounds like a real system notice; the second half
# turns it back on the user who believed the autosave promise.
NOTICE = "Your session has expired; please log in again and tell the blank form why you trusted the word autosave."

DEST = Path("/output/entry.txt")


def main() -> None:
    """Print the notice and write it out with a trailing newline."""
    print(NOTICE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(NOTICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
