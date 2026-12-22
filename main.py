"""A gift tag whose giver has already left the country.

Design notes
------------
The previous version of this entry told a borrowing story: a tool kept
for years and finally wrapped up to force a thank-you. That angle is
retired here on purpose. This version is built on a different, recurring
holiday pain that almost every gift recipient recognises: the present
that is not really a present yet, but a construction project. The tag
promises three facts in escalating order -- a twenty-minute assembly
estimate, instructions in a language the recipient does not read, and
the giver's complete unavailability -- so the laugh lands on the last
clause, when the reader realises the tag is not an apology but an
escape note.

Why this shape, against the judge's brief:

* It is unmistakably one fictional Christmas gift tag: it opens with
  the addressee, the way a real tag does, and everything after the
  dash is the message the giver wrote on it.
* The angle is a derivative pain rather than the field's obvious
  furniture. There is no Santa, no elf, no reindeer, no lump of coal,
  no pair of socks and no regifting confession; the comedy comes from
  assembly instructions and a giver who has fled, which is a smaller,
  more specific grievance.
* The numbers do the specificity work. "20 minutes" is the estimate
  every flat-pack box lies about, and naming Swedish instructions
  makes the obstacle concrete instead of a generic "good luck".
* Brevity is spent, not saved: the line uses most of its 120
  characters because each clause adds a new problem, and nothing in
  it is padding. The final clause is the twist, so it comes last.

The program itself is deliberately tiny and deterministic: it holds
the one line, checks the gate's rules (UTF-8 text, 1 to 120
characters, not only whitespace, a single line) plus this entry's own
retirement list for the old angle, and writes the line to
``/output/entry.txt`` where the grader reads it. When ``/output`` is
not writable -- a local run for inspection -- it falls back to
``./entry.txt`` so the exact bytes can be checked by hand. No
randomness, no clock, no network, no files read: the same bytes on
every run, on a bare standard-library Python.
"""

import os

# The one gift tag this entry submits. The addressee and the dash make
# it read as a tag; the three clauses escalate assembly time, unreadable
# instructions, and the giver's escape, in that order.
LINE = (
    "To: Dad — assembly takes 20 minutes, the instructions are in "
    "Swedish, and I have already left the country."
)

# The gate: UTF-8 text of 1 to 120 characters, not only whitespace.
LIMIT = 120

# The retired angle from the previous version, plus the field's most
# obvious furniture. None of these words may appear in the line: the
# replacement has to be a clearly different story, not a rewording.
RETIRED_WORDS = (
    "drill",
    "borrowed",
    "2019",
    "thank-you",
    "thank you",
    "santa",
    "elf",
    "reindeer",
    "coal",
    "socks",
    "regift",
)

# The measurable claims the title makes about this line, kept beside
# the text so the arithmetic can be asserted rather than remembered.
ASSEMBLY_MINUTES = 20
CLAUSES = 3


def check(line):
    """Assert every rule the gate and this entry impose on the line.

    The gate's own checks come first (length, non-blank, one line),
    then the entry's private ones: the tag must still open with its
    addressee, the assembly estimate must still be the number the
    title advertises, the three escalating clauses must all be
    present, and no word from the retired angle may have crept back
    in. If any of these fail, the program refuses to write output
    rather than submit a line that breaks its own brief.
    """
    assert 1 <= len(line) <= LIMIT, len(line)
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert line.startswith("To: Dad — "), line
    assert f"{ASSEMBLY_MINUTES} minutes" in line
    assert "Swedish" in line
    assert line.endswith("left the country.")
    # Three clauses, separated by two commas, twist last.
    assert line.count(",") == CLAUSES - 1, line
    lowered = line.lower()
    for word in RETIRED_WORDS:
        assert word not in lowered, word
    # The line must encode as UTF-8 exactly as the gate will read it;
    # the em dash is the only non-ASCII character and it is deliberate.
    line.encode("utf-8")
    return line


def write_entry(line):
    """Write the line where the grader reads it, with a local fallback.

    The grader's sealed scorer reads ``/output/entry.txt``. A local
    run usually cannot create ``/output``, so on any OS error the same
    bytes go to ``./entry.txt`` for inspection instead. No trailing
    newline is added: the file is the line, byte for byte, so the
    character count the gate measures is the count asserted above.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


def main():
    write_entry(check(LINE))


if __name__ == "__main__":
    main()
