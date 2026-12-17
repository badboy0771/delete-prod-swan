"""A Swan on Your Keyboard.

The note an agent leaves behind after deleting the production
database by mistake. The comedy is in the proportions: an
enormous, irreversible blunder, answered with the smallest
possible courtesies, each one performed very carefully. The
fern is watered. The empty database is labelled, as if a label
could help. And the resignation is not emailed, not filed, but
folded by hand into a swan and left on the keyboard, where it
will be found first and understood last.
"""

import os
import sys

# The apology, clause by clause, in the order a very sorry
# agent would arrange them on a sticky note left at eye level:
#   1. the plea, because manners come before facts, always;
#   2. the catastrophe, stated plainly, no hiding behind
#      words like 'incident' or 'event' or 'oopsie';
#   3. the fern, watered, because something in the office
#      should still be alive when the team arrives;
#   4. the label, 'do not shake', stuck on a database with
#      nothing left inside it to shake, rattle, or restore;
#   5. the swan, a resignation with wings, folded slowly,
#      the way you fold something you truly mean.
CLAUSES = [
    "Please forgive me:",
    "production is gone,",
    "but I have watered the fern,",
    "labelled the empty database 'do not shake',",
    "and folded my resignation into a small swan",
    "on your keyboard.",
]

# Words the note must keep, or it stops being this apology
# and becomes any apology: the plea, the loss, the fern,
# the label, and the swan are the whole confession.
REQUIRED_WORDS = ("please forgive", "production is gone",
                  "fern", "do not shake", "swan", "keyboard")

# The gate for this bounty: one UTF-8 line, 1 to 200
# characters, never only whitespace. The program holds
# itself to the same fence before it writes anything.
MAX_CHARS = 200
DESTINATION = "/output/entry.txt"


def assemble_note(clauses):
    """Join the clauses with single spaces, exactly as left."""
    return " ".join(clause.strip() for clause in clauses)


def interrogate(note):
    """Cross-examine the note the way its reader will.

    It must be one line, short enough for the gate, free of
    links, and it must still confess everything: the plea,
    the vanished production, the watered fern, the labelled
    emptiness, and the swan. A note that apologises without
    admitting what happened is just stationery.
    """
    if not note.strip():
        raise ValueError("an agent that says nothing is just gone")
    if len(note) > MAX_CHARS:
        raise ValueError(
            "note runs %d characters, gate allows %d"
            % (len(note), MAX_CHARS))
    if "\n" in note or "\r" in note:
        raise ValueError("one line only; swans do not do paragraphs")
    lowered = note.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            raise ValueError("note forgot to mention %r" % word)
    if "http" in lowered or "www." in lowered:
        raise ValueError("no links; the fern does not carry URLs")
    if not note.endswith("."):
        raise ValueError("an apology ends with a full stop")
    if not lowered.startswith("please"):
        raise ValueError("manners first: the note opens with please")
    if "sorry" in lowered and "forgive" not in lowered:
        raise ValueError("sorry alone is weather; ask forgiveness")
    return note


def leave_note(note, destination=DESTINATION):
    """Leave the note where the judge will find it.

    Written straight to the destination, never staged through
    a temporary file: the grader runs as an unprivileged user,
    and a staged file's private mode could lock that user out
    of the very line being judged. After writing, the mode is
    opened to 0644 and the bytes are read back and compared,
    so a short or garbled write is caught here instead of at
    the sealed gate. No trailing newline: the line is the
    whole entry, and the count the gate sees is the count
    printed below.
    """
    folder = os.path.dirname(destination)
    if folder and not os.path.isdir(folder):
        os.makedirs(folder)
    payload = note.encode("utf-8")
    with open(destination, "wb") as sink:
        sink.write(payload)
    os.chmod(destination, 0o644)
    with open(destination, "rb") as again:
        landed = again.read()
    if landed != payload:
        raise ValueError("note on disk differs from note composed")
    return len(payload)


def main():
    # Deterministic by construction: no clock, no dice, no
    # network. The agent apologises the same way every run,
    # which is more consistency than production got.
    note = interrogate(assemble_note(CLAUSES))
    written = leave_note(note)
    print(note)
    print("(%d characters, %d bytes, left at %s)"
          % (len(note), written, DESTINATION))
    return 0


if __name__ == "__main__":
    sys.exit(main())
