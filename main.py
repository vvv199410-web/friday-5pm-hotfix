"""Friday 5 PM Hotfix: the sharpest one-liner, to /output/entry.txt.

The line (Gemini round 2): a 5 PM hotfix isn't reckless — it's a
surprise weekend hackathon for whoever is on call.
"""

import os

# Round 2: the reframe lands on the on-call engineer; keep it dry.
ENTRY = (
    "A 5 PM hotfix isn't reckless—it's a surprise weekend hackathon for whoever is on call."
)


def validate(text):
    """The gate: UTF-8 text of 1 to 100 characters, not only whitespace."""
    assert 1 <= len(text) <= 100, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "on call" in text, "the on-call engineer inherits the weekend"


# Written verbatim: the line doubles as a commit subject.
def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
