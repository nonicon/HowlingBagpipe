"""The Howling Bagpipe: Santa's excuse for delivering the wrong gift.

Writes one short line to entry.txt in the output directory
(OUTPUT_DIR if set, otherwise /output). Standard library only.
"""

import os
import shutil

LINE = (
    "Ho ho\u2014sorry! Through eggnog steam, \u201cpuppy\u201d looked like "
    "\u201cbagpipe.\u201d Good news: it also howls when you squeeze it."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents; the output directory may be a mount point.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
