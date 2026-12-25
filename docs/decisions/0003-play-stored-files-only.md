# 0003: Play stored files only

**Status:** accepted

## Context

The apparatus could respond to live MIDI input, or perform songs that are stored
in advance. Soft notes take longer to sound than loud ones, so live response
would limit timing accuracy.

## Decision

Play stored MIDI files only. Live MIDI input is out of scope. Sheet music is
converted to MIDI beforehand by a separate offline job.

## Consequences

- The scheduler knows every note in advance and can compensate for travel time.
- Songs can be checked before playing for impossible repetitions or excess power.
- Adding live input later would need a different low-delay strike strategy.
