# 0004: Test on the Casio, then a digital piano, then an acoustic

**Status:** accepted

## Context

An acoustic piano is the target, but the instrument on hand is a Casio CTK-2500.
Its keys are light and play at one volume however they are pressed.

## Decision

| Stage | Instrument | What it proves |
| --- | --- | --- |
| 1 | Casio CTK-2500 | Timing, repetition, reliability, quiet operation, complete songs |
| 2 | Digital piano with weighted, touch-sensitive keys and MIDI output | Force on weighted keys, loudness control |
| 3 | Acoustic piano | Final loudness, noise and force |

Move on only when a stage succeeds. The digital piano will be bought or borrowed
at stage 2, not before. Its MIDI output reports how hard each note was struck.

## Consequences

- Loudness requirements do not apply at stage 1, so presses can be as gentle as
  the music's timing allows.
- Success on the Casio does not show that the solenoid can play weighted keys.
  Check that on the weighted lever before buying 12 for a weighted instrument.
