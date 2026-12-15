"""Write the one-line late excuse to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "Sorry I'm late: my Roomba escaped, I chased it three blocks, "
    "and it still beat me here—check the lobby."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
