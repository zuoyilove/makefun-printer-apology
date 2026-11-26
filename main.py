#!/usr/bin/env python3
"""The Printer Apology — one-line apology from an office printer.

Writes the line to stdout and to /output/entry.txt (exactly that line).
Deterministic: fixed string, stdlib only, no randomness, no network.
"""

LINE = "Sorry I jammed. You feed me bargain paper, staple it, swear at me, then ask for colour \u2014 I'm a printer, not a wizard."


def main() -> None:
    print(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
