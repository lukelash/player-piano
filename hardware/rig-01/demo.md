# Single-solenoid demo

**Status:** design for review. Reviewed three times by an AI reviewer, but the last
fixes have not been re-reviewed. Not built, simulated or checked by a person.

The smallest useful version of [rig 01](README.md): a Raspberry Pi Zero 2 W and one
Adafruit 413 solenoid press one Casio key. No circuit board is soldered.

**Parts:** rows marked `demo` in [bom.csv](../bom.csv), about $175 before shipping,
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

## How the protection works

| If this happens | This turns the solenoid off |
| --- | --- |
| The Pi crashes, even with its outputs on | Timer chip: no heartbeat for about 0.15 s |
| The solenoid overheats, or the MOSFET fails on | Thermal switch opens, the relay drops out and **stays off** until Start is pressed |
| You press Stop | Direct break in the coil's supply; it stays off after Stop is released |
| Power is lost and returns | Relay stays off until Start is pressed |
| The gate wire comes loose | 1k resistor at the MOSFET |
| A wire is shorted | The fuse and adapter limit the damage, but may be slow. Unplug at once |

**Never hold Start after the relay clicks, or if it will not stay on.** Holding it
bypasses the thermal cutoff.

Not covered: software that keeps sending heartbeats while holding the coil on. Then
only the thermal switch and Stop remain, so the program needs its own time limit. Its main
control loop must send each heartbeat itself. Hardware PWM or a background service
must not, because either could carry on after a crash.
**This is an attended demo. Stay within reach of Stop.**
A stuck relay or Start button would also defeat the cutoff, so repeat step 7 now and
then.

## Ratings

