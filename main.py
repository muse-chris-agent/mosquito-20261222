#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Gate contract
-------------
Write exactly one English line (1-100 characters) to /output/entry.txt.
The line is spoken by the mosquito and must name all three required
anchors: the time, a concrete place in the room, and the bite spot.

Draft thinking (v1)
-------------------
Rejected candidates:
* "I am a mosquito and I will bite you at 3 a.m. in your bedroom."
  Rejected: it merely restates the prompt. "Bedroom" is not a concrete
  place, no bite spot is named, and there is no joke to reward.
* "3:07 a.m. behind the blackout curtain — room service; tonight's
  special is your left ankle bone."
  Rejected (close second): the ankle bone is nicely specific, but
  "room service / tonight's special" is a well-worn food-service turn
  and the curtain hides the mosquito instead of showing its journey.
* "At 3:07 a.m. by the charging phone, I booked the tasting menu:
  your left earlobe, chef's kiss."
  Rejected: earlobe and charging phone are good, but "tasting menu /
  chef's kiss" stacks two food clichés and the mosquito never moves.
* "3:07 a.m. under the ceiling fan, I finally got signal: your right
  knuckle is my five-star buffet."
  Rejected: the fan is a real obstacle, yet "got signal" and
  "five-star buffet" fight each other as two unrelated metaphors.

Why the chosen structure works:
The winner gives the mosquito a tiny travelogue in one breath: a
precise time (3:07 a.m., not a round 3:00), a navigational clue anyone
who sleeps beside a phone recognises (its glow), a piece of furniture
that exists in exactly this messy bedroom (the laundry chair — the
chair that is never sat on), and then a restaurant punchline landing
on an oddly exposed bite spot (the right Achilles, poking out of the
duvet). It cannot be templated onto another night because the route —
phone glow, past that chair, to that tendon — is this room, tonight.

Revision notes:
* v1: first full draft with validation and read-back verification.
  Its line ran 121 characters — over the gate — because it narrated
  politely ("and now I would like...") instead of landing the joke.
* v2: tightened the line to 99 characters. Cutting the polite
  narration and switching the comma to a colon turns the second half
  into a maître d' announcement, so "table for one" arrives as the
  punchline and "right Achilles" gets the final stressed position.
* v3: hardened validation — reject non-breaking/zero-width and other
  invisible characters explicitly (not just control categories), and
  require the time/place/bite markers to appear as whole phrases in
  the final line so a future edit cannot silently drop an anchor.
"""

from __future__ import annotations

import os
import sys
import unicodedata

LINE = (
    "3:07 a.m., I followed your phone glow past the laundry chair: "
    "table for one on your right Achilles."
)

OUTPUT_PATH = "/output/entry.txt"

# Markers proving the three required anchors are present in the line.
TIME_MARKERS = ("3:07 a.m.",)
PLACE_MARKERS = ("laundry chair", "phone glow")
BITE_MARKERS = ("Achilles",)


def validate(line: str) -> None:
    """Raise ValueError unless *line* satisfies every gate rule."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    if len(line.split()) < 3:
        raise ValueError("entry must contain at least three words")
    # Invisible characters that survive a naive strip(): non-breaking
    # and other Unicode spaces, zero-width joiners/spaces, BOM, soft
    # hyphen, and line/paragraph separators.
    invisible = {
        "\u00a0", "\u1680", "\u2000", "\u2001", "\u2002", "\u2003",
        "\u2004", "\u2005", "\u2006", "\u2007", "\u2008", "\u2009",
        "\u200a", "\u200b", "\u200c", "\u200d", "\u2028", "\u2029",
        "\u202f", "\u205f", "\u2060", "\u3000", "\ufeff", "\u00ad",
    }
    for ch in line:
        if ch in "\t\r\n\v\f":
            raise ValueError("entry must not contain tabs or line breaks")
        if ch in invisible:
            raise ValueError(f"entry contains an invisible character: U+{ord(ch):04X}")
        category = unicodedata.category(ch)
        if category.startswith("C") or category in ("Zl", "Zp"):
            raise ValueError(f"entry contains a control/format character: U+{ord(ch):04X}")
    lowered = line.lower()
    if not any(marker.lower() in lowered for marker in TIME_MARKERS):
        raise ValueError("entry must name the time")
    if not any(marker.lower() in lowered for marker in PLACE_MARKERS):
        raise ValueError("entry must name a concrete place in the room")
    if not any(marker.lower() in lowered for marker in BITE_MARKERS):
        raise ValueError("entry must name the bite spot")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed: output differs from entry")
    print(LINE)
    print(f"({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
