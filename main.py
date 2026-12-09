"""Friday 5 PM Hotfix: the sharpest one-liner, to /output/entry.txt.

The line (Gemini round 3): who needs skydiving when a Friday 5pm
hotfix straight to prod gives the same rush?
"""

import os

# Round 3: the skydiving comparison lands on the deploy; keep it dry.
ENTRY = (
    "Who needs skydiving when you can deploy a Friday 5pm hotfix straight to prod?"
)


def validate(text):
    """The gate: UTF-8 text of 1 to 100 characters, not only whitespace."""
    assert 1 <= len(text) <= 100, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "skydiving" in text, "the adrenaline comparison carries the line"


# Written verbatim: the line doubles as a commit subject.
# Round 3 gate note: 77 characters, inside the 1-100 limit; the
# entry ends with a question mark, which the gate allows.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
