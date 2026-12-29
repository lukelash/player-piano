---
name: design-circuit
description: Design or change an electrical circuit for this project, producing a wiring diagram, calculations, parts list and power-up steps. Use for any change to a circuit, electronic part, power supply or power-up procedure.
---

# Design a circuit

Step 2 of [the workflow](../../../docs/workflow.md). The builder is a beginner.

## Before drawing

1. Read the goal and its requirements, `docs/safety.md`, `docs/electrical-checklist.md`,
   related decisions, and past findings in `docs/reviews/`. Do not repeat an old mistake.
2. If the goal or a requirement is unclear, ask the owner. Otherwise choose and explain.
3. Get the manufacturer's datasheet for each part. If the PDF is hard to read, download
   it to a temporary folder and extract its text, for example with
   `pdftotext -layout`. Do not commit datasheets. Mark any rating found only in a
   search summary or shop listing as unverified.

## Design

1. Calculate worst-case voltage, current and heat for each part, with its margin.
2. Decide what turns the coil off if the software crashes, a wire comes loose, a
   transistor fails on, or a part overheats. Software alone is not an answer.
3. Prefer parts a hobbyist can buy, with a DC rating where they switch DC.

## Write it down

| File | Content |
| --- | --- |
| `hardware/<assembly>/*.svg` | Wiring diagram with pin numbers and polarity |
| `hardware/<assembly>/*.md` | Protection, ratings with sources, assembly, power-up steps |
| `hardware/bom.csv` | Every part, with the price labelled as listed or estimated |
| `docs/decisions/` | A record for any significant or costly choice |
| `CHANGELOG.md` | Notable changes |

Power-up steps go from least to most energy. For each one, ask: **if the thing this step
tests were broken, would the reading look different?** If not, rewrite the step. Never
have the builder touch wiring while it is powered, unless pulling that wire is the test.

## Self-check

1. Render the diagram and look at the image. Trace every wire, pin and diode stripe.
2. Compare the diagram, guide and parts list with each other.
3. Work through every section of the checklist.
4. Run `python -m unittest` in `tools/` and check that relative links resolve.

5. If the circuit has a simulation, update it and run `/simulate-circuit`. Consider a new
   one where timing, voltage spikes or fault currents are hard to calculate by hand.

Then run `/design-review`. Do not describe a design as safe or verified before that.
