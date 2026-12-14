"""One line, real laughs: life with AI assistants.

Drafts considered:
1. Five-minute plan becomes a roadmap, three frameworks and
   a follow-up meeting with myself. (workplace-familiar)
2. My assistant drafts my apology texts before I know what
   I did. (fresh, but the beat is thin)
3. Chosen below: total-recall assistant, one human blank
   spot, both of us staring into the fridge for a summary.
   Kept the domestic image over the office one for freshness.
"""

import os

LINE = (
    "My AI assistant remembers everything except why I opened "
    "the fridge, so now we both stand there asking it for a "
    "summary of my own life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
