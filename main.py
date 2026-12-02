#!/usr/bin/env python3
"""Write the worst excuse for replying "k" to a three-paragraph message to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib-only and deterministic. Self-checks on every run: the output is
valid UTF-8, 1-1000 characters, at most 280 characters, a single line, not
only whitespace, with no trailing whitespace, and byte-identical to the
line below when read back. Exits non-zero if any check fails.

The file is chmod 0644 (readable by the grader); the output directory
itself is never chmodded, only the file inside it.
"""

import os
import sys

LINE = "I read all three paragraphs twice, composed a beautiful reply in my head, then my thumb panicked, hit send on 'k', and my phone died of embarrassment before I could fix it."

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    if not 1 <= len(LINE) <= 1000:
        print(
            f"error: line is {len(LINE)} characters, must be 1-1000",
            file=sys.stderr,
        )
        return 1
    if len(LINE) > 280:
        print(
            f"error: line is {len(LINE)} characters, must be at most 280",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.rstrip():
        print("error: line has trailing whitespace", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if back.decode("utf-8") != LINE:
        print("error: decoded text differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
