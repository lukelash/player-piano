# Review: demo simulation, stage 1

**Subject:** [LTspice simulation](../../hardware/rig-01/simulation/README.md) of the
demo's solenoid, MOSFET and Diode 1. The circuit itself did not change.

**Result:** no open blocker or major finding after round 2. The five minor fixes from
round 2 have not been re-reviewed.

Both rounds used a new general agent told to follow the `electrical-reviewer`
instructions. Both ran LTspice themselves.

## Round 1: build after fixes

The circuit file matched the wiring diagram.

| Severity | Problem | Fix |
| --- | --- | --- |
| Major | IRLZ44 model judged against the IRLZ44N's 55 V limit. An IRLZ44N model failed the check | Both parts modelled, each against its own datasheet |
| Major | The worst case was worst for heat, not voltage, and fixed estimates kept it passing | Separate worst cases; driver resistance, damping, diode leads and wiring varied |
| Minor | Result stated as 51 V, without saying whether it is a hazard | Reported as breakdown, with its energy |
| Minor | Voltage without Diode 1 was a model input, and only one part's energy rating was quoted | Explained; corrected range and ratings |
| Minor | Missing checks: gate resistor, gate voltage, diode reverse voltage, capacitance | Added |
| Minor | Omissions not all listed | Listed |

This round was not blind: the request named the wiring spike as a question. It also read
the working repo, not a clean copy.

After round 1, breakdown is accepted in cases with 2 uH or more of wiring if energy and
heat stay within limits. Before, any peak over 55 V failed. The reason is that the
IRLZ44N is rated for repeated breakdown at far higher energy.

## Round 2: no problems above minor

Run on a clean copy, without mention of round 1.

| Severity | Problem | Fix |
| --- | --- | --- |
| Minor | Hold simulated only at 30% strength | 90% cases added; heat figure corrected; 20 kHz recorded in the demo guide |
| Minor | Breakdown energy not captured while holding | Shown as `nan`; judged by average heat |
| Minor | 11 mJ repetitive rating belongs only to the IRLZ44N | Stated |
| Minor | Gate-wire turn-off time given for one coil only | Range given; 100 mH case added |
| Minor | Diode reverse voltage depends on the time step | Column marked approximate |

## Not verified

- Coil and wiring inductance, damping and lowest coil resistance. Peak voltages depend on
  them. Measure the coil; check the peak with an oscilloscope.
- Driver resistance at 5 V and the diode's capacitance.
- Everything the simulation leaves out, and the finished wiring, which a person must check.
