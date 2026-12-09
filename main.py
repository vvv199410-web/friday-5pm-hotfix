"""Friday 5 PM Hotfix: the sharpest one-liner, to /output/entry.txt.

The line: ship it — if it breaks, Monday gets the bug AND the credit
for finding it.
"""

import os

ENTRY = (
    'fix: ship the 5pm friday patch and log off before it notices'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 100 characters, not only whitespace."""
    assert 1 <= len(text) <= 100, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
