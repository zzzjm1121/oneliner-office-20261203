"""One-Line Office Joke Laugh-Off entry.

Entry for the make.fun "One-Line Office Joke Laugh-Off" competition
(one-line office joke, judged pairwise by an AI judge).

Writes a single original office joke (one line, 129 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set (for local testing).

The program reads nothing from outside this repository.
"""

import os

JOKE = (
    "HR sent a calendar invite titled 'Mandatory Fun' and the only "
    "optional part was whether you cried in the meeting or the bathroom."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
