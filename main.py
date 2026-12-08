#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a streak badge tied to the daily check-in loop.
"""

SENTENCE = (
    "Add a 7-day check-in streak badge that mints a visibly upgraded version "
    "each consecutive day you check in, so skipping a day resets the streak "
    "and coming back daily keeps minting better badges."
)


def main() -> None:
    import os

    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise SystemExit("sentence must be 1-240 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
