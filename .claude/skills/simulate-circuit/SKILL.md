---
name: simulate-circuit
description: Simulate a circuit in this project with LTspice from the command line, check it against limits and explain the result. Use after any change to a simulated circuit or its parts, to answer "what happens if" questions about a circuit, or when asked to simulate something.
---

# Simulate a circuit

Part of step 2 of [the workflow](../../../docs/workflow.md). Working example:
[demo simulation](../../../hardware/rig-01/simulation/README.md). Why LTspice:
[decision 0008](../../../docs/decisions/0008-simulate-with-ltspice.md).

## Before running

A result counts as evidence only when all four are done. Until then, call it a trial.

1. **Connections.** List every connection, pin, polarity and value in the circuit file
   and compare it with the wiring diagram. Write down everything left out.
2. **Models.** Compare each model value with the exact part's datasheet and add a test
   circuit that reproduces the key ones. Never call a hand-fitted model the
   manufacturer's.
3. **Guesses.** Label each value that is not measured or sourced `ESTIMATE`, and give a
   range to sweep.
4. **Limits.** Write the pass limits and hand-calculated expected values into the script
   **before** the first run. If a limit changes later, record why.

## Run

`python run.py` in the simulation folder, or one file with:

    "%LOCALAPPDATA%\Programs\ADI\LTspice\LTspice.exe" -b file.cir

- LTspice writes the `.meas` results to `file.log` and waveforms to `file.raw`. Run in a
  temporary folder and do not commit them.
- Set a time limit on every run. If one stalls, try
  `.options method=gear threads=1` and damping for undamped inductors. Then confirm
  that the change did not alter the answer.
- For a "what if" question, change a copy or a `.param`, not the committed circuit.

## Check the result

1. The settled values agree with the hand calculation.
2. Halving the time step does not change the conclusion.
3. Sweeping each estimate does not change the conclusion. If it does, the finding
   depends on a guess: say so and say what to measure.
4. Copies with planted faults fail. Include a reversed diode and an out-of-range value.

## Report

- Label numbers **simulated**, never measured. Record the LTspice version, what was
  left out and which estimates matter most in the folder's `README.md`.
- A passing simulation is not proof of safety. It does not replace `/design-review`,
  the meter checks or a person checking the wiring.
- `/design-review` covers the circuit file, models and limits too. The author does not
  approve their own model.
- When real measurements exist, compare them with the prediction and correct the model.
