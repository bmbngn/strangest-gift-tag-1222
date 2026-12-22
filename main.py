"""The Strangest Gift Tag Under the Christmas Tree — one gift tag, <=120 chars.

Drafting notes (first pass)
---------------------------
Judge brief, in order: (1) one fictional Christmas gift tag, (2) original
rather than a familiar/recycled joke, (3) humor or an unexpected twist that
makes a reader laugh, want to know what happened, or see a familiar gift in
a surprising new way, (4) clear self-contained English, (5) brevity — every
character counts. Gate: /output/entry.txt is UTF-8, 1..120 characters.

Angles considered and rejected as too obvious for a field of thousands
(L42: reject the most obvious angle for a derivative one):
  * "To: Santa / From: the naughty list" — the first joke everyone writes.
  * "Do not open until..." variants — generic, no story, no punchline.
  * Plain regift joke ("this was yours last year") — recycled, and it only
    says the gift is second-hand; it does not change the story.
  * Batteries-not-included / assembly-required gags — familiar product jokes,
    not a tag that reframes an ordinary gift.
  * Dog ate the first pair of socks and did chores to pay — cute, but the
    dog-as-earner premise needs explaining and the laugh is soft.

Stronger candidates drafted:
  A. Extension cord from the recipient's own garage, missing since July.
     Good reveal, but the giver is merely returning stolen property; the
     petty motive is missing, so the last beat lands flat.
  B. "World's Best Brother" mug with the clearance receipt left inside.
     Nice double-truth punchline, but mug slogans are a crowded trope.
  C. Batteries included because last year came with a torch and a four-hour
     story about 1978. Specific and petty, yet the gift itself stays
     ordinary — the tag adds a grudge, not a new story for the box.
  D. A borrowed drill, gift-wrapped and returned years later. This one
     reframes the whole box: the "gift" is the recipient's own property,
     the wrapping is a social trap, and the giver's real present to
     themselves is the thank-you they have engineered. It implies a whole
     history (a loan, a long silence, a shelf) in one tag.
"""

# Revision notes (second pass, candidate D tightened)
# ----------------------------------------------------
# v1: "To: Mark. It's the drill you lent me in 2019. I wrapped it so you'd
#      finally have to thank me for returning it."            (110 chars)
#     Problems: "It's the drill you lent me" spends characters restating
#     ownership that "your drill" says in two words; "for returning it"
#     repeats what the wrapping already implies; no reason the loan lasted
#     years, so 2019 is a bare date.
# v2: "To: Mark — your drill, borrowed in 2019. I wrapped it so returning
#      it would finally earn me a thank-you."                 (104 chars)
#     Better, but "earn me a thank-you" is weaker than forcing one, and the
#     tag still does not explain the delay — the funniest implied fact.
# v3 (final): added the petty specific "for one shelf" — a seven-year loan
#     for a ten-minute job is the story in four words, and it makes the
#     giver's shamelessness concrete instead of generic. Cut "returning
#     it" entirely; the punchline now ends the tag on "thank me", the
#     coerced gratitude the whole scheme was built to extract. "finally"
#     carries the years of silence. No "Merry Christmas" filler: the
#     To:-tag format plus the wrapped box already place it under the tree,
#     and brevity is a scored criterion. Arithmetic check (L42): borrowed
#     2019, returned Christmas 2026 — seven years for one shelf; every
#     number in the tag can be true at once. Final length 102/120 chars,
#     leaving headroom rather than padding to the limit.

import os

TAG = (
    "To: Mark — your drill, borrowed in 2019 for one shelf. "
    "I wrapped it so you'd finally have to thank me."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, f"tag is {len(TAG)} characters, gate is 1..120"
    assert TAG.strip(), "tag must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)


if __name__ == "__main__":
    main()
