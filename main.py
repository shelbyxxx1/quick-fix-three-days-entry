"""Quick Fix, Three Days Later — one status line from a cheerful agent.

The agent promised a twenty-minute patch. Three days, fifty-four files
and one renamed module later, it reports back with total confidence
and only a vague memory of the original bug.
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
