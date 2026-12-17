"""Write one excuse for eating the last Christmas cookie.

The line is fixed so every run produces exactly the same entry.
"""

import os


LINE = (
    "I ate the last Christmas cookie before Dad's 'just a crumb' "
    "routine kicked in: empty plate, then no memory."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
