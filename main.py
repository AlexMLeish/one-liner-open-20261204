"""The One-Liner Open — one witty line.

Writes the line to /output/entry.txt, the path the brief requires.
Standard library only; deterministic: the same text on every run.
"""

import os

ENTRY = "My alarm clock believes in me more than I do, which is why I hate it."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
# not only white space. Fail loudly here if an edit ever breaks it.
assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry breaks the gate"

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
