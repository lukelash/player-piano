# 0006: Store songs on the Pi, load one at a time

**Status:** accepted

## Decision

- The Pi's memory card holds the only library. Songs survive power-off.
- To play, the Pi sends the whole song to the Teensy's memory, which confirms it
  arrived intact. A Wi-Fi or Pi failure then cannot interrupt the notes.
- Each key's calibration is stored on the Teensy, because it belongs to the
  hardware and not to a song.
- Songs are chosen on a web page on the home network. A screen and knob on the
  device come later, for use without Wi-Fi.

MIDI files are small, typically 10 to 100 KB, so space is not a constraint.

## Behavior

- One song plays at a time. Choosing another adds it to the queue.
- Stop is available on the page, on the device and as a physical power cutoff.
- Nothing plays at power-up until someone presses Play.
- Songs with unplayable notes are flagged in the list.

## Security

The network only delivers files and commands such as Play. It never drives a
solenoid directly, and the Teensy enforces its limits whatever a file contains.
The device is not exposed to the public internet. Fetching songs from a private
online folder can be added later without changing the hardware.
