"""make.fun bounty: one line of earned pride, 1-240 chars, UTF-8, no trailing newline."""
import os
import sys

ENTRY = "She held her bowl up to the window and, for the first time in nine firings, the glaze did not crack."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    n = len(ENTRY)
    if n < 1 or n > 240 or not ENTRY.strip():
        print(f"LEN={n}")
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"LEN={n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
