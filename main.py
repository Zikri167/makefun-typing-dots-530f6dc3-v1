"""Typing Dots, Then Nothing: The One-Liner Contest entry.

The joke treats the long, anxious wait behind three typing dots as if
someone were drafting the waiter's obituary in real time. When the dots
vanish and no message ever arrives, the obituary has effectively been
cancelled. The survivor then celebrates in the saddest believable way:
eating dry cereal straight from the box in the middle of the night.
That small, specific, slightly pathetic detail is the personal anchor,
and the deadpan cause-and-effect lets the line land on a first read.
"""

import os

ENTRY = (
    "Three dots spent four minutes drafting my obituary, deleted it; "
    "I celebrated being alive with cereal straight from the box at 12:47 a.m."
)


def main() -> None:
    """Write the one-line entry to /output/entry.txt, with a local fallback."""
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
