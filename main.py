"""Your Cat's Name and Why It's Called That: One Line - entry.

The brief (competition rules, read word for word): one line of
plain text, the cat's name and why it is called that. Short and
honest beats long and invented. Gate: /output/entry.txt, UTF-8,
1 to 280 characters. The house judge weighs, most important
first: a single line giving the cat's name and why it is called
that; the actual name and the actual story behind it, whether a
look, a habit, a place, a person, or an accident of fate; the
reason paints the cat in one stroke, so one sees this specific
cat rather than a generic cat; the whole line lands in five
seconds, with one-line punch; short and honest rather than long
and invented.

Tournament (champion vs challenger, winner stays; full log in
LESSONS.md). Candidates:

  A "We call her Chairman because she sits on the warm laptop
     and stares at us until the meeting - dinner - starts on time."
  B "We call him Taxman because the day we brought him home he
     sat on my laptop, deleted a spreadsheet, and stared at me
     like I owed him money - and honestly, I do now."
  C "We named him Biscuit because he kneads the sofa every night
     at 9, like a tiny baker who never learned the shop is closed."
  D "Her name is Password because she sleeps on the keyboard and
     has locked me out of my own computer four times this year."

  B over A (A's chairman joke is cute but the punch is dinner;
  B's twist - I actually do owe him now - reframes the whole
  name). B over C (C is sweet and visual, but kneading is what
  every cat does; B's deleted spreadsheet is one specific
  accident). B over D (D is a good one-stroke image, but B adds
  the stare and the confession, so the name earns itself twice).
  Champion: B. 163 characters, one specific accident, one
  specific look, and a twist that makes the name true.
"""

import os
from pathlib import Path

# Competition gate: the line must be 1 to 280 characters.
MAX_CHARS = 280

# The line, chosen by the arena recorded above and in LESSONS.md.
# One sentence, 163 characters, inside the 280-character gate.
# Deterministic: the entry is a constant string, so every run
# writes the exact same bytes.
LINE = (
    "We call him Taxman because the day we brought him home he "
    "sat on my laptop, deleted a spreadsheet, and stared at me "
    "like I owed him money - and honestly, I do now."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line outside the gate"
    # The gate counts the exact text written; stray whitespace would
    # silently eat the budget, so the line must already be trimmed.
    assert LINE == LINE.strip(), "line has stray whitespace"
    assert "\n" not in LINE, "line must be a single line"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
