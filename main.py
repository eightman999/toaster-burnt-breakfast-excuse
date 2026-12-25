import os
from pathlib import Path

LINE = "You set me to 6, walked away, and left me alone with your sourdough and my feelings - I did not burn your toast, I finished the argument you started."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
