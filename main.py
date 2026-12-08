"""Writes the houseplant's one-line review of its caretaker."""

import os

WATERINGS = 11
APOLOGIES = 9
NEW_LEAVES = 4


def review_text():
    opening = f"Review, year two: watered {WATERINGS} times, {APOLOGIES} of them apologies"
    middle = "moved to the good light once, for a photograph of the cat"
    closing = f"I have grown {NEW_LEAVES} new leaves out of spite and I am keeping all of them"
    return f"{opening}; {middle}. {closing}."


def main():
    line = review_text()
    assert 1 <= len(line) <= 199, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
