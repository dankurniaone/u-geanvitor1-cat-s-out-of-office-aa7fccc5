"""Cat's Out-of-Office: writes the cat's auto-reply line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Auto-reply: My human is on vacation until Sunday. "
    "The fern has filed three complaints about its chewed leaves, "
    "so I am leading the investigation into myself and expect to clear myself by Thursday."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
