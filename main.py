#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Entry for make.fun: "A Poem for the Last Message You Never Sent"
(slug: u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0).

Standard library only, no network, deterministic: it writes exactly
one poem, in plain text, to /output/entry.txt. The poem is stored as
a list of stanzas so the shape of the piece stays visible in the code.
"""

import os

TITLE = "The Cursor Still Blinks"

STANZAS = [
    """At 2 a.m. I typed it all, each word
a small lit window in the dark —
I miss you. I'm sorry. Please come back.
Then watched the sentence lose its nerve.""",
    """My thumb hovered over Send, a bird
afraid of what the leaving does.
The screen went dim. The room went dark.
The unsaid stayed, and stayed, and stayed.""",
    """Somewhere your phone sleeps, unaware
that all night long I talked to it,
that drafts are where brave words go
to learn, too late, how not to live.""",
    """If ever you wonder why I went quiet,
know the truest thing I wrote
is still here, blinking in the dark,
waiting for a courage I never sent.""",
    """Morning came. I deleted every line
except the one I couldn't kill:
the cursor, blinking, patient, small —
a heartbeat I never sent.""",
]

MAX_CHARS = 2000
OUTPUT_PATH = "/output/entry.txt"


def build_poem() -> str:
    """Join the title and stanzas into the single finished poem."""
    body = "\n\n".join(stanza.strip() for stanza in STANZAS)
    return TITLE + "\n\n" + body + "\n"


def check_poem(text: str) -> None:
    """Guard the competition rules: one plain-text poem, at most 2000 chars."""
    assert text == text.strip() + "\n", "poem must end with a single newline"
    assert len(text) <= MAX_CHARS, f"poem is {len(text)} chars, over the limit"
    assert "\t" not in text, "poem must be plain text, no tabs"
    assert all(ord(ch) >= 32 or ch == "\n" for ch in text), "no control characters"
    assert text.count(TITLE) == 1, "the title must appear exactly once"


def main() -> None:
    text = build_poem()
    check_poem(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters, "
          f"{len(STANZAS)} stanzas)")


if __name__ == "__main__":
    main()
