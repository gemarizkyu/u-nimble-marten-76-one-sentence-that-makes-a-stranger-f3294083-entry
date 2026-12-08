"""One sentence that makes a stranger smile.

make.fun bounty: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083
Program/v1 entry. Deterministic: no wall clock, no randomness, no network,
no model calls. Writes exactly one sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "You look like the kind of person who waves at dogs from car windows, "
    "and I hope you know that somewhere a dog is still wagging its tail about it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text != text.strip() or not text:
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or "\n" in text:
        raise ValueError("entry must be exactly one sentence on one line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
