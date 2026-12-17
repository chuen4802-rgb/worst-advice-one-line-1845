"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single sentence (1-140 characters) to /output/entry.txt.
Standard library only.

The entry is built in three beats: the advice itself, the moment it was
followed, and the price that came due a week later.
"""

import os

ENTRY = (
    "'Nod like you understand.' I nodded through a Mandarin meeting, "
    "then learned I'd volunteered to present next week\u2014in Mandarin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
