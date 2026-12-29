# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Project structure, requirements, architecture, safety notes and roadmap.
- Initial actuator analysis and the TP-001 single-key test plan.
- Actuator sizing tool with unit tests and CI.
- Score import requirements and proposed design.
- Rig 01 design: frame, wiring, parts list and first power-up procedure.
- Casio measurements and press-point sizing tool.
- LTspice simulation of the demo's solenoid, MOSFET and Diode 1, with automatic checks.
- `/simulate-circuit` skill, decision 0008 and a review of the first simulation.
- Decisions 0004 to 0007, sub-projects, cost estimate and standalone playback
  requirements.
- `CLAUDE.md`, with working instructions for Claude sessions.
- Ledex 195207-228 as a second test solenoid for rig 01, with search findings.
- Solder-free, Pi-only demo: wiring diagram, parts and build steps.
- Hardware workflow, with `/design-circuit` and `/design-review` skills.
- Electrical reviewer agent, design checklist and first review of the demo.
- Cutaway drawing of a push solenoid and an animated schematic in the demo guide.
- Public project site showing the animated schematic, published by GitHub Actions.
- Prior-art review, with a release-noise requirement and test.

### Changed

- Demo: exact parts for the relay, buttons, fuse and adapter, with an industrial relay
  instead of a car relay.
- Demo circuit: hardware heartbeat timer, latching thermal cutoff, gate resistor at the
  MOSFET, and power-up steps with limits, following its first electrical review.
- Rig 01 and demo: the stop button now also isolates the supply capacitor, which has a
  drain resistor.
- Playback is limited to stored files (decision 0003).
- TP-001 is split into bench and acoustic stages.
