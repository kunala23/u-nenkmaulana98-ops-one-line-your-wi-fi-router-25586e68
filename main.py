#!/usr/bin/env python3
"""Write one deadpan Wi-Fi router confession to /output/entry.txt."""

import os

LINE = (
    "Fine, I don't die at your movie's climax every night — I clock out, "
    "because you thank Netflix, call me 'the internet,' and let the "
    "microwave hog my channel like it pays rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
