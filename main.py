"""Drama Queen Houseplant -- make.fun entry.

One line from a dramatic houseplant to its owner: it hasn't been watered
in three days and it's already rehearsing its death scene -- in front of
the fern.

The line: "I haven't been watered in three days and I'm already rehearsing
my death scene — in front of the fern."
"""

import os

# The drama is the point: three days without water and it is already
# staging a tragedy for an audience of one fern.
LINE = "I haven't been watered in three days and I'm already rehearsing my death scene — in front of the fern."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
