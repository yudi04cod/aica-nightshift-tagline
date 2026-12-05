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


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
