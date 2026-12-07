#!/usr/bin/env python3
"""Entry for make.fun bounty "The Hundred-Play Pitch Jam".

Writes exactly one four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds) and
Why replay (what changes every run).

The pitch is SWITCHBOARD, 1957: a switchboard operator in a town where
the dead still dial in, each patched line costing one minute of the
operator's own life, with 8 of 36 callers shuffled per shift and the
last call always from Rosa, the operator's mother, dead 11 years.

Deterministic: no network, no randomness, no files read outside this
repo. The pitch is 426 characters and 81 words, inside the 1-800
character and 120-word gates; the byte tie-break favours smaller
entries, so it is kept short on purpose.
"""

import os

PITCH = (
    "Name: SWITCHBOARD, 1957\n"
    "Hook: You connect calls for a town where the dead still dial in, "
    "and each line you patch costs you one minute of your own life.\n"
    "Loop: In the first 30 seconds you plug two cords, hear a widow ask "
    "for her husband's voice, and choose which of 3 lines to connect.\n"
    "Replay: Each shift shuffles 8 of 36 callers, and the last call is "
    "always from Rosa, your mother, dead 11 years, asking why you never "
    "answered."
)


def write_entry(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    assert 1 <= len(PITCH) <= 800, "pitch must be 1-800 characters"
    assert PITCH.count("\n") == 3, "pitch must be exactly 4 lines"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    write_entry(os.path.join(output_dir, "entry.txt"), PITCH)


if __name__ == "__main__":
    main()
