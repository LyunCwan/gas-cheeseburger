"""One-line McDonald's-style cheeseburger recipe, at most 160 characters."""

import os

LINE = (
    "Toast a soft plain bun; griddle a thin 45g beef patty with salt "
    "60 seconds a side, melt American cheese over it, add pickles, "
    "diced onion, ketchup and mustard."
)


def main() -> None:
    assert len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE  # bun, patty and cheese all on one line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
