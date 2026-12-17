"""Writes a house cat's one-line formal resignation letter."""

import os

LINE = (
    "Effective immediately, I resign: the bowl was empty at 6:04, "
    "the lap was occupied by a laptop, and I was called 'pspsps' like staff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
