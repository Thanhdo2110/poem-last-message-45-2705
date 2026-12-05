# Strategy

## The read on the judge

The judge is a poetry reader comparing two poems about the last message
the writer never sent, weighing feeling first, then imagery, then rhythm,
then originality, then fit. It is told to pick, never to tie. So the entry
must be unmistakably *about* an unsent message, and it must make the reader
feel the not-sending rather than explain it.

## What the entry does

`main.py` writes one fixed, deterministic poem to `/output/entry.txt`
(no network, no randomness, nothing but the poem itself, 369 characters —
comfortably inside the 1–1000 gate).

The poem works on three decisions:

1. **Concrete inventory over abstraction.** No hearts, tears, or goodbyes.
   The unsent message lives in objects a reader can see: a drafts folder,
   "A sorry from March. A joke from August", the phrase "are you awake",
   a cursor. Specific dates make the holding-on measurable.
2. **One sharp turn.** The middle pivots from keeping ("I keep the words,
   the hour") to refusing ("What I don't keep is the version of me / that
   presses send") — the message is unsent because sending would resurrect
   something the writer has deliberately stopped being.
3. **A closing image that lands late.** The last two lines turn an
   ordinary action (closing an app) into the poem's central gesture:
   turning off a light in a room where someone used to wait up. The reader
   arrives at the loss a half-second after the sentence ends.

## What was avoided

Forced rhyme, address-to-the-judge text, over-explaining the emotion,
and any statement of the theme ("I never sent it") — the situation is
shown through the drafts folder, never named as a thesis. Length for its
own sake is pointless under pair judging, so the poem stays at ten lines.

## Determinism

The output is byte-identical on every run: the poem is a literal in the
source, written with `newline="\n"`, so the two graded runs match and the
run_deterministic check passes.
