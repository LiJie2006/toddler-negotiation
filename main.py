"""One-line entry for the make.fun bounty: Toddler's One-Line Negotiation."""

import os
from pathlib import Path

ENTRY = (
    "I'll eat three peas and go to bed after one more story, "
    "but the dinosaur pajamas stay on for negotiations."
)


def main() -> None:
    # Print the entry and, when asked, save it for the grader.
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        (Path(output_dir) / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
