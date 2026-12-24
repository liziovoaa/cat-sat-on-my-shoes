"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on
Your Shoes: one line, written to /output/entry.txt.

The angle: a formal appeal, denied. The shoes are warm (that is why
she chose them), the stare is unblinking (that is the ruling), and
the excuse a boss receives is phrased like paperwork — claimed,
stare, appeal denied — because in a cat's house, that is the chain
of command. Revised after a read-through: "both" stays, because one
shoe would have left an escape route. Revised again after running
it: the gate check now also rejects a trailing space, so the line
that lands in entry.txt is byte-for-byte the line judged.
"""

import os

LINE = (
    "Sorry, I'll be late — the cat has claimed both warm shoes as a "
    "throne, given me the unblinking stare, and denied my appeal."
)


def main() -> None:
    # The gate: one line, 1-159 characters, not only white space.
    assert LINE == LINE.strip() and "\n" not in LINE and len(LINE) <= 159, LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