| Part | Used at | Rating | Source |
| --- | --- | --- | --- |
| Solenoid | 1.0 A, 12 W (12 V / 12 ohm) | 12 V; force quoted at 50% duty | [Adafruit](https://www.adafruit.com/product/413) |
| MOSFET, IRLZ44N or IRLZ44 | 1.2 A, about 0.04 W | 55 or 60 V; 0.028 ohm at 5 V gate (IRLZ44) | [Vishay](https://www.vishay.com/docs/91328/irlz44.pdf) |
| TC4468 driver | 5 V supply, 3.3 V inputs | 4.5 to 18 V; input on at 2.4 V | [Microchip](https://ww1.microchip.com/downloads/en/DeviceDoc/21425C.pdf) |
| CD74HC4538 timer | 3.3 V; 0.7 x 1M x 0.22 uF = 0.15 s | 2 to 6 V; resistor 5k or more | [TI](https://www.ti.com/lit/ds/symlink/cd74hc4538.pdf) |
| Thermal switch 67L060 | relay coil only, about 0.15 A | 0.5 A at 48 V DC; opens at 60 C, resets at 40 C | [Newark](https://www.newark.com/sensata-airpax/67l060/thermostat-bimetal-60-deg-to-220/dp/87W8359), read as a search summary |
| Fuse | 1.3 A total | 2 A slow-blow | Calculated load |
| Diodes, SB560 | 12 V, about 1 A peak | 60 V, 5 A | [Vishay](https://www.vishay.com/docs/88721/sb520.pdf) |

The timer's real delay may be about 25% either way, from part tolerances (estimate).
Choose a relay whose coil draws 0.2 A or less, with **no internal diode**. If its socket
has an 87a wire, insulate the end: it is live at 12 V whenever the relay is off.

## Assembly

1. Build the [frame](README.md#frame) and fit the solenoid as described for the
   [Adafruit 413](README.md#adafruit-413).
2. Join everything in the red zone with lever connectors and 18 AWG wire, including
   the MOSFET. **Do not run solenoid current through the breadboard.** The MOSFET's
   ground wire goes straight to the common ground junction.
3. Connect the 1k resistor directly between the MOSFET's gate and source legs, not on
   the breadboard. Keep the MOSFET's metal tab away from other wiring; it is live.
4. Check both diodes. Diode 1's stripe faces point A. Diode 2's stripe faces the
   thermal switch. A reversed diode shorts the supply. Before fitting each one, use the
   meter's diode mode with black on the striped end: expect about 0.1 to 0.4 V.
5. Put the TC4468, CD74HC4538 and their small parts on the breadboard. Mount it away
   from the solenoid, which shakes. Run **two** ground wires from the TC4468 to the
   common ground junction: if its only ground came loose, its output could drift up.
6. Keep the order shown: fuse, capacitor and its 2.2k drain, then Stop. After
   unplugging, wait 15 s for the capacitor to drain before touching the wiring.
7. Measure from the thermal switch's metal tab to each of its leads: expect "OL". If
   not, put a thin insulating pad under it. Then clamp or tape it flat against the
   solenoid's metal frame.
8. Join all grounds. Power the Pi only from its own 5 V supply. **Never let 12 V
   touch the Pi.**
9. Tug every wire gently. Check pin layouts against each part's datasheet.

## First power-up

Do these in order, and stop if any check fails. Keep the solenoid away from the
keyboard until step 11, and never leave it powered unattended. Steps 8 to 11 need the
Pi test program, which is not written yet.

**Unplugged.** Leave the 1000 uF capacitor's + lead and one solenoid lead disconnected
and insulated.

1. **Diodes.** In the meter's diode mode, put red on the MOSFET's D and black on A:
   expect about 0.1 to 0.4 V. "OL" means Diode 1 is reversed or loose.
2. **Solenoid.** Measure its coil, cool: expect about 12 ohms. Write it down for step
   10. Then connect it.
3. **Shorts.** Measure from the fuse's output to ground: expect a steady 2.2k.

**With a safety resistor.** Put the 100 ohm, 5 W resistor between the adapter and the
fuse, in place of a current-limited bench supply. It limits a fault to 0.12 A. **This
only works while the 1000 uF capacitor is disconnected.**

4. Plug in 12 V, with the Pi off. Expect about 11.5 V after the fuse and 0 V at A.
5. Hold Start for a moment. Expect roughly 4 to 7 V at A, depending on the relay. If
   it stays on, press Stop. Below 2 V means a short or a MOSFET that is on: unplug.
6. Start the Pi, then repeat step 5. The reading must be the same.

**Without the resistor.** Unplug and remove it. Connect the capacitor, + side to the
fuse, and check that polarity twice. Repeat step 3: the reading now starts low and
climbs toward 2.2k. From here on, wait 15 s after unplugging before touching wires.

7. **Relay.** Plug in and press Start. The relay clicks and A stays at 12 V. The
   solenoid must not move. Press Stop: A falls to zero and stays there after releasing
   Stop. Then unplug, unclamp the thermal switch and keep its leads insulated.
   Plug in, press Start and warm **only the switch** with a hair dryer. The relay must
   click off within 2 minutes and stay off once cool. Unplug and refit the switch. It
   must cool below about 40 C before Start works again.
8. **Pulse.** Press Start and pulse the solenoid at low power for 50 ms. It should
   twitch once, and the relay must stay on.
9. **Crash test.** Two checks, both needed:
   - *Timer.* While the program holds the solenoid on at low power, pull the heartbeat
     wire off Pi pin 11, touching nothing else. The solenoid must release almost at
     once. TC4468 pin 1 must still show a voltage, which proves that the timer did it
     and not a lost strength signal. Press Stop before refitting the wire.
   - *Program.* Hold the solenoid on again, then kill the program without letting it
     clean up. The solenoid must turn off almost at once.
10. **Force, then heat.**
    - *Force, solenoid cool.* At full power, press on a kitchen scale raised on
      blocks, 2 s at a time. A must stay near 12 V. Its listed force is about 610 g. Accept 450 g or more: the
      key needs at most 190 g to press slowly, and the rest gives it speed.
    - *Heat.* This checks that the cutoff acts before the coil gets too hot. Hold it
      at full power for 1 minute at a time, using a separate program mode that turns
      itself off after 60 s, with a thermometer on its surface. After
      each minute, unplug, wait 15 s, disconnect one solenoid lead and measure the
      coil. Stop for good if it reads 30% above step 2, about 75 C hotter inside.
    - The relay should click off when the surface is at about 55 to 65 C. **Reaching
      70 C means the cutoff has failed:** press Stop and do not go on.
11. **On the Casio.** Let the solenoid cool. Place the rig with the lower stop set,
    and start at low power.
