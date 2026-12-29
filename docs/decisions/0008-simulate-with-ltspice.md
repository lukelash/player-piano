# 0008: Simulate circuits with LTspice

**Status:** proposed; accepted when the owner merges it

## Context

Simulation can find design mistakes before parts are bought. LTspice is free, widely
used for switching circuits, and has been
[used for a solenoid driver](https://www.mdpi.com/2079-9292/13/9/1733/html).
ngspice is open source, built into [KiCad](https://kicad.org/discover/spice/) and
easier to run in CI. The comparison came from search summaries, not our own tests.

## Decision

Use LTspice, run from the command line, for the demo. Keep circuits as text files in
the repo, with a script that checks limits. The `/simulate-circuit` skill has the method.

## Consequences

- Simulations run on the owner's Windows computer, not in CI.
- Parts without a manufacturer's model need hand-fitted ones, which must be reviewed.
- Reconsider KiCad with ngspice when the 12-key circuit board is designed.
