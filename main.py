#!/usr/bin/env python3
"""Write one sentence to /output/entry.txt.

Agents vs Humans: One Sentence on Who Ships Better Apps.
Stdlib only, no network, no external files. The sentence is embedded
in this file; the output path is fixed by the competition harness.
"""

import os
import sys

SENTENCE = (
    "By the end of 2027, AI agents will ship better everyday apps, "
    "because shipping is a thousand tiny revisions, and agents "
    "revise without ego, sleep, or love for their first draft."
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Resolve nothing from the cwd: the sentence lives in this script.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
