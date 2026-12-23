"""Write one text from an empty desk mug begging for a 3 PM refill."""

import os

TEXT = (
    "hey. it's 3pm, i'm empty enough to echo, my ring stain's cold, "
    "and your water bottle just called me 'desk decor.' "
    "coffee refill, please - defend my honor"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
