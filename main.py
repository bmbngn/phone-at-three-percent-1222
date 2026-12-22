#!/usr/bin/env python3
"""One-line comedy entry: a phone at 3% battery, spending its last strength.

Drafting notes (first pass, written in this session):

The gate is simple and unforgiving: one original funny English sentence,
1-140 characters of UTF-8 in /output/entry.txt, spoken by a phone whose
battery has just hit 3% and is about to die. The judge compares lines two
at a time on, in order: on-subject single sentence, a real laugh with a
surprising turn, originality of the take, instant clarity on first read,
and sounding like a device at 3% without feeling crammed into the limit.
A line that needs explaining earns nothing, and wordplay for its own sake
does not count, so the joke has to be a situation, not a pun.

Angles considered and rejected as the field's obvious centre of gravity:
  * The dramatic last will / goodbye speech ("tell everyone I loved
    them") -- thousands of entries will do deathbed melodrama; it is
    sentiment, not a turn, and the twist never arrives.
  * "Tell my charger I love her" and its cousins -- a ready-made cliché;
    any judge has seen it before the contest opened.
  * Dying mid-navigation or with the torch on ("the map says turn left,
    I say goodnight") -- the two most literal uses of a dying phone,
    so the premise does all the work and the punchline is predictable.
  * Googling "how long does 3% last" -- meta and instant, but it is the
    first meta idea everyone reaches, and the arithmetic (3% becoming
    2%) is the whole joke.
  * The 6:30 alarm that will never ring -- a real recurring pain, but
    the laugh is mostly schadenfreude about tomorrow, and "sleep tight,
    optimist" tags feel borrowed.

What survives the filter is a derivative, specific, petty pain: the
phone has spent its whole life autocorrecting its owner, usually
against them, and at 3% it gets exactly one last intervention. The
owner's most dishonest habitual text is "on my way" sent from bed.
Spending the final charge to correct that lie into "in my bed" gives:
a premise stated in the first few words (3% left, one last autocorrect),
a concrete quoted before/after the reader can picture instantly, the
punchline landing in the second half, and a petty tag accusing the
owner of a year of dishonest texts. It sounds like a device (it acts
through a device feature, calmly, on a budget of remaining charge),
needs no explanation, and is not the joke anyone writes first.

Arithmetic/budget consistency check: one autocorrect is a plausible
final act for 3%; nothing in the line spends the same charge twice or
claims a second miracle after the first. "All year" is a duration the
phone can credibly have witnessed, unlike claims about the owner's
whole life. No numbers besides 3% are needed, so no figure can
contradict another (the L42 arithmetic-audit lesson applied by
subtraction rather than by adding more numbers).

First-pass line (to be tightened): it ran long, front-loaded the
explanation, and put the quoted swap too late, so the tag had no room
to breathe. Revision will cut the throat-clearing, move the swap into
the second half, and keep the whole thing comfortably under 140
characters so it never feels crammed against the limit.

Revision notes (second pass):

Cut "I only have ... battery left, so before I die I am using my very
last autocorrect to change your" -- nineteen words of throat-clearing
before anything funny happens, and "before I die" drags the line back
toward the generic deathbed angle rejected above. The premise only
needs "3% left" plus the spending decision: "so I'm spending it on one
last autocorrect" keeps the budget logic (the charge is spent once, on
one act) in half the words and sounds like a device allocating its
final resource rather than a person giving a speech.

The quoted swap now uses "becomes" instead of "to change your X to Y",
which reads like the phone narrating its own edit in real time and
puts 'in my bed' -- the actual punchline -- past the midpoint of the
line, where a one-liner's turn belongs. Keeping both quoted fragments
short ('on my way' / 'in my bed') makes the before/after scannable in
one glance; longer quoted texts would slow the first read the judge
rewards.

The freed characters buy the tag the draft had no room for: "the first
honest text you've sent all year." That tag is the petty, specific
accusation that turns a cute autocorrect gag into a judgement on the
owner, and "all year" stays inside what the phone could have witnessed
while still stinging. It also ends the sentence on the laugh instead
of on the mechanism. Deliberately no exclamation mark: the calm,
matter-of-fact device voice is funnier than panic here, and the judge
brief explicitly credits "the calm or the panic of a device at 3%".

Final line check against the brief, in order: (1) one English sentence,
on-subject, under 140 characters with headroom; (2) the turn is the
lie being corrected, not a pun; (3) autocorrect-as-final-act is a
derivative angle, away from wills, chargers, maps and torches;
(4) premise and joke both land on first read, no explanation needed;
(5) it sounds like a phone spending a budget, and the length leaves
breathing room rather than feeling crammed. Title for the entry,
following the concrete-claim lesson (L25): name the swap and the 3%,
not a clever abstraction.
"""

import os

LINE = (
    "3% left, so I'm spending it on one last autocorrect: "
    "'on my way' becomes 'in my bed,' the first honest text "
    "you've sent all year."
)


def main() -> None:
    line = LINE.strip()
    # Gate asserts: one sentence, 1-140 characters, on-subject.
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1..140"
    assert line.endswith("."), "must read as one finished sentence"
    assert line.count(".") == 1, "exactly one sentence"
    assert "3%" in line, "the dying-battery premise must be explicit"
    assert line.isascii(), "plain ASCII keeps the UTF-8 gate trivially safe"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        # Local test fallback only; the grader provides /output.
        out_path = "/tmp/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line)
    print(f"wrote {len(line)} chars to {out_path}: {line}")


if __name__ == "__main__":
    main()
