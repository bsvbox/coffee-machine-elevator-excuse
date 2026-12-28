"""Write the coffee machine's Monday excuse to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "6:41 Monday, you tapped my lid twice like an elevator button, "
    "so my grinder is dinging floor by floor, bean by bean, toward a "
    "penthouse of decaf."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
