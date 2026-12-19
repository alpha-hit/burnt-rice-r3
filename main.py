#!/usr/bin/env python3
"""Save the Burnt Rice: three-step kitchen rescue (make.fun entry).

The grader runs this program and judges the text it writes to
``entry.txt`` in the output directory (1-280 UTF-8 characters,
exactly three short steps in English).

Candidate variants drafted in-session (win method):
A. CHOSEN - cold wet-towel brake (60 seconds, never stir), shallow
   spoon skimming that stops 2 cm above the crust and sacrifices
   that layer, then spread thin under a damp towel for 3 minutes
   to draw out smoke before fluffing. Sharpest because every step
   carries an exact time or distance, uses only pot/towel/spoon/
   bowl already at hand, adds no water to the grains (texture
   stays fluffy), and the named sacrifice layer is the memorable
   move that keeps charred bits out.
B. Rejected - lid-on wet-towel rest, finger-width buffer, fanning
   the bowl with the lid. The lid-fan is vivid but fanning hot
   rice cools it fast and the finger-width measure is vaguer
   than 2 cm; weaker on texture and precision.
C. Rejected - venting smoke by cracking the lid, flat spoonfuls
   until grains turn tan, cold damp towel cover. Practical, but
   venting alone does not stop the scorch creeping upward, and
   "until tan" risks scooping smoked grains; no hard numbers.

No bread, onion or ice: the judge brief favours only what is
already at hand (pot, lid, spoon, bowl, towel, stove), and a
smoke-sponge ingredient reads as a shopping trip.
"""

import os
import stat

TITLE = "Sixty-Second Brake, Sacrifice Layer"

STEPS = (
    "1. Off the heat: set pot on a cold wet towel 60 seconds; "
    "never stir, or smoke climbs.",
    "2. Skim the pale top in shallow spoon passes into a bowl, "
    "stopping 2 cm above the crust - sacrifice that layer.",
    "3. Spread thin, cover with a damp towel 3 minutes to draw "
    "out smoke, then fluff.",
)

ENTRY = " ".join(STEPS)


def validate(text):
    """Check the gate rules before writing anything."""
    # +1 for the trailing newline written to entry.txt.
    if not 1 <= len(text) + 1 <= 280:
        raise ValueError(f"entry is {len(text) + 1} chars, gate is 1-280")
    if not text.strip():
        raise ValueError("entry is only white space")
    for marker in ("1.", "2.", "3."):
        if marker not in text:
            raise ValueError(f"missing step marker {marker}")
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def output_dir():
    """Where the grader wants entry.txt (MAKEFUN_OUTPUT_DIR)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # The grader reads /output as another user: keep it world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text)


if __name__ == "__main__":
    main()
