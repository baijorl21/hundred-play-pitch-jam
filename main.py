#!/usr/bin/env python3
"""Write the Rent-a-Ghost pitch to /output/entry.txt.

Four lines exactly: Name, Hook, Core loop, Why replay. The pitch
sells replayability first: a new procedural house and family every
night, earnings that unlock new hauntings, and exorcists hired by
families who endured you.
"""

import os

PITCH = """Name: Rent-a-Ghost
Hook: You are a freelance ghost paid per scream, hired to haunt a new family every night and clock out before sunrise.
Core loop: In the first 30 seconds you drift through walls, flicker the kitchen light, and slam a door behind Dad as he investigates, spiking the family's fear meter.
Why replay: Every night deals a procedurally built house and a family with different fears, routines, and a dog that can see you; earnings unlock new hauntings, and families who endure you hire exorcists, so no two scares play alike."""


def main():
    text = PITCH.strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    text = "\n".join(lines)
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, "entry must be 1 to 800 characters"
    assert len(text.split()) <= 120, "pitch must stay within 120 words"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
