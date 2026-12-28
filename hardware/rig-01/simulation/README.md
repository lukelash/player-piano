# Demo simulation, stage 1

LTspice simulation of the [demo's](../demo.md) solenoid, MOSFET and Diode 1. It checks
the design on paper. It does not replace the meter checks or power-up steps.

Not included yet: relay, buttons, thermal switch, timer chip and gate driver logic.

## Run it

Install LTspice 26 (`winget install AnalogDevices.LTspice`), then:

    python run.py          # about 10 seconds; exits with an error if a check fails
    python run.py --plot   # also redraws the graph; needs matplotlib

To explore by hand, open `solenoid-driver.cir` in LTspice and run it. It is a text
circuit, so there is no drawn schematic.

## Results

All numbers are **simulated**, with LTspice 26.2.1.

| Case | Peak MOSFET voltage | Coil current | MOSFET heat |
| --- | --- | --- | --- |
| Full-power strike, coil of 5 to 100 mH | 27 V | 0.99 A | 0.03 W |
| Worst case: 12.36 V supply, weak gate drive, 11 ohm coil | 29 V | 1.11 A | 0.04 W |
| Worst case with 5 uH of wiring | **51 V** | 1.11 A | 0.04 W |
| Hold: 20 kHz, 30% on | 18 V | 0.29 A | 0.01 W |
| Strike without Diode 1 | **60 V, at breakdown** | 0.99 A | 0.03 W |
| Hold without Diode 1 | **60 V, at breakdown** | about 0 A | under 0.01 W |

![MOSFET voltage and solenoid current at switch-off, with and without Diode 1](strike.png)

- **Diode 1 is needed.** Without it, every switch-off drives the MOSFET to breakdown,
  above the IRLZ44N's 55 V rating, and holding a key at reduced power does not work.
  One strike puts 10 to 52 mJ into the MOSFET. The IRLZ44 is rated for a single 400 mJ
  pulse under its datasheet's conditions, so one mistake may not destroy it.
- **Long supply wires matter.** Diode 1 does not absorb energy stored in the wires between
  the 1000 uF capacitor and the solenoid, which include the button and relay wiring.
  Keep them short and close to their ground return. A small capacitor from point A to
  ground might help, but is not designed or reviewed.
- **Release time depends on the coil.** Current takes 1 to 17 ms to fall by 90%, for 5 to
  100 mH. This is electrical only, not the plunger's return time.

## Limits

- **Estimated, not measured:** coil inductance, wiring inductance and damping, cable
  resistance and gate driver resistance. The two peak voltages above depend mostly on
  the wiring estimate. Measure the coil's resistance and inductance when it arrives.
- The coil is a fixed resistor and inductor. A real one changes as the plunger moves, so
  force, motion, noise and temperature are not predicted.
- The [part models](parts.lib) are fitted by hand to datasheets. `run.py` checks on-resistance
  and diode voltage only; breakdown and capacitance are not checked independently.
- The models have not had an electrical review.
