# Architecture

```
MIDI source -> scheduler -> per-key controller -> driver -> actuator -> key
                                   ^                           |
                                   +---- position sensor <-----+
```

| Subsystem | Responsibility | State |
| --- | --- | --- |
| Scheduler | Start each strike early so notes sound on time | Concept |
| Per-key controller | Turn MIDI velocity into a motion or force profile | Concept |
| Driver | Current-controlled switching above 20 kHz | Concept |
| Actuator | Move the key quietly and repeatably | Under selection |
| Sensor | Measure actuator or key position | Under selection |

## Fixed playback delay

Soft notes take longer to sound than loud ones. The sizing model estimates about
140 ms of key travel for a very soft note and 25 ms for a loud one. If every
strike began at its MIDI timestamp, soft notes would lag audibly.

The scheduler will therefore delay all playback by a fixed amount (initially
250 ms) and start each strike early by its own calibrated travel time. Playback
from files is unaffected. Live MIDI input would have this delay.

## Scaling

Electronics should be modular, such as 12-key driver boards on a shared bus, so
that the 88-key version repeats a proven unit. The power supply must be sized for
a stated maximum number of simultaneous strikes; held notes need far less.
