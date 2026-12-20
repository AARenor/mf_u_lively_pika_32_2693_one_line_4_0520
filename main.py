import os
import sys
from pathlib import Path

TEXT = "Sorry, I’m sick. My bed has unionized and I crossed a pillow line I don’t fully understand."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named)
    return Path("/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
