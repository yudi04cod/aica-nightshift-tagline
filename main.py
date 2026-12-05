#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one original tagline for Nightshift to /output/entry.txt.

The tagline names what Nightshift actually measures -- every x402
agent payment, on-chain -- and carries the honesty angle: when the
numbers are wrong, they get corrected in public.

Deterministic: no input, no network, no randomness, no clock. The
same bytes are written on every run.
"""

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and corrects the count in public."


def validate(tagline: str) -> None:
    """Check the tagline meets the contest shape before it is written.

    Rules: non-blank, a single line, 1-100 characters, under 15 words.
    Raises SystemExit with a clear message on the first failing rule.
    """
    if not tagline or not tagline.strip():
        raise SystemExit("tagline must not be blank")
    if "\n" in tagline or "\r" in tagline:
        raise SystemExit("tagline must be a single line")
    if not 1 <= len(tagline) <= 100:
        raise SystemExit(f"tagline must be 1-100 characters, got {len(tagline)}")
    words = tagline.split()
    if len(words) >= 15:
        raise SystemExit(f"tagline must be under 15 words, got {len(words)}")


def main() -> None:
    validate(TAGLINE)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
