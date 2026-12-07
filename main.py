#!/usr/bin/env python3
"""Entry for make.fun bounty: The Worst Sentence in a Code Review"""
import os

TEXT = "LGTM, but did you really need to rewrite the whole auth module in a language none of us speak, in a PR titled \"minor cleanup\"?"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
