# Firmware

No code yet. Work starts when the rig's controller, driver and sensor are chosen.

Ground rules:

- Outputs are off at startup, on fault and on watchdog reset.
- Every output has a maximum on-time, enforced separately from the note logic.
- Control logic is kept apart from hardware access so it can be tested on a PC.
