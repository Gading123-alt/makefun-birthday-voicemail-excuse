"""Write the birthday voicemail excuse to entry.txt."""

import os
from pathlib import Path

TEXT = (
    "Your mum held me hostage with a 47-minute voicemail about your "
    "birth. Hanging up felt like missing it twice. She said don't tell you."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
