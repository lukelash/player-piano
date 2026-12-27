# player-piano

An apparatus that plays stored MIDI files on a physical acoustic piano. The
priorities are quiet mechanics, consistent strikes and efficient use of power. A
separate offline job will convert sheet music to MIDI.

**Status:** hardware selection. Nothing has been built yet. The next step is the
single-key test rig in [TP-001](docs/test-plans/TP-001-single-key-actuator.md).

## Documentation

| Document | Purpose |
| --- | --- |
| [Requirements](docs/requirements.md) | What the system must do, and how each item is verified |
| [Architecture](docs/architecture.md) | Subsystems and the signal path |
| [Actuator selection](docs/analysis/actuator-selection.md) | Force sizing and comparison of candidates |
| [Prior art](docs/analysis/prior-art.md) | Lessons from hobbyist and commercial systems |
| [Score import](docs/analysis/score-import.md) | Converting sheet music to MIDI |
| [Decisions](docs/decisions/) | Design decisions and their reasons |
| [Sub-projects](docs/sub-projects.md) | Major parts of the work and their technologies |
| [Rig 01](hardware/rig-01/README.md) | Single-key rig design |
| [Single-solenoid demo](hardware/rig-01/demo.md) | First build: Raspberry Pi and one solenoid |
| [Test instrument](docs/analysis/test-instrument.md) | Casio measurements and press point |
| [Cost](docs/analysis/cost.md) | 12-key estimate |
| [Test plans](docs/test-plans/) | Repeatable procedures and pass criteria |
| [Hardware workflow](docs/workflow.md) | Steps, owners and gates from idea to tested build |
| [Electrical checklist](docs/electrical-checklist.md) | For designing and reviewing circuits |
| [Reviews](docs/reviews/) | Electrical review results and open findings |
| [Safety](docs/safety.md) | Electrical, thermal and mechanical hazards |
| [Roadmap](docs/roadmap.md) | Milestones and their exit criteria |

## Layout

```
docs/       requirements, analysis, decisions, test plans
hardware/   mechanical CAD, electronics, bill of materials
firmware/   embedded code (starts after TP-001)
tools/      Python engineering tools and their tests
```

## Quick start

The tools need Python 3.9 or later and no other packages.

```
cd tools
python -m unittest
python actuator_sizing.py
python press_point.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before making a change.
