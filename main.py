#!/usr/bin/env python3
"""
A one-line late excuse built around a single, very specific scene.

Why this excuse works
---------------------
The joke is not "family stuff came up", which is vague enough to be
forgettable. It pins the delay to one precise moment: the speaker was
already ready at 7:40, so punctuality was genuinely attempted. Then an
82-year-old grandmother appears on a video call, proudly showing a new
tattoo. That image alone is funny because it reverses expectations:
tattoos are usually associated with younger people, and grandmothers
are usually cast as the cautious ones in a family.

The extra twist is the guessing game. She does not simply show the
tattoo and hang up; she makes her grandchild guess which bingo friend
dared her to get it. Now the call has a social obligation attached.
Hanging up would be rude, guessing wrong would be worse, and every
wrong answer presumably earns a story about another bingo friend.
The delay explains itself: nobody escapes that call quickly.

Word-choice notes
-----------------
- "ready at 7:40" proves good intentions with a concrete timestamp
  instead of a generic claim like "I tried to leave on time".
- "82-year-old" is specific enough to picture, and old enough that
  the tattoo lands as a surprise rather than a normal fashion choice.
- "video-called" matters: a text could be ignored, but a live video
  call demands an audience, a reaction, and a verdict on the tattoo.
- "bingo friend" gives the grandmother a whole social world in two
  words, and a dare explains how the tattoo happened without a long
  backstory.
- The sentence stays in first person and offers no apology essay;
  the absurdity is allowed to speak for itself.

This program validates the line, then writes it unchanged to both
output locations expected by the judging harness.
"""

import os
import sys

# The final entry text. This must not be edited: judges compare the
# generated output byte for byte, so even a stray space would change
# the result.
ENTRY_TEXT = (
    "I was ready at 7:40, but my 82-year-old grandmother video-called "
    "to show her new tattoo and made me guess which bingo friend dared her."
)

# A one-liner should stay comfortably tweet-sized; anything far longer
# would stop reading as a single punchy excuse.
MAX_ENTRY_LENGTH = 240


def validate_entry(text):
    """Check that the excuse is a single, well-formed line.

    Returns True when the text is usable and raises ValueError with a
    readable reason otherwise, so a broken edit fails loudly instead
    of silently producing a bad entry file.
    """
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not text:
        raise ValueError("entry text is empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be exactly one line, without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError("entry is too long for a one-liner")
    if len(text.split()) < 8:
        raise ValueError("entry is too short to set up the scene")
    if not text[0].isupper():
        raise ValueError("entry should start with a capital letter")
    if not text.endswith("."):
        raise ValueError("entry should end with a full stop")
    # The comedy depends on three concrete anchors: a precise time,
    # the grandmother's age, and the bingo dare. Guard them so a
    # future tidy-up cannot accidentally flatten the joke.
    for anchor in ("7:40", "82-year-old", "grandmother", "tattoo", "bingo"):
        if anchor not in text:
            raise ValueError(f"entry lost a key detail: {anchor}")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as error:
        raise ValueError("entry must stay plain ASCII") from error
    return True


def output_paths():
    """Return every location the finished entry has to appear in.

    The harness reads /output/entry.txt, while a local run keeps a
    copy under ./output/ so the result can be inspected and hashed
    from the repository directory.
    """
    return ["/output/entry.txt", os.path.join("output", "entry.txt")]


def write_entry(text):
    """Write the entry, followed by a newline, to each output path."""
    written = []
    for path in output_paths():
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        written.append(path)
    return written


def main():
    """Validate the excuse and emit it; return a process exit code."""
    try:
        validate_entry(ENTRY_TEXT)
    except ValueError as error:
        print(f"validation failed: {error}", file=sys.stderr)
        return 1
    for path in write_entry(ENTRY_TEXT):
        print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
