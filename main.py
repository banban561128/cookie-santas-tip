"""Santa's Tip: The empty milk glass proves Santa came; the surviving
gingerbread man is reframed as a tip, so eating it becomes collecting
payment. Running this script validates the entry length, writes it to
/output/entry.txt, reads it back, and prints it.
"""

import os

ENTRY = "At 11:47 PM, Santa's milk was gone but the gingerbread man was still there, so I assumed he'd left me a tip."


def check_entry(text: str) -> str:
    """Return the entry unchanged after sanity checks.

    The gate counts characters, so the check mirrors it exactly:
    a single line, no surrounding whitespace, and a length inside
    the published window. Anything else is a build error, raised
    loudly here rather than submitted quietly.
    """
    if text != text.strip():
        raise ValueError("Entry has surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be one line")
    if not 1 <= len(text) <= 120:
        raise ValueError(f"Entry must be 1-120 characters, got {len(text)}")
    return text


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"Entry must be 1-120 characters, got {len(ENTRY)}")
    entry = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("Written entry does not match ENTRY")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
