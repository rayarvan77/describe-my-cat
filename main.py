"""Describe Your Cat in One Line — make.fun entry.

Writes one cat description to /output/entry.txt and prints it.
Python 3.13 standard library only; deterministic, no network, no clock.
"""

import os

ENTRY = "My cat is a ginger thief who holds a 4 a.m. meeting on my chest to discuss why his bowl — filled at midnight — is now, tragically, empty."

# The gate allows 1 to 200 characters; fail loudly instead of shipping
# an entry the scorer would mark invalid.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
