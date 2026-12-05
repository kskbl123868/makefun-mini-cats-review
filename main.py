"""Write the cat's one-line review to /output/entry.txt.

Reads entry.txt next to this script and reproduces it byte for byte.
Standard library only; no network, no randomness.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    # The gate only accepts one line of 1 to 120 characters: fail loudly
    # here instead of shipping an entry the scorer would reject.
    if not 1 <= len(text) <= 120 or not text.strip():
        raise SystemExit("entry.txt must be one line of 1 to 120 characters")
    if "\n" in text.strip():
        raise SystemExit("entry.txt must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
