"""47 Tabs, One Typo (variant 4).

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

The entry text is assembled from clearly named parts and checked
against the gate (1-200 characters, single line, not blank) before
it is written, so a broken build fails loudly instead of shipping
an invalid entry.

Pure stdlib, deterministic, no network.
"""

import os

# Named parts of the one-line entry, kept separate so each clause
# can be read, tuned, or replaced without touching the others.
OPENING = "The typo lived in tab 1"
ESCALATION = "so I opened 46 more tabs to give it witnesses"
PUNCHLINE = "and now all 47 tabs have hired a lawyer."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def build_entry() -> str:
    """Assemble the entry line from its named parts."""
    return f"{OPENING}, {ESCALATION}, {PUNCHLINE}"


def validate_entry(text: str) -> str:
    """Gate the entry the way the scorer does.

    Raises ValueError on anything the gate would refuse:
    empty or whitespace-only text, more than one line, a length
    outside 1-200 characters, or text that is not UTF-8.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not UTF-8
    return text


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry and verify the bytes on disk match.

    Writes to a sibling temp file first, then moves it into place
    so a crash mid-write never leaves a half-written entry, and
    re-reads the finished file to confirm it holds exactly the
    validated text plus one trailing newline.
    """
    tmp_path = path + ".tmp"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != entry + "\n":
        raise RuntimeError("written entry does not match validated text")


def main() -> None:
    entry = validate_entry(build_entry())
    write_entry(entry)


if __name__ == "__main__":
    main()
