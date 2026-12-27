# TP-001: Single-key actuator comparison

**Purpose:** choose the actuator using measured noise, consistency and efficiency.

## Stages

The available test instrument is a Casio CTK-2500 with unweighted keys, no MIDI
output, a 6.3 mm headphone jack and one volume for any press. It cannot represent the load of an acoustic key, so testing is
split:

| Stage | Load | What it can settle |
| --- | --- | --- |
| 1a | Weighted test lever | Force, control, heat, repetition, noise comparison |
| 1b | Electronic keyboard | Contact, fit, timing, repetition, mechanism noise |
| 1c | Weighted digital piano with MIDI | Force on weighted keys, loudness control |
| 2 | Real acoustic key and action | Loudness, noise and consistency requirements |

Run 1b first, on [rig 01](../../hardware/rig-01/README.md). Run 1a before buying
actuators for weighted keys.

**Weighted test lever:** a pivoted key-sized lever with 10 mm travel, felt stops,
about 0.5 N resting resistance and an effective mass of about 0.43 kg at the
contact point. That matches the sizing model without the actuator. It does not
reproduce hammer release, so it cannot replace stage 2.

Limit force on the electronic keyboard: start at 2 N, do not exceed 6 N, and use a
firm travel stop.
Its unweighted keys are not built for the forces an acoustic key needs.

Stage 1b is enough to buy 12 actuators for the Casio. Do not buy actuators for 12
weighted keys before stages 1a and 1c, or for 88 keys before stage 2.

## Candidates

| Code | Configuration |
| --- | --- |
| A1 | Solenoid, open loop, no damping (baseline) |
| A2 | Solenoid, soft stops and felt contact, resting on the key |
| A3 | A2 plus position sensing and closed-loop control |
| B | Voice coil, closed loop (quietness benchmark) |
| C | Direct-drive brushless gimbal motor with a short lever |

A1 to A3 use the same solenoid, so they show what damping and feedback each add.
On rig 01, compare the Adafruit 413 and Ledex 195207-228 in configuration A2, then
run A1 and A3 with the better one.

## Equipment

- Stage 1: weighted test lever and the electronic keyboard
- Stage 2: one piano key and its complete action, on a piano or a bench model
- Rigid frame that isolates the actuator from the piano case
- Current-limited supply matched to the solenoid (12 V or 24 V), driver with current sensing, microcontroller
- Position sensors on the key and the plunger, thermocouple, and a microphone fixed 1 m away

Record the keyboard's headphone output directly for note timing. This leaves the microphone free to capture mechanism noise.

Record the part numbers, positions, microphone gain and room noise floor.

## Procedure

On the lever, use its measured speed at the end of travel in place of loudness.
On the keyboard, turn the volume off in place of muting the string.

1. **Static force.** Measure actuator force every 1 mm of stroke at rated
   current. Compare with the sizing model before attaching the key.
2. **Loudness range.** Strike at 10 drive levels, 20 times each.
3. **Mechanism noise.** Repeat step 2 with the string muted so it cannot sound.
   Also run the actuator clear of the key, to separate its noise from the action's.
4. **Consistency.** 100 strikes each at soft, medium and loud levels.
5. **Repetition.** Increase the rate until notes are missed.
6. **Heat.** Loop a dense pattern for 20 minutes, then repeat step 4 while warm.
7. **Hold.** Find the minimum power that keeps the key down. Listen for clicking
   or whine at reduced power.
8. **Release.** Compare the noise of three release methods: cutting power, ramping
   it down, and two braking pulses. Start the pulses from the published timings in
   [prior art](../analysis/prior-art.md).

## Results to report

| Metric | Requirement |
| --- | --- |
| Note level minus mechanism noise, per level | REQ-N1 |
| Release noise, per method | REQ-N4 |
| Loudness and onset standard deviation | REQ-C1, REQ-C2 |
| Loudness drift, cold to warm | REQ-C3 |
| Distinguishable levels, maximum repetition rate | REQ-F2, REQ-F4 |
| Energy per strike, hold power, peak temperature | REQ-E1, REQ-F3 |
| Cost per key at 88 keys | REQ-E2 |

## Decision rule

Reject any candidate that fails a safety requirement. Of those that meet the
noise and consistency requirements, choose the lowest cost per key. If none
meet them, choose the quietest and revisit the targets.
