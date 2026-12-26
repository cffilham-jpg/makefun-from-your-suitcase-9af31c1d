import os
from pathlib import Path


ENTRY = "You sat on me for jeans you never wore."


if __name__ == "__main__":
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(ENTRY.encode("utf-8"))
