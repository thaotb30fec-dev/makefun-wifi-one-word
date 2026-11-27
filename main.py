#!/usr/bin/env python3
"""make.fun bounty: One Word for Your Wi-Fi.

Entry program (harness program/v1). Writes one word to
$OUTPUT_DIR/entry.txt. No network, no dependencies, standard library
only.

The word is "Buffering": the one word every Wi-Fi network earns sooner
or later, the spinning wheel we all know by heart.
"""

import os

WORD = "Buffering"


def main():
    # The gate only accepts exactly one word: fail loudly here rather
    # than shipping an entry the grader would refuse unseen.
    if not WORD:
        raise SystemExit("entry word must not be empty")
    if WORD != WORD.strip():
        raise SystemExit("entry word must not start or end with whitespace")
    if len(WORD.split()) != 1:
        raise SystemExit("entry must be exactly one word, no spaces")
    if any(ch.isspace() for ch in WORD):
        raise SystemExit("entry word must not contain whitespace")
    if not WORD.isalpha():
        raise SystemExit("entry word must be letters only, no digits or symbols")
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    content = WORD + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    written = open(path, encoding="utf-8").read()
    assert written == content, "entry.txt does not match the word"
    print("wrote %r to %s" % (WORD, path))


if __name__ == "__main__":
    main()
