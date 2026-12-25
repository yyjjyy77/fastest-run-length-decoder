"""Fastest Run-Length Decoder -- make.fun bounty entry.

Reads one run-length encoded line (lowercase a-z followed by a positive
decimal integer, e.g. a3b2c1) and writes the decoded string (aaabbc).

Grading interface (RULES.txt): each run reads /input/<id>.in (the only file
in /input) and writes its answer to /output/<id>.out. Outside a container,
grade-local hands those directories as MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR, so read each variable and fall back to /input or
/output where it is unset. Standard input is empty and standard output is
not read, so a stdin/stdout program scores 0 -- hence this file version.
When neither the env vars nor /input exist (a manual run), it falls back
to stdin/stdout so the program can still be tested by hand.

Output is the decoded string plus exactly one trailing LF (exact compare).

Python 3.13, standard library only (``os`` + ``sys`` -- no ``re`` import,
which costs ~6 ms of interpreter startup per run on the test VM and is
not netted out by the null-entry control).

Speed notes (measured on this VM, Python 3.12.3, best of 5-7 runs):
- Bytes, not str: avoids decode/encode and per-char str overhead.
- One tight manual parse loop with a fast path for the common single-digit
  count (check whether the next byte is a digit before entering the
  multi-digit loop).
- Precomputed 1-byte objects for a-z, so no bytes([c]) allocation per pair.
- Decoded chunks are collected in a list and joined once with b''.join,
  which allocates the output exactly once.
"""

import os
import sys

_SINGLES = tuple(bytes((c,)) for c in range(97, 123))  # b'a' .. b'z'


def decode(data):
    data = data.strip()
    if not data:
        return b""
    parts = []
    append = parts.append
    singles = _SINGLES
    n = len(data)
    i = 0
    while i < n:
        chunk = singles[data[i] - 97]
        i += 1
        count = data[i] - 48
        i += 1
        # Fast path: single-digit count (next byte is a letter, or end).
        if i < n and data[i] <= 57:
            while i < n:
                digit = data[i] - 48
                if digit > 9:
                    break
                count = count * 10 + digit
                i += 1
        append(chunk * count)
    return b"".join(parts)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        in_path = os.path.join(in_dir, sorted(names)[0])
        case_id = os.path.basename(in_path)[:-3]
        with open(in_path, "rb") as f:
            data = f.read()
        out = decode(data) + b"\n"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
            f.write(out)
        return
    # Manual fallback: stdin -> stdout.
    sys.stdout.buffer.write(decode(sys.stdin.buffer.read()) + b"\n")


if __name__ == "__main__":
    main()
