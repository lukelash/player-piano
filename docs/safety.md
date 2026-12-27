# Safety

| Hazard | Control |
| --- | --- |
| Coil overheating or fire if a drive stays on | On-time limit that works without the software, thermal cutoff that latches off, fused supply |
| MOSFET fails shorted | Fuse per driver bank; main supply switch within reach |
| Inductive voltage spikes | Flyback path on every coil |
| Charge stored in the supply capacitor | Stop button placed after the capacitor; drain resistor across it |
| Mains voltage | Enclosed, certified supply; no exposed mains wiring |
| Pinched fingers | Low-force limit during setup; cover over moving parts |
| Piano damage | Felt contact pads, travel stops, force limit |

Rules for bench work:

- Use a current-limited supply when first powering any circuit. A series resistor sized
  to limit a dead short is acceptable for a single-solenoid rig.
- Never leave a powered rig unattended until the cutoffs have been tested.
- Firmware must start with all outputs off, and a watchdog must turn them off.
