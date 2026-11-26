"""One Star, Written in Sap.

Writes a single one-line 1-star review from a houseplant about the human
who owns it to /output/entry.txt, deterministically, pure Python stdlib.
"""

import os

LINE = (
    "One star. He waters me only when his guilt peaks, drowns me, "
    "then drags me into direct sun as if the light can apologise "
    "for what his calendar did to my roots."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
