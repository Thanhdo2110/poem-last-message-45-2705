"""Entry for make.fun's "A Poem for the Last Message You Never Sent".

Writes one poem to /output/entry.txt. Deterministic: no network, no
randomness, no files besides the entry itself.
"""

import os

# The unsent message, kept where drafts keep things: unfinished,
# unposted, reopened nightly. Plain words; the turn is the
# version of the writer that never gets to exist.
DRAFTS = [
    "In my drafts we still talk.",
    "A sorry from March. A joke from August",
    "that only worked if you laughed.",
    "Tonight: are you awake. The cursor",
    "breathing after it, something I could still kill.",
    "I keep the words, the hour.",
    "What I don't keep is the version of me",
    "that presses send. Every night I close",
    "the app the way you turn off a light",
    "in a room where someone used to wait up.",
]

POEM = "\n".join(DRAFTS) + "\n"

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()