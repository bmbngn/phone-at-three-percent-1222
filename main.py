#!/usr/bin/env python3
"""Write the one-line entry for the dying-phone comedy contest.

Design notes
------------
The previous angle for this contest -- a bank verification code the
owner cannot read in time -- scored in the bottom half of a field of
thousands, so this resubmission abandons that whole family of jokes
(codes, chargers, maps, flashlights, last-words-to-family) for a
derivative, recurring phone pain: the late-night text from an ex.

The twist is motive.  The phone is not failing its owner at 3%; it
is spending its last charge heroically, dying on purpose before the
owner can answer.  Three concrete details make the scene land on a
first read without any explanation:

* "my last 3%" anchors the premise in the phone's own voice;
* "2 a.m." plus the quoted "'u up?'" is the whole bad decision in
  four characters of quoted text;
* "you're welcome" is held to the very end, so the phone's smug
  self-congratulation is the punchline rather than a setup word.

At 100 characters the line sits well inside the 140-character gate,
so it reads as a spoken sentence instead of a crammed one, and it is
a single sentence with a single turn: heroic death, revealed as
intervention.

The program is deterministic and standard-library only: it validates
the fixed entry against the contest gate, then writes it as UTF-8 to
``/output/entry.txt`` (or ``$OUTPUT_PATH`` when that is set, which
lets the same code be tested outside the grading sandbox).
"""

import os
from pathlib import Path

ENTRY = (
    "With my last 3%, I'm heroically dying before you can answer "
    "your ex's 2 a.m. 'u up?'—you're welcome."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> str:
    """Return ``text`` if it satisfies the contest gate, else raise.

    The sealed gate itself only requires UTF-8 text of 1-140
    characters that is not only white space.  The extra checks here
    guard the judge brief as well: one spoken sentence, on one line,
    in the voice of a phone that is actually at 3%, ending with the
    punchline's full stop rather than trailing off.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not carry surrounding white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "3%" not in text:
        raise ValueError("entry must speak from the 3% battery moment")
    if not text.endswith("."):
        raise ValueError("entry must end as a complete sentence")
    # The quoted text message contains its own question mark; count
    # sentence-ending punctuation outside that quote so the entry
    # stays one sentence rather than drifting into two.
    unquoted = text.replace("'u up?'", "'u up'")
    endings = sum(unquoted.count(mark) for mark in ".!?")
    # "2 a.m." contributes two abbreviation stops plus the final one.
    if endings != 3:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def output_path() -> Path:
    """Resolve the output path, honouring the OUTPUT_PATH override."""
    return Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
