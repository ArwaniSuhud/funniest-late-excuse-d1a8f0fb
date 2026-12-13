"""Write one single-sentence excuse for being late to the output folder."""

import os

LINE = (
    "Sorry I'm late — my left shoe squeaks, so I tiptoed down my own "
    "hallway like I was burgling myself."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
