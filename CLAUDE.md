# Instructions for Claude

An apparatus that plays stored MIDI files on a physical piano. Priorities, in
order: quiet, consistent, efficient. Status and next steps: [roadmap](docs/roadmap.md).

## Read first

- [Requirements](docs/requirements.md), [architecture](docs/architecture.md) and
  [decisions](docs/decisions/)
- [Safety](docs/safety.md), before any change to circuits, firmware or power-up steps
- [Rig 01](hardware/rig-01/README.md) and [TP-001](docs/test-plans/TP-001-single-key-actuator.md),
  for current hardware work
- [Actuator selection](docs/analysis/actuator-selection.md) and
  [prior art](docs/analysis/prior-art.md), before researching parts again

## Working rules

- Follow [CONTRIBUTING.md](CONTRIBUTING.md): branches, pull requests, commit style.
- The owner decides when to merge. Ask first.
- Run `python -m unittest` in `tools/` before pushing.
- Follow the [hardware workflow](docs/workflow.md). Use `/design-circuit` for any change
  to a circuit, its parts or power-up steps, then `/design-review`.
- Use `/simulate-circuit` after changing a simulated circuit. A pass is not proof of safety.
- Label every number as measured, sourced (with a link) or estimated. Never present
  a seller's headline force as the starting force.
- Record findings and decisions in the repo as they are made, not only in chat.
  Research goes in `docs/analysis/`, choices in `docs/decisions/`, parts in
  `hardware/bom.csv`, and notable changes in `CHANGELOG.md`.
- Link to an existing document instead of repeating it.
- Explain things to the owner in plain language, defining electronics terms.

## Fixed facts

- Test order: Casio CTK-2500, then a weighted digital piano, then an acoustic.
- The Casio plays **one volume however a key is pressed**, and has no MIDI. This is
  confirmed; do not plan loudness tests on it.
  [Measurements](docs/analysis/test-instrument.md)
- Playback is from stored files only. Live MIDI input is out of scope.
- The owner already has a Raspberry Pi Zero 2 and basic workshop tools. Do not
  assume a 3D printer.
- The first build is the [single-solenoid demo](hardware/rig-01/demo.md): Raspberry Pi
  only, no soldered board. The Teensy and Ledex are later upgrades.
- Coil power must be cut by hardware that works without the software.
