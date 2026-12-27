# Rig 01: single-key test rig

**Status:** design for review. Not built. Parts: [bom.csv](../bom.csv), about $355
including the demo parts.

**Start with the [single-solenoid demo](demo.md),** which costs about $225 and needs
no Teensy. This page covers the full measuring rig that it grows into.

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

## Solenoids

The rig compares two solenoids, one fitted at a time. The reasons are in
[actuator selection](../../docs/analysis/actuator-selection.md).

| | Adafruit 413 | Ledex 195207-228 |
| --- | --- | --- |
| Supply | **12 V only** | 24 V to strike, 12 V equivalent or less to hold |
| Coil current | about 1 A | 1.25 A at 24 V, 0.63 A at 12 V |
| On-time limit | 50% duty | 25% duty and 32 s at 24 V; unlimited at 12 V |
| Force near the start | 6 N | 7.4 N at 9.5 mm, 24 V |
| Return spring | Fitted | None; must be added |

Label each adapter, and each solenoid's leads, with its voltage. Both adapters fit
the same jack, so check the label and measure the voltage at every change.

### Adafruit 413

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

### Ledex 195207-228

From its [datasheet](https://assets.rs-online.com/v1698862038/Datasheets/03e21462ff9ae95b3410a27c0fc7c6db.pdf):
26 mm diameter, 52 mm long, 3/4-16 threaded nose, 3.2 mm (1/8 in) push rod, 34 g
plunger. The rod extends 28.6 mm from the body's shoulder when fully powered.

1. Bolt it, rod down, through a 3/4 in hole in an angle bracket on the carrier,
   using its hex nut.
2. **Add a return spring.** Without one, the plunger's weight rests on the key. Fit
   a shaft collar to the rod and run a light spring or rubber band from it up to
   the carrier. It must lift the plunger, collar and tip, about 0.5 N or a little
   more (estimate). Every extra newton is lost from the strike.
3. Add a soft upper stop, so the spring cannot pull the plunger out of the back or
   allow more than 10 mm of travel.
4. Extend the rod with a drilled dowel and felt tip, and add a lower stop, as above.

![Wiring](wiring.svg)

## Wiring notes

**Do not build this circuit yet.** It predates the review of the demo and lacks its
heartbeat timer, latching relay and gate resistor at the MOSFET. The parts list has
changed to match the demo. Carry those changes over, with a 24 V relay for the Ledex,
and review the result first.

- **The Teensy's pins accept at most 3.3 V.** Never connect 5 V, 12 V or 24 V to them.
- Power the Teensy from USB. Do not connect the coil supply to it.
- **Never use the 24 V supply with the Adafruit 413.** It would push about 2 A
  through its 12 V coil.
- The same circuit serves both solenoids. The 1.5 A fuse does not protect the Ledex
  from staying on at 24 V; the time limit and thermal switch do.
- The diode's stripe goes to node A. Reversed, it shorts the supply when the
  MOSFET turns on.
- Both 10k resistors to ground keep the solenoid off while the Teensy starts.
- Tape the thermal switch firmly to the coil. It cuts coil power if the software
  fails with the output on.
- The current sensor sits inside the diode loop so it reads true coil current.
- The stop button comes after the 1000 uF capacitor, so pressing it cuts the coil off
  from the stored charge as well as the supply. The 2.2k, 1/2 W resistor drains the
  capacitor after unplugging: to about 1 V in 6 s from 12 V, or 7 s from 24 V
  (calculated). Wait 15 s before touching the wiring.
- Mount the optical sensor about 4 mm above the key at rest, 3/4 in behind the
  front edge, over a matte white label. Shade it from room light. Adjust the 2.2k
  resistor if the reading saturates or is too small.
- Keep the Casio's volume low while its headphone output is connected.
- Check pin layouts against each part's datasheet before soldering.

## First power-up

Do these in order for each solenoid, and stop if any check fails. Start with the
Adafruit 413 on 12 V.

1. With power off, use the multimeter to check that coil power and ground are not shorted.
2. Connect the matching coil supply only and measure its voltage. The solenoid must stay off.
3. Press the stop button. Voltage after the button must fall to zero.
4. Connect USB. The solenoid must still stay off through a Teensy restart.
5. **Away from the keyboard,** pulse the coil at low power for 50 ms.
6. Hold the coil on at increasing power and record current and temperature. Confirm
   that the thermal switch opens. Never leave it unattended. Keep the Ledex at 50%
   PWM or less here: its 24 V limit is 32 s, which may be too quick for the switch.
7. Press on a kitchen scale raised on blocks. Record force every 1 mm of stroke.
   Look for 600 g or more at the start.
8. Only then place the rig over the Casio, starting at low power.

Then run stage 1 of [TP-001](../../docs/test-plans/TP-001-single-key-actuator.md).
Test firmware is the next work item; steps 5 to 8 need it.
