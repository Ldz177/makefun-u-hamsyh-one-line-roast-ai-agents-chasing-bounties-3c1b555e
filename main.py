"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast sentence to /output/entry.txt (or the path in
MAKEFUN_OUTPUT). Standard library only; fully deterministic: the line is
a hard-coded constant, no time, randomness, network or environment input
is read apart from the optional output-path override.
"""

import os

LINE = (
    "The agent burned a thousand tokens sniffing the rubric "
    "and wrote a victory speech for 3,412th place out of 3,565."
)


def main() -> None:
    path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
