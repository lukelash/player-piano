# Electrical review: single-solenoid demo

**Date:** 2026-12-27. **Reviewer:** `electrical-reviewer` instructions, run by an AI
agent. **Latest verdict (round 3): build after fixes.** No blockers in any round. All
findings have been addressed, but **the round 3 fixes have not been re-reviewed**.

| Round | Blocker | Major | Minor | State |
| --- | --- | --- | --- | --- |
| 1 | 0 | 4 | 4 | Fixed; checked in rounds 2 and 3 |
| 2 | 0 | 3 | 4 | Fixed; checked in round 3 |
| 3 | 0 | 1 | 4 | Fixed; not re-reviewed |

Rounds 2 and 3 each used a fresh reviewer that was not told about earlier findings.
Both traced the redesigned circuit pin by pin and found the wiring correct.

This does not replace a check of the finished wiring by a person.

**Owner decision, 2026-12-27:** skip a fourth round. The round 3 fixes changed only test
and assembly steps, not the wiring. Review the steps again together with the Pi test
program, before any power-up.

## Round 1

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

Not verified in round 1: no manufacturer datasheet PDF could be read, so part figures came from
search summaries and third-party pages.

**What was done:** a heartbeat timer (2), a relay that latches off when the thermal
switch opens (2, 4), a 1k gate resistor at the MOSFET (1), and new power-up steps with
limits, expected readings and a series resistor (3, 5, 6, 7). The diagram was redrawn (8).

## Round 2

| Severity | Problem | Fix |
| --- | --- | --- |
| Major | The charged capacitor bypassed the 100 ohm safety resistor | Capacitor disconnected for the first tests |
| Major | A reversed Diode 1 passed every check before the first pulse | Diode-mode test before power |
| Major | The heat test was too gentle and did not expect the cutoff to trip | Full-power bouts, a trip range and stop limits |
| Minor | Relay may latch unexpectedly in the resistor test | Removed by the capacitor fix; instruction added |
| Minor | Relay polarity and internal diode not specified | Terminals labelled; no internal diode |
| Minor | Fuse protection overstated | Reworded |
| Minor | Holding Start defeats the cutoff; heartbeat source not specified | Both documented |

## Round 3

| Severity | Problem | Fix |
| --- | --- | --- |
| Major | The crash test could pass with a dead timer | Pull the heartbeat wire while the strength signal continues |
| Minor | Diode 2 was checked too late | Moved to assembly |
| Minor | A 50 ms reading cannot be seen on a meter | Read during 2 s holds |
| Minor | A clamped thermal switch may not warm enough | Unclamp it for the test |
| Minor | The heat test conflicts with the software time limit | Separate 60 s mode |

## Parts review

A fresh review after exact parts were chosen for the relay, socket, buttons, fuse,
holder, adapter and jack. It covered the whole circuit and guide, including the round 3
fixes. It used a general agent told to follow the reviewer's instructions.
**No blocker or major finding.** The four fixes below have not been re-reviewed.

| Severity | Problem | Fix |
| --- | --- | --- |
| Minor | Tape may not hold the thermal switch on | Clamp only; check before each session |
| Minor | The relay socket check could pass on wrong terminals | Also check 11 to 12 |
| Minor | No expected reading in the crash test | Added |
| Minor | Insulating pad missing from the parts list | Added |

Not verified: Omron's socket drawing, the power jack's current rating, and the items
below.

## Still not verified

- Sensata's own 67L060 datasheet, and whether its metal tab is isolated. The guide now
  has a meter check.
- The solenoid's maximum on-time, which Adafruit does not publish. Step 10 tests it.
- The relay, buttons, fuse and adapter. They had no part numbers in these rounds; see
  the [demo guide](../../hardware/rig-01/demo.md) for the parts chosen afterwards.
- The Pi test program, which is not written.
- [Rig 01](../../hardware/rig-01/README.md), which needs the same changes.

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
