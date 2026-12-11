"""Write the one-line expired-session notice to /output/entry.txt."""

import os

LINE = (
    "Session expired. We deleted your 41 answers and kept only "
    "your consent to marketing emails."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert LINE == LINE.strip(), "entry must not have leading or trailing whitespace"
    assert len(LINE) == 91, "tournament-winning entry is exactly 91 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
