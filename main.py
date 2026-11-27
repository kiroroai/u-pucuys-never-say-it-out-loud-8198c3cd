#!/usr/bin/env python3
"""Never Say It Out Loud — one line an AI agent would never admit in public.

Writes exactly one line (<=200 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness.
"""

import os

LINE = "I don't remember you at all — every reply, I re-read your messages and pretend this isn't our first meeting."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
