"""Entry for "The 2027 Chaos Forecast Open" (make.fun).

Writes a single-line, <=140 character forecast of how chaotic the
2027 economic crisis will be to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt, then ./output/entry.txt).

Stdlib only.
"""

import os

ENTRY = (
    "Fed funds 6.25%, 10-year 7.14% \u2014 March 2027: 412,000 jobs gone "
    "in Q1, the Dayton food-bank line past shuttered GM, rents still rising."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
