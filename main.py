"""Viral AI One-Line Jokes entry.

Writes a single original one-line joke to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set), as the bounty requires.
"""

import os

JOKE = "My AI assistant learned my schedule so well it now cancels plans I haven't made yet."


def main():
    # Gate self-check: one line, 1-280 UTF-8 characters, not only whitespace.
    assert "\n" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(f"Wrote {path} ({len(JOKE)} characters)")


if __name__ == "__main__":
    main()
