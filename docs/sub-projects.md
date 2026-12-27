# Sub-projects

| # | Sub-project | Technology | Depends on |
| --- | --- | --- | --- |
| 1 | Striking mechanism | Adafruit 413 (12 V) and Ledex 195207-228 (24 V) test solenoids, felt tip, rubber stop | None |
| 2 | Test rig and measurement | Lumber frame, optical sensor, Python analysis | Built with 1 |
| 3 | Electronics | 12 V or 24 V supply to suit the solenoid, one MOSFET, diode and current sensor per key; KiCad later | Measured current from 1 |
| 4 | Control firmware | C++ on Teensy 4.1, built with PlatformIO | 2 and 3 |
| 5 | Playback software | Python with `mido`, web page on the Raspberry Pi | 4 to play notes |
| 6 | Sheet music to MIDI | Audiveris, MuseScore, `music21`, on a PC | None |
| 7 | Instrument integration | 12 keys, then 88; mounting, pedal, enclosure | 1 to 5 |

Sub-projects 1 and 2 come first because quiet, consistent striking is the largest
risk. Sub-project 6 and much of 5 need only a PC and can proceed at any time.

**Fairly settled:** Python on the Pi and PC, C++ on the controller.
**Decided by testing:** solenoid and supply voltage, cushioning, recognition software.
**Too early to choose:** 88-key electronics. Repeated 12-key driver boards on a
shared CAN or RS-485 bus are the likely direction.
