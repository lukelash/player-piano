# Single-solenoid demo

**Status:** design for review. Not built, simulated or independently reviewed.

The smallest useful version of [rig 01](README.md): a Raspberry Pi Zero 2 W and one
Adafruit 413 solenoid press one Casio key. No circuit board is soldered.

**Parts:** rows marked `demo` in [bom.csv](../bom.csv), about $156 before shipping,
tax and tools. Most prices are estimates. The Pi is already on hand; it also needs a
microSD card, its own 5 V supply and header pins.

![Demo wiring](demo-wiring.svg)

## What it can and cannot show

| Can show | Needs the full rig |
| --- | --- |
| The solenoid can press the key | Key position measurements |
| Force, on a kitchen scale | Note timing from the Casio's audio |
| Rhythm and repetition, by ear | Coil current over time |
| Mechanism noise, by ear | The Ledex solenoid and 24 V |

The Pi has no analog inputs, so sensors wait for a microcontroller
([decision 0005](../../docs/decisions/0005-pi-and-microcontroller.md)). The
solenoid, driver parts, power parts and frame carry over.

## Assembly

1. Build the [frame](README.md#frame) and fit the solenoid as described for the
   [Adafruit 413](README.md#adafruit-413).
2. Join everything in the red zone with lever connectors and 18 AWG wire, including
   the MOSFET's drain and source and the diode. **Do not run solenoid current through
   the breadboard;** it draws about 1 A.
3. Put the TC4427A, resistors and 1 uF capacitor on the breadboard. Mount it away
   from the solenoid, which shakes.
4. Turn the diode's stripe toward the thermal switch. Reversed, it shorts the supply
   when the MOSFET turns on.
5. Keep the order shown: fuse, capacitor and its 2.2k drain resistor, then the stop
   button. Pressing stop then cuts off the stored charge too. After unplugging, wait
   15 s for the capacitor to drain before touching the wiring.
6. Tape the thermal switch firmly to the solenoid's coil.
7. Join all grounds. Power the Pi only from its own 5 V supply. **Never let 12 V
   touch the Pi.**
8. Tug every wire gently. Check pin layouts against each part's datasheet.

## First power-up

Do these in order, and stop if any check fails. Steps 4 to 7 need the Pi test
program, which is not written yet. Keep the solenoid away from the keyboard until
step 7, and never leave it powered unattended.

1. With power off, check with a multimeter that 12 V and ground are not shorted.
2. Connect 12 V only. The solenoid must stay off. Press the stop button; voltage
   after it must fall to zero.
3. Release the stop button and start the Pi. The solenoid must stay off throughout,
   and again through a restart.
4. Pulse the solenoid at low power for 50 ms.
5. Hold it on at increasing power, and confirm that the thermal switch opens.
6. Press on a kitchen scale raised on blocks. Look for 600 g or more at the start of
   the stroke.
7. Place the rig over the Casio with the lower stop set. Start at low power.
