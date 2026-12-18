"""Write one deadpan status update to /output/entry.txt."""

import os

LINE = (
    "Status update, day three of the five-minute task: I taught it to "
    "ride a bike, enrolled it in school, and it just asked for the car keys."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1 to 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
