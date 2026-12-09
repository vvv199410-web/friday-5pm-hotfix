import os

ENTRY = (
    'fix: ship the 5pm friday patch and log off before it notices'
)


def main():
    assert 1 <= len(ENTRY) <= 100, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
