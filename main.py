"""make.fun entry: One-Line Language Roast.

Writes the final one-line roast to $OUTPUT_DIR/entry.txt (UTF-8, no
trailing newline added beyond the line itself).
"""

import os

ENTRY_LINE = """Go promised simplicity, then made me write if err is not nil 400 times in one file — the error handling needs its own error handling."""

# Gate for this bounty: the entry line must be 1-160 characters.
MAX_LINE_LENGTH = 160


def main() -> None:
    # Fail loudly instead of silently writing an over-long entry.
    if not 1 <= len(ENTRY_LINE) <= MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line must be 1-{MAX_LINE_LENGTH} characters, "
            f"got {len(ENTRY_LINE)}"
        )
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
