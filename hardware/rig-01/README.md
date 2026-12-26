# Rig 01: single-key test rig

**Status:** design for review. Not built. Parts: [bom.csv](../bom.csv), about $215.

Presses one white key on the Casio CTK-2500 to measure force, noise, timing and
repeatability. Design basis: [test instrument](../../docs/analysis/test-instrument.md).

| Target | Value |
| --- | --- |
| Force at the start of the stroke | 6 N (about 600 g on a scale) |
| Travel at the press point | about 9 mm |
| Press point | 1 3/4 in behind the key's front edge |

![Frame](frame.svg)

## Frame

Cut from one 8 ft 2x4 (actual size 1 1/2 x 3 1/2 in), 87 1/4 in used:

| Part | Quantity | Length |
| --- | --- | --- |
| Beam | 1 | 43 1/4 in |
| Upright | 2 | 8 in |
| Foot | 2 | 14 in |

Carrier: 3/4 in plywood, 4 x 8 in.

1. Measure the keyboard's width and height first. The beam length assumes 37 1/4 in
   wide, and the beam clears anything lower than 6 in.
2. Lay the feet flat. Screw an upright, 1 1/2 in face forward, to the middle of
   each foot from below.
3. Screw the beam, on edge, across the front of both uprights, flush at the top.
   Pre-drill every hole.
4. Put foam or rubber under the feet, for stability and less noise.
5. Clamp the carrier to the front of the beam with two C-clamps.

**Check the solenoid against its drawing before drilling the carrier.**

## Solenoid

[Adafruit 413](https://www.adafruit.com/product/413), 12 V version. From its
[drawing](https://media.digikey.com/pdf/Data%20Sheets/Adafruit%20PDFs/413_Web.pdf):

| Property | Value |
| --- | --- |
| Stroke | 10 mm |
| Starting force | 6 N at 12 V, 50% duty |
| Coil | about 12 ohms, so about 1 A and 12 W |
| Body | 39.5 long x 29 x 25 mm |
| Mounting | four M3 threaded holes, 19.5 mm across x 18 mm along; the lower pair is 11 mm above the rod end |
| Push rod | 8 mm head, extends when powered; return spring fitted |

1. Measure its body, mounting holes, rod and real stroke.
2. Mount it with the 8 mm rod head pointing down. Put thin rubber between the body
   and the carrier.
3. Extend the head by about 15 mm with a short dowel, then add the felt tip.
   Without it, the body may hit the neighboring black keys. Add a rubber washer
   where the plunger meets the body.
4. Check that its return spring lifts the plunger's weight. If not, support it with
   a small rubber band so it does not rest its weight on the key.
5. Limit downward travel with a stop, so that it cannot push the key past its
   natural bottom.

![Wiring](wiring.svg)

## Wiring notes

- **The Teensy's pins accept at most 3.3 V.** Never connect 5 V or 12 V to them.
- Power the Teensy from USB. Do not connect the 12 V supply to it.
- **Do not use a 24 V supply.** It would push about 2 A through this 12 V coil.
- The diode's stripe goes to node A. Reversed, it shorts the supply when the
  MOSFET turns on.
- Both 10k resistors to ground keep the solenoid off while the Teensy starts.
- Tape the thermal switch firmly to the coil. It cuts coil power if the software
  fails with the output on.
- The current sensor sits inside the diode loop so it reads true coil current.
- Mount the optical sensor about 4 mm above the key at rest, 3/4 in behind the
  front edge, over a matte white label. Shade it from room light. Adjust the 2.2k
  resistor if the reading saturates or is too small.
- Keep the Casio's volume low while its headphone output is connected.
- Check pin layouts against each part's datasheet before soldering.

## First power-up

Do these in order, and stop if any check fails.

1. With power off, use the multimeter to check that 12 V and ground are not shorted.
2. Connect 12 V only. The solenoid must stay off.
3. Press the stop button. Voltage after the button must fall to zero.
4. Connect USB. The solenoid must still stay off through a Teensy restart.
5. **Away from the keyboard,** pulse the coil at low power for 50 ms.
6. Hold the coil on at increasing power and record current and temperature. Confirm
   that the thermal switch opens. Never leave it unattended.
7. Press on a kitchen scale raised on blocks. Record force every 1 mm of stroke.
   Look for 600 g or more at the start.
8. Only then place the rig over the Casio, starting at low power.

Then run stage 1 of [TP-001](../../docs/test-plans/TP-001-single-key-actuator.md).
Test firmware is the next work item; steps 5 to 8 need it.
