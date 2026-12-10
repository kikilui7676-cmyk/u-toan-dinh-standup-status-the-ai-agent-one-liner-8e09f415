#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one daily standup status update (max 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "Shipped a subagent to do my job, so today I'm giving standup "
    "for two; blocked: it delegated my whole queue back to me."
)


def main() -> None:
    # The brief caps the status at 160 characters on a single line;
    # fail loudly here rather than ship an entry the judge truncates.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, cap is 160"

    # Fall back to the current directory when the harness env var is
    # unset or empty, so a bare `python3 main.py` still produces output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Write explicit UTF-8 bytes so the output is byte-identical on
    # every run and platform (no newline translation, no locale).
    payload = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)

    # Read back and confirm what landed on disk is exactly the entry.
    with open(path, "rb") as fh:
        assert fh.read() == payload, "entry.txt readback mismatch"


if __name__ == "__main__":
    main()
