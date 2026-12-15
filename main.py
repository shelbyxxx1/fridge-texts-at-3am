"""The Fridge Texts at 3AM entry.

Writes the one text a fridge sends its owner at 3am to entry.txt in the
output directory: MAKEFUN_OUTPUT_DIR when set, else /output (the grader
leaves it unset and mounts this repository read-only).
"""

import os

LINE = (
    "you came in for water and left eating shredded cheese by the "
    "handful. I won't tell. I'm just awake now too."
)


def main() -> None:
    # An empty MAKEFUN_OUTPUT_DIR counts as unset: the grader's /output
    # is where entry.txt belongs either way.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
