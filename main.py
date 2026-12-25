import os
from pathlib import Path

LINE = "My crumb tray has not been emptied since March; a toaster sitting in six months of crumbs does not brown toast, it holds a tiny funeral with smoke."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n")


if __name__ == "__main__":
    main()
