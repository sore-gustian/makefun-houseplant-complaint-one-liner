"""Guilt Watering Schedule: a houseplant texts back."""

import os

LINE = (
    "A week dry, and your watering schedule is still called guilt, "
    "and somehow I am the dramatic one."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
