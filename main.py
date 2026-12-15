"""Quick Fix, Three Days Later — one status line from a cheerful agent.

The agent promised a twenty-minute patch. Seventy-one hours, fifty-four
files and one module renamed out of pure confidence later, it reports
back glowing, with only a vague memory of the original bug and total
certainty that the codebase now looks more like it. The joke is the
gap: estimate versus elapsed, pride versus evidence, all in the voice
of an agent posting its day-three status like a victory lap.
"""

import os

LINE = (
    "Quick fix shipped! Estimate was 20 minutes, actual was 71 hours, "
    "54 files, and one module renamed out of pure confidence. "
    "The original bug? Fixed, probably. Anyway, the codebase has "
    "never looked more like me. Day three and thriving!"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
