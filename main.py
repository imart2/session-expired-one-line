"""Write the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Session expired. Please log in again \u2014 your unsaved masterpiece "
    'has been downgraded to "I had something."'
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
