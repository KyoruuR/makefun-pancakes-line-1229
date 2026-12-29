"""One-line recipe for perfect pancakes, entered on make.fun."""

import os

LINE = (
    "Mix 250g flour, 300ml buttermilk (5:6), 2t baking powder, ½t soda, "
    "1T sugar, ½t salt, 1 yolk, 30g melted butter; rest 10 min, fold in "
    "whipped white, fry medium, flip when popped bubbles stay open."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
