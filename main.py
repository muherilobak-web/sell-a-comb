# Sell a Comb to a Bald Man in One Line — entry program.
# Writes a single one-line sales pitch to entry.txt: a portable fire
# extinguisher sold to a dragon, dead straight, with the laugh landing
# in the last few words. Output goes to <MAKEFUN_OUTPUT_DIR>/entry.txt
# when that variable is set, otherwise to /output/entry.txt. The line
# is written with no trailing newline, UTF-8, mode 0o644.

import os

LINE = "Portable fire extinguisher, $29.99: every dragon needs one, because you're the only customer who can burn your own house down just by sneezing."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
