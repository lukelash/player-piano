# 0001: Play through the piano action

**Status:** accepted

## Context

The apparatus could press the keys, push the action internally, or strike the
strings with its own hammers.

## Decision

Drive the piano's own keys or action. Do not strike the strings directly.

## Reasons

- The existing hammers are shaped and voiced to produce the piano's tone.
- The action already releases the hammer before impact, catches it, and controls
  the dampers. A direct striker would have to reproduce all of that per note.
- The same actuator can press a key from above or push it from inside, so the
  mounting choice can wait.

## Consequences

The actuator must accelerate the whole key and action, so it needs more force
than a direct striker. The action's own mechanical noise remains.
