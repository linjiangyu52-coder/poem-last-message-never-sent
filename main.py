"""Write one original poem about the last message never sent.

Entry for make.fun: "A Poem for the Last Message You Never Sent".
The program writes a single English poem to /output/entry.txt:
plain text, UTF-8, no network, deterministic, standard library only.

The poem is built from a list of stanzas so the shape of the piece
is visible in the code, and it is validated against the competition
gate before it is written: 1 to 1000 characters, plain text, exactly
one trailing newline.
"""

import os

TITLE = "One More Stop"

STANZAS = [
    [
        "I wrote it on the 11:40 train,",
        "thumb-typing sorry in the dark \u2014",
        "I'm sorry. I was wrong. Forgive me.",
        "The carriage swayed. The words stayed put.",
    ],
    [
        "Outside, the fields went past like years,",
        "each fence post something I should have said.",
        "Your name sat in the To: line, lit,",
        "a small lamp nobody would light.",
    ],
    [
        "I read it back. It sounded small,",
        "too late, too neat, too much like pride",
        "dressed up as sorry. So I held it \u2014",
        "one more stop, I told myself. One more.",
    ],
    [
        "The train pulled in. The doors sighed open.",
        "I pressed delete and watched it go:",
        "not sent, not saved, just gone \u2014 except",
        "it lives here now, in every train.",
    ],
]

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def build_poem():
    """Assemble the poem: title, a blank line, then blank-line stanzas."""
    body = "\n\n".join("\n".join(stanza) for stanza in STANZAS)
    return TITLE + "\n\n" + body + "\n"


def check_poem(poem):
    """Enforce the competition gate: plain text, 1-1000 chars."""
    if not isinstance(poem, str):
        raise ValueError("poem must be text")
    if not (MIN_CHARS <= len(poem) <= MAX_CHARS):
        raise ValueError(
            "poem is {} characters, outside {}-{}".format(
                len(poem), MIN_CHARS, MAX_CHARS
            )
        )
    if not poem.strip():
        raise ValueError("poem must not be only whitespace")
    if poem != poem.rstrip("\n") + "\n":
        raise ValueError("poem must end with exactly one newline")
    if any(ord(ch) < 9 or (13 < ord(ch) < 32) for ch in poem):
        raise ValueError("poem must be plain text")
    return True


def main():
    poem = build_poem()
    check_poem(poem)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(poem)
    print("wrote {} ({} characters, {} stanzas)".format(
        OUTPUT_PATH, len(poem), len(STANZAS)))


if __name__ == "__main__":
    main()
