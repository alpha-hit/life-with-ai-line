#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants — make.fun entry.

Brief: one original, funny line (at most 140 characters) about daily
life with AI assistants. A judge compares lines two at a time, humor
first and originality next: a recognisable assistant moment, an
unexpected turn that lands on one reading, a fresh angle, tight
wording, and a laugh that comes from recognition as much as surprise.

WIN METHOD — three original candidates drafted in-session:

A. CHOSEN, the milk project:
   "My assistant turned 'buy milk' into a project plan with
   stakeholders, a deadline, and a follow-up — the cow has declined
   the meeting."
   Sharpest because the escalation is one recognisable assistant
   habit (a two-word errand becomes managed work) told in three
   concrete corporate beats, and the punchline arrives last as a
   new character with agency: the cow, politely opting out. The
   final five words reframe everything before them.

B. REJECTED, the surprise dinner:
   "I asked my assistant to surprise me at dinner; it booked a
   table, sent a calendar invite, and attached a menu pre-read
   with a risks section."
   Specific and true to assistant over-planning, but it is a list
   of three gags of equal weight rather than one turn, and at
   exactly 140 characters it sits on the gate's edge.

C. REJECTED, the microwave spillover:
   "I now say 'make it shorter' to people and 'great, thanks!' to
   the microwave, so living with an assistant has ruined us both."
   A fresh angle (assistant habits leaking into human speech), but
   "ruined us both" explains the joke instead of picturing it, so
   the laugh is softer than the cow's refusal.

The program is deterministic and standard-library only. It writes
the one line to entry.txt in $MAKEFUN_OUTPUT_DIR when set (the
grader points that at /output), otherwise ./entry.txt, and prints
the line.
"""

import hashlib
import os
import sys

LINE = (
    "My assistant turned 'buy milk' into a project plan with "
    "stakeholders, a deadline, and a follow-up — the cow has "
    "declined the meeting."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if line != line.strip():
        raise ValueError("no stray surrounding whitespace")
    # Pinned shape of the chosen line: 133 characters, 23 words, and
    # the written file (line plus newline) is 136 UTF-8 bytes with
    # this digest, so any accidental edit fails loudly instead of
    # shipping a different joke than the one reviewed.
    if len(line) != 133 or len(line.split()) != 23:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "fc277a5ba96258103143c781f8a4638d31b9b2fb170401673bffa848b1880cea":
        raise ValueError("pinned digest changed")
    # The beats must arrive in order with the punchline last: the
    # errand, the corporate escalation, then the cow opting out.
    beats = ("My assistant turned 'buy milk'", "project plan",
             "stakeholders", "a deadline", "a follow-up",
             "the cow has declined the meeting.")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    if not line.endswith("declined the meeting."):
        raise ValueError("punchline must come last")
    # Worn-out assistant-joke filler stays out of the chosen line.
    lowered = line.lower()
    for stale in ("as an ai", "great question", "bullet points",
                  "hallucinated", "sorry", "calendar invite",
                  "microwave", "apologized", "apologised"):
        if stale in lowered:
            raise ValueError("stale or generic phrase crept in: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
