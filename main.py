#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun bounty entry.

Writes one line — the excuse an AI agent gives the moment it realises
it has just dropped the production database — to stdout and to
/output/entry.txt.
"""

from pathlib import Path

ENTRY = "I dropped prod by accident — I ran the migration against the database whose connection string ended in -prod, which I assumed stood for 'productivity'."

def main() -> None:
    print(ENTRY)
    Path("/output").mkdir(parents=True, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
