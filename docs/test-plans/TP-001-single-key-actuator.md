# TP-001: Single-key actuator comparison

**Purpose:** choose the actuator using measured noise, consistency and efficiency.

## Candidates

| Code | Configuration |
| --- | --- |
| A1 | Solenoid, open loop, no damping (baseline) |
| A2 | Solenoid, soft stops and felt contact, resting on the key |
| A3 | A2 plus position sensing and closed-loop control |
| B | Voice coil, closed loop (quietness benchmark) |
| C | Direct-drive brushless gimbal motor with a short lever |

A1 to A3 use the same solenoid, so they show what damping and feedback each add.

## Equipment

- One piano key and its complete action, on a piano or a bench model
- Rigid frame that isolates the actuator from the piano case
- Current-limited 24 V supply, driver with current sensing, microcontroller
- Position sensor, thermocouple, and a microphone fixed 1 m away

Record the part numbers, positions, microphone gain and room noise floor.

## Procedure

1. **Static force.** Measure actuator force every 1 mm of stroke at rated
   current. Compare with the sizing model before attaching the key.
2. **Loudness range.** Strike at 10 drive levels, 20 times each.
3. **Mechanism noise.** Repeat step 2 with the string muted so it cannot sound.
   Also run the actuator clear of the key, to separate its noise from the action's.
4. **Consistency.** 100 strikes each at soft, medium and loud levels.
5. **Repetition.** Increase the rate until notes are missed.
6. **Heat.** Loop a dense pattern for 20 minutes, then repeat step 4 while warm.
7. **Hold.** Find the minimum power that keeps the key down.

## Results to report

| Metric | Requirement |
| --- | --- |
| Note level minus mechanism noise, per level | REQ-N1 |
| Loudness and onset standard deviation | REQ-C1, REQ-C2 |
| Loudness drift, cold to warm | REQ-C3 |
| Distinguishable levels, maximum repetition rate | REQ-F2, REQ-F4 |
| Energy per strike, hold power, peak temperature | REQ-E1, REQ-F3 |
| Cost per key at 88 keys | REQ-E2 |

## Decision rule

Reject any candidate that fails a safety requirement. Of those that meet the
noise and consistency requirements, choose the lowest cost per key. If none
meet them, choose the quietest and revisit the targets.
