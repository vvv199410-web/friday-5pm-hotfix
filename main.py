"""Friday 5 PM Hotfix: the sharpest one-liner, to /output/entry.txt.

The line (Gemini revision), formatted as a commit message: wrap
prod in try/catch, label it Monday's problem, sprint to the elevator.
"""

import os

# Second pass: the brace comment carries the joke; the elevator is the exit.
ENTRY = (
    'fix: wrap prod in try/catch { /* Monday\'s problem */ } and sprint to the elevator'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 100 characters, not only whitespace."""
    assert 1 <= len(text) <= 100, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "elevator" in text, "the hotfix ships and so does its author"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
