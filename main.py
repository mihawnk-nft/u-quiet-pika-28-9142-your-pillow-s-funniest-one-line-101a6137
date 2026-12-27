"""Your Pillow's Funniest One-Line Complaint About You — make.fun entry.

Writes one funny sentence, the pillow's complaint to its owner, to
/output/entry.txt. Pure stdlib, no network, fully deterministic.

The line stacks three grievances only a pillow could file — drool,
midnight punches, and 3am life crises cried into it — then turns
on the freshest image last: the pillow as a damp, unpaid therapist.
"""

import os

LINE = (
    "You drool on me, punch me flat, and cry your 3am life crises "
    "into me \u2014 I'm not a pillow, I'm a damp, unpaid therapist."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        dst = "/output/entry.txt"
        with open(dst, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local preview fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        dst = os.path.join("output", "entry.txt")
        with open(dst, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print("wrote %s (%d chars)" % (dst, len(LINE)))


if __name__ == "__main__":
    main()
