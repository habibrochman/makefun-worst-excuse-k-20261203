#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes a single funny one-line excuse to entry.txt.
Python 3.13, standard library only, deterministic.
"""
import os

EXCUSE = "I read all three paragraphs, hired a lawyer to draft my reply, and he billed me by the letter \u2014 k was all I could afford."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")

if __name__ == "__main__":
    main()
