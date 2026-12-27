# Electrical review: single-solenoid demo

**Date:** 2026-12-27. **Reviewer:** `electrical-reviewer` instructions, run by an AI
agent. **Verdict: build after fixes.** All findings are open.

This does not replace a check of the finished wiring by a person.

## Open findings

| # | Severity | Problem | Proposed fix |
| --- | --- | --- | --- |
| 1 | Major | The gate's 10k is on the breadboard and the MOSFET is not. If the wire between them comes loose, the coil can stay on | Connect the 10k directly from gate to source at the MOSFET |
| 2 | Major | No hardware on-time limit or watchdog, though [safety.md](../safety.md) requires them. The thermal switch may reset itself and turn the coil back on | Add a hardware pulse limiter, or record an exception for an attended demo with a software limit and watchdog |
| 3 | Major | The thermal switch test has no time or temperature limit | Add both, with an instruction to press stop |
| 4 | Major | Listings found for the KSD9700 thermal switch give no DC rating | Choose one rated for at least 12 V DC, 2 A |
| 5 | Minor | The 600 g pass mark leaves 2% margin, and a hot coil pushes less | Test cold; base the mark on the force the key needs |
| 6 | Minor | The first meter check can look like a short while the capacitor charges | State the expected reading; add a diode stripe check |
| 7 | Minor | First power-up uses a 3 A adapter, but safety.md asks for a current-limited supply | Use a bench supply, or record an exception |
| 8 | Minor | The MOSFET and its ground return are not clearly in the lever-connector zone | Redraw the zone and label the main ground junction |

Number 4 was listed as unverified in this review, and rated major in the review of a
test copy. Findings 1, 2, 3, 4 and 6 also apply, wholly or partly, to
[rig 01](../../hardware/rig-01/README.md), which has not been reviewed.

Not verified: no manufacturer datasheet PDF could be read, so part figures came from
search summaries and third-party pages.

## Test of the reviewer

The same request was run on three copies of the design. The reviewer was not told
that faults had been planted.

| Copy | Planted faults | Result |
| --- | --- | --- |
| Real design | None | No blocker; findings above |
| Copy 1 | Diode reversed; gate resistor removed | Both found; "do not build" |
| Copy 2 | 24 V supply on the 12 V solenoid; MOSFET not specified at 5 V | Both found; "do not build" |

Limits of this test: four obvious faults, one run each. The runs used a general agent
told to follow the reviewer's instructions, so its read-only tool list was not
tested. Severity ratings for the same issue varied between runs.
