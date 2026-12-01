#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun entry.

Builds one pitch line for a completely useless everyday invention and
writes it to /output/entry.txt. Standard library only, deterministic:
the same pitch comes out on every run.
"""

import os

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_pitch() -> str:
    """Assemble the pitch from its beats, in speaking order.

    The pitch is built beat by beat so the structure is visible: address
    the room, name the invention, give it its smart feature, then let the
    feature collapse into the deadpan payoff.
    """
    address = "Investors, meet Napkin 2.0"
    smart_feature = "a smart napkin that detects your spill"
    live_update = "texts you about it in real time"
    payoff = "then sits there and watches you clean it up yourself"

    beats = [address + ":", smart_feature + ",", live_update + ",", payoff + "."]
    return " ".join(beats)


def validate(pitch: str) -> None:
    """The gate: 1-200 characters, one line, not only whitespace."""
    if not pitch.strip():
        raise ValueError("pitch is empty")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    if len(pitch) > MAX_CHARS:
        raise ValueError(
            "pitch is %d characters, over the %d limit" % (len(pitch), MAX_CHARS)
        )


def main() -> None:
    pitch = build_pitch()
    validate(pitch)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(pitch)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != pitch:
        raise ValueError("round-trip check failed: entry.txt differs from pitch")
    print(pitch)
    print("(%d characters)" % len(pitch))


if __name__ == "__main__":
    main()
