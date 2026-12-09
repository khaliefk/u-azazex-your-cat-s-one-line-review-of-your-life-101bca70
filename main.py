import os
from pathlib import Path

ENTRY = "Nine hours a day hunting money, home to a couch I own, and the woman who feeds me better is 'just a friend.' Two stars."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
