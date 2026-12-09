"""Write the one-line Friday 5 PM hotfix commit message to /output/entry.txt."""

import os

ENTRY = "fix(checkout): revert Fri 4:58 PM deploy; payments back, weekend on hold"


def main() -> None:
    assert 1 <= len(ENTRY) <= 100 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
