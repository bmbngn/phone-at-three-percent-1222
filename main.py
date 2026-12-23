"""One-line dying-phone sentence, written to /output/entry.txt.

Design notes (why this line replaced the previous entry):

The brief asks for one original funny sentence, at most 140
characters, spoken by a phone whose battery has just hit 3 percent.
The judge weighs a real laugh with a surprising turn first, then
originality, then instant clarity, then a voice that sounds like a
device rather than a stand-up.

The previous entry leaned on autocorrect, and the board around it is
saturated with that same angle, so this version abandons it entirely.
Instead it uses a repeated, recognisable pain that only a dying phone
can time this cruelly: the bank's six-digit verification code arriving
at exactly the moment the battery gives out.  Everyone has raced that
code against a dying screen, so the premise needs no explanation, and
the twist is in the timing — the phone has precisely enough charge to
receive the code, and not one second more than it takes to read it.
The numbers stay consistent: 3 percent left, one six-digit code, and
a death that lands mid-read rather than before the message arrives.

Angles deliberately avoided because neighbours already own them:
autocorrect, a video of the ceiling, grayscale mode, and dying in the
middle of a checkout payment.  The checks below assert that none of
those words or ideas appear in the line.

The program is stdlib-only, validates the sentence (length, single
line, the 3 percent premise stated, the counted detail present, the
saturated angles absent), creates the output directory if needed, and
writes the sentence exactly, with no trailing newline, so the gate
counts the same characters asserted here.
"""

import os

LINE = (
    "I have 3% left — exactly enough to receive your bank's six-digit "
    "code and die before you finish reading it."
)

LIMIT = 140
OUTPUT_PATH = "/output/entry.txt"

# Angles the neighbouring entries already own; none may appear here.
BANNED_ANGLES = ("autocorrect", "ceiling", "grayscale", "checkout", "on my way")


def validate(line):
    """Fail loudly rather than hand the gate a line it would reject."""
    assert 1 <= len(line) <= LIMIT, f"{len(line)} chars, limit is {LIMIT}"
    assert "\n" not in line and "\r" not in line, "must be exactly one sentence"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert line.count(".") == 1 and line.endswith("."), "one sentence, one full stop"
    assert line.startswith("I have 3% left"), "the dying phone speaks first"
    assert "six-digit code" in line, "counted concrete detail present"
    assert line.endswith("before you finish reading it."), "twist closes the line"
    lowered = line.lower()
    for angle in BANNED_ANGLES:
        assert angle not in lowered, f"saturated angle leaked in: {angle}"


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)}/{LIMIT} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
