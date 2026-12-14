"""One line, real laughs: life with AI assistants.

Written for the make.fun one-line bounty; entry.txt holds the line.
"""

import os
from pathlib import Path

ENTRY = (
    "My AI assistant remembers everything except why I opened the "
    "fridge — so now we both stand there, generating possibilities."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
