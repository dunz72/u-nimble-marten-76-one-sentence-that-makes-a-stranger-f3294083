"""One sentence that makes a stranger smile.

Entry for make.fun bounty
"u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083".

Writes a single original sentence (max 280 characters) to
/output/entry.txt. Standard library only, fully deterministic:
the same sentence is written on every run.
"""

import os

SENTENCE = (
    "You look like the kind of person who still waves at dogs, "
    "and honestly, the world could use a lot more of whatever "
    "you're doing."
)


def main() -> None:
    # Gate check: the bounty only accepts one sentence of 1-280 chars,
    # no links, no wallet addresses. Fail loudly instead of writing
    # something invalid.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "sentence must be 1-280 characters"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
