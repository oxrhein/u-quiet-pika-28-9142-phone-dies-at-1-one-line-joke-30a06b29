"""make.fun entry: Phone Dies at 1% — One-Line Joke Contest.

Writes the one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it
back and asserts it is byte-exact, inside the 1-140 character gate, and
has no trailing newline. The joke lands on the phone googling its own
problem in its final percent — the search query is the punchline.
"""

import os

LINE = "My phone died at 1% while searching 'why does my phone die at 1%'."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == LINE, "entry.txt does not match the final line"
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
    assert "\n" not in LINE, "line must be a single line with no newline"
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
