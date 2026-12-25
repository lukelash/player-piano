# player-piano

An apparatus that plays a physical acoustic piano from MIDI. The priorities are
quiet mechanics, consistent strikes and efficient use of power.

**Status:** hardware selection. Nothing has been built yet. The next step is the
single-key test rig in [TP-001](docs/test-plans/TP-001-single-key-actuator.md).

## Documentation

| Document | Purpose |
| --- | --- |
| [Requirements](docs/requirements.md) | What the system must do, and how each item is verified |
| [Architecture](docs/architecture.md) | Subsystems and the signal path |
| [Actuator selection](docs/analysis/actuator-selection.md) | Force sizing and comparison of candidates |
| [Decisions](docs/decisions/) | Design decisions and their reasons |
| [Test plans](docs/test-plans/) | Repeatable procedures and pass criteria |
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
```

See [CONTRIBUTING.md](CONTRIBUTING.md) before making a change.
