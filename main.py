#!/usr/bin/env python3
"""Entry u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010 — The Funniest One-Line Excuse for Being Late.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = "My GPS rerouted me through Dave's wedding, and the bride kept me for the vows — I have photos and no regrets."
MAX_CHARS = 120
ONE_LINE = True

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
