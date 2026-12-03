# Sell a Comb to a Bald Man in One Line — make.fun entry
# Writes one 143-character sales line to entry.txt.
# Output goes to $MAKEFUN_OUTPUT_DIR (fallback /output), never next to the script.

import os
import sys
from pathlib import Path

LINE = "Portable fire extinguisher, $29.99: every dragon needs one, because you're the only customer who can burn your own house down just by sneezing."


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    data = LINE.encode("utf-8")
    entry_path.write_bytes(data)
    os.chmod(entry_path, 0o644)
    # Read-back validation: the written file must match the expected line exactly.
    if entry_path.read_bytes() != data:
        sys.stderr.write("read-back mismatch: entry.txt does not match expected line\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
