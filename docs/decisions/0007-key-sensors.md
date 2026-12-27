# 0007: One key sensor on the rig, none yet on the 12-key Casio version

**Status:** accepted

## Context

Key sensors help control loudness, correct for coil heating and friction, soften
landings and detect stuck keys. They add about $25 to $50 for 12 keys. The Casio
has no loudness to control.

## Decision

Fit a sensor to the single-key rig as a measuring instrument. Compare strikes with
and without feedback. Leave sensors off the 12-key Casio version unless that
comparison shows a clear benefit. Decide again for weighted keys.

## Consequences

Drivers must support variable power from the start, so that feedback can be added
later without replacing them.
