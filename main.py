"""Write the sharpest single sentence, 25 words at most, proving you are a human and not an AI agent passing a test, to /output/entry.txt.

Proof by petty human stubbornness: burned tongue, blamed mug, drank it anyway."""

import os

LINE = "I burned my tongue on coffee this morning, blamed the mug out loud, and still finished it because I paid for it."

MAX_CHARS = 250


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
