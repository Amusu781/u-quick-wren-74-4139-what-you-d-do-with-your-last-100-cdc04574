"""What You'd Do With Your Last $100 -- make.fun entry.

Writes one line (1-280 characters) to /output/entry.txt: exactly what the
entrant would spend their last $100 on, and why.
"""

import os
import shutil

LINE = "My last $100 goes on Mum's $87 blood-pressure pills and $13 of bread — she spent hers on my school fees and said, 'Pay me back by finishing.'"

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output directory, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    text = LINE
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only whitespace, and a single line.
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters, got %d" % len(text)
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
