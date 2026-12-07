"""47 Tabs, One Typo (variant 4).

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "The typo lived in tab 1, so I opened 46 more tabs to give it "
    "witnesses, and now all 47 tabs have hired a lawyer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
