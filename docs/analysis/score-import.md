# Sheet music to MIDI

**Status:** proposed design. No tools have been tested.

## Approach

Run score import as an offline job on a PC, separate from playback:

```
PDF or image -> recognition -> MusicXML -> review and correct -> MIDI
```

- **Keep MusicXML as the master.** It stores notation that MIDI loses, so
  corrections are made there and the MIDI file can be regenerated.
- **A person reviews every import.** Recognition makes mistakes. The job should
  flag likely ones, such as measures whose note lengths do not add up.
- **Playback accepts only MIDI.** It does not depend on how a file was made.

## Candidate recognition tools

| Tool | Notes |
| --- | --- |
| [Audiveris](https://github.com/Audiveris/audiveris) | Open source, page-level, outputs MusicXML; runs on Windows |
| [homr](https://github.com/liebharc/homr) | Designed for photos, outputs MusicXML; does not read dynamics or articulation |

Start with Audiveris for clean PDFs. An
[older study](https://www.ismir2015.uma.es/articles/187_Paper.pdf) found no
program consistently best, and accuracy varied widely between pieces, so compare
both on our own scores. Check each license before distributing anything.

## Working toolchain

These run on a PC, because recognition is probably too demanding for the Pi Zero 2:

1. Audiveris reads the PDF and saves MusicXML.
2. MuseScore opens it for listening and correction, and exports MIDI.
3. A later script using `music21` flags suspect measures and sends songs to the Pi.

Paid apps such as PlayScore 2 and Soundslice are fallbacks and have not been
researched. Many well-known pieces already exist as MIDI files. Check copyright
before performing newer music in public.

## Expression

A literal conversion sounds mechanical: printed scores give only approximate
loudness and timing, and a tool may miss the markings. The converter should apply
the dynamics it finds, use a sensible default velocity elsewhere, and let the user
adjust the result.

## First evaluation

Import five public-domain piano scores of varying difficulty. Compare each with a
trusted MIDI or MusicXML version, and record note accuracy and correction time.
