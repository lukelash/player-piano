# Electrical design checklist

Used when designing a circuit and when reviewing one. Work through every section.
Mark an item "not applicable" with a reason instead of skipping it.

## 1. Evidence

- Every rating comes from the manufacturer's datasheet for the exact part number.
  Record the link. Mark anything else as unverified.
- Show each calculation with units. Use worst case: highest supply voltage, lowest
  coil resistance (cold), highest ambient temperature.

## 2. Each part

| Part | Check |
| --- | --- |
| Supply | Voltage matches the load; current covers the peak with margin; certified |
| MOSFET | Fully on at the **actual** gate voltage, using the specified on-resistance and not the threshold voltage; drain voltage margin; heat |
| Gate driver | Supply range; input thresholds suit a 3.3 V signal; unused inputs tied off |
| Flyback diode | Direction; reverse voltage; peak and average current; heat |
| Coil | Voltage, current, duty and maximum on-time |
| Resistors and capacitors | Power, voltage and polarity |
| Wires, connectors, breadboard | Current rating of every contact in the coil path |
| Switches | DC rating at the actual voltage and current |

## 3. Connections

- Trace each net from source to return. Compare every pin number and polarity with
  the datasheet.
- No path puts more than 3.3 V on a Teensy or Raspberry Pi signal pin.
- Control and power circuits share one ground.
- The diagram, build guide and parts list agree.

## 4. States

Say what the coil does in each state. It must be off, or limited, in all of them.

- Coil power on with the controller off, and the reverse
- Controller starting, restarting and crashed with its output high
- Supply unplugged, with charge still stored in capacitors

## 5. Single failures

- Each signal wire, ground wire and coil wire coming loose
- MOSFET failed shorted
- Coil shorted; coil left on
- Stop button pressed while the coil is on, including energy stored before and
  after the button
- Thermal switch: does it act soon enough, and without software?
- Fuse: does it protect the wiring, and what does it **not** protect?

## 6. Bench use

- Power-up steps go from least to most energy, and each check can fail visibly.
- Each check gives the expected reading on the circuit as drawn.
- A beginner could follow the steps without guessing.
