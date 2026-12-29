# Demo simulation, stage 1

LTspice simulation of the [demo's](../demo.md) solenoid, MOSFET and Diode 1. It checks
the design on paper. It does not replace the meter checks or power-up steps.

## Run it

Install LTspice 26 (`winget install AnalogDevices.LTspice`), then:

    python run.py          # about 25 seconds; exits with an error if a check fails
    python run.py --plot   # also redraws the graph; needs matplotlib

To explore by hand, open `solenoid-driver.cir` in LTspice and run it. It is a text
circuit, so there is no drawn schematic. The limits, and where each comes from, are at
the top of `run.py`. The parts list allows either of two MOSFETs, so every case runs with
both.

## Results

All numbers are **simulated**, with LTspice 26.2.1.

| Case | Peak voltage, IRLZ44N | Peak voltage, IRLZ44 | Coil current |
| --- | --- | --- | --- |
| Full-power strike, coil of 5 to 100 mH | 36 V | 31 V | 0.99 A |
| Worst case for voltage, 1 uH of supply wiring | 48 V | 41 V | 1.11 A |
| The same, 2 uH | **55 V, breakdown** | 50 V | 1.11 A |
| The same, 5 uH | **55 V, breakdown** | **60 V, breakdown** | 1.11 A |
| Hold at 30% strength, 20 kHz | 21 V | 18 V | 0.28 A |
| Hold at 30%, worst case for voltage, 5 uH | 41 V | 31 V | 0.31 A |
| Hold at 90%, worst case for voltage, 1 uH | 46 V | 39 V | 0.99 A |
| The same, 5 uH | **55 V, breakdown** | **60 V, breakdown** | 0.99 A |
| Strike without Diode 1 | **55 V, breakdown** | **60 V, breakdown** | 0.99 to 1.11 A |

![MOSFET voltage and solenoid current at switch-off, with and without Diode 1](strike.png)

"Breakdown" means that the MOSFET itself stops the voltage rising, by turning the energy
into heat. The models use each part's minimum breakdown voltage; a real part's may be
higher.

- **Diode 1 is needed.** Without it, only breakdown limits the voltage at every switch-off,
  and holding a key at reduced power does not work. Each strike puts 3 to 66 mJ into the
  MOSFET. The IRLZ44N is rated for 210 mJ once but only 11 mJ repeatedly.
- **Long supply wires cause a brief spike, even with Diode 1.** Current in the wires between
  the 1000 uF capacitor and the solenoid, including the button and relay wiring, has
  nowhere to go at switch-off. In the worst case it reaches breakdown, but the energy is
  about 0.004 mJ per strike, far below the IRLZ44N's 11 mJ rating. The IRLZ44 datasheet
  gives no repetitive rating, so for that part this is an inference. At high strength with
  long wires, breakdown can repeat at every PWM cycle; the heat below includes that. No
  design change is needed. Keep the supply
  and return wires short and together, and Diode 1's leads short.
- **The MOSFET stays cool:** 0.09 W at most, about 6 C of warming.
- **The coil turns off if the gate wire comes loose** during a strike. The current falls by
  90% in about 3 ms for a 20 mH coil, and 17 ms for 100 mH.
- **Release time depends on the coil.** Current takes 1 to 17 ms to fall by 90%, for 5 to
  100 mH. This is electrical only, not the plunger's return time.

## Limits

- **Left out:** Stop, Start and relay contacts (only their wiring is represented), the
  relay coil, Diode 2, thermal switch, 2.2k drain, timer chip, driver logic and the Pi.
  The fuse and cable are one 0.1 ohm resistor. The inductance of the MOSFET's own ground
  wire is also left out; it slows switching, which lowers the peak.
- **Estimated, not measured:** coil inductance and lowest resistance, wiring inductance and
  damping, Diode 1's lead inductance, cable resistance, and driver resistance at 5 V. The
  peak voltages depend mostly on the wiring estimates and may be well off. An oscilloscope
  could check them on the real circuit; a multimeter is too slow.
- The coil is a fixed resistor and inductor. A real one changes as the plunger moves, so
  force, motion, noise and temperature are not predicted.
- The [part models](parts.lib) are fitted by hand to datasheets, not supplied by the
  manufacturers. `run.py` checks on-resistance, MOSFET capacitance and diode voltage. The
  diode's capacitance is an estimate.
