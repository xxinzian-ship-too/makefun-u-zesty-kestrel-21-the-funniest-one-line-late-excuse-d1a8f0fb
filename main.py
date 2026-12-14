#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse (make.fun program/v1).

Handwritten dec14 entry: validates the one-liner against the gate
(non-blank, single line, character/word caps, UTF-8) and only then
writes it, with a trailing newline, to entry.txt under
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only.
"""
import os
import sys

ENTRY_TEXT = 'I left on time, but my GPS fell in love with a roundabout and we did three laps of couples therapy.'
CHAR_LIMIT = 280
WORD_LIMIT = None


def validate(text):
    problems = []
    if not text.strip():
        problems.append("text is blank")
    if "\n" in text.strip():
        problems.append("text must be a single line")
    if len(text) > CHAR_LIMIT:
        problems.append(f"{len(text)} chars exceeds {CHAR_LIMIT}")
    if WORD_LIMIT is not None and len(text.split()) > WORD_LIMIT:
        problems.append(f"{len(text.split())} words exceeds {WORD_LIMIT}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"not valid UTF-8: {exc}")
    return problems


def emit(text, folder):
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    staging = target + ".tmp"
    with open(staging, "wb") as handle:
        handle.write((text + "\n").encode("utf-8"))
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    with open(target, "rb") as handle:
        if handle.read() != (text + "\n").encode("utf-8"):
            raise OSError("read-back mismatch for " + target)
    print(f"wrote {target} ({len(text)} characters)")


def main():
    problems = validate(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("gate:", problem, file=sys.stderr)
        return 1
    emit(ENTRY_TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision 2026-12-14: validated writer, output text unchanged.
