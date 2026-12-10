#!/usr/bin/env python3
"""A short letter to a friend after their first crypto mistake.

Four candidates were weighed against the published judge brief, in
its own order: (1) truly a letter to a friend after a first crypto
mistake, (2) one honest, earned, specific lesson, (3) encouragement
without flattery, (4) plain spoken, from someone who has been there,
(5) a clear turn and an ending to hold on to.

  A "Call it tuition and move on." Warm and letter-shaped, but the
    lesson was the familiar tuition metaphor rather than anything
    the friend could actually do differently next time.
  B "Never act while you feel urgent." Honest and relatable, and
    the shame was named well, yet urgency is hard to recognise
    from inside it, so the lesson stayed abstract.
  C "The system is unforgiving, not you stupid; read every address
    twice." Kind, but it assumed one particular mistake and slid
    toward a checking routine -- close to a list of tips.
  D "Never make the first version of anything big." Selected. It
    opens on the exact feeling (sick stomach, hot face, refreshing
    a screen that will not change), admits to the same bargaining,
    then leaves a single concrete habit that covers sending,
    buying and trusting something new. The encouragement makes no
    promises about the money; it returns the friend's competence
    and ends on company rather than advice: smaller, together.
"""
import os

LETTER = (
    "Dear friend,\n"
    "\n"
    "Your first crypto mistake has a particular feeling: sick "
    "stomach, hot face, refreshing the screen as if staring could "
    "undo the click. The shame can hurt more than the money. I have "
    "sat there too, bargaining with a transaction that was already "
    "gone.\n"
    "\n"
    "Here is the one lesson mine left me: never make the first "
    "version of anything big. Send a little first. Buy a little "
    "first. Wait until it lands and you understand what happened. "
    "Small is not timid; it is how you stay in the game long enough "
    "to learn.\n"
    "\n"
    "You did not prove you are bad at this. You paid, painfully, "
    "for a real lesson \u2014 and you are still here to use it. Rest "
    "tonight. Tomorrow, we go smaller, together."
)


def check(letter: str) -> None:
    """Hold the letter to the gate and to its own shape.

    The scorer counts the file, so the trailing newline written
    below is counted here too: the whole file must sit inside
    1-700 characters and not be only white space.
    """
    written = letter + "\n"
    if not 1 <= len(written) <= 700:
        raise ValueError(f"entry is {len(written)} characters, gate is 1-700")
    if not letter.strip():
        raise ValueError("entry must not be only white space")
    if not letter.startswith("Dear friend,"):
        raise ValueError("it has to read as a letter to a friend")
    if "first crypto mistake" not in letter:
        raise ValueError("the letter must name the occasion")
    if letter.count("one lesson") != 1:
        raise ValueError("one lesson only, not a stack of advice")
    if "\t" in letter or "  " in letter:
        raise ValueError("plain, clean text only")


def main() -> None:
    check(LETTER)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LETTER + "\n")


if __name__ == "__main__":
    main()
