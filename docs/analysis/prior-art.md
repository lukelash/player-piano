# Prior art

How hobbyists and manufacturers have solved this problem, reviewed 2026-12-25.
No source gave measured noise levels that we could read and verify.

## Hobbyist builds

| Build | Actuators | Velocity control | Reported problems |
| --- | --- | --- | --- |
| [Paul Junkin](https://blog.arduino.cc/2025/02/18/this-robotic-piano-has-solenoids-for-all-88-keys/) | 88 solenoids, 12 V, 25 N, above the keys | PWM | Audible click, reduced with [orthodontic rubber bands](https://hackaday.com/2025/02/16/piano-gets-an-arduino-implant) |
| [PianoProject](https://github.com/bbswitzer/PianoProject) | JF-1039B, 24 V, under the key backs | PWM, tuned by trial and error | 750 mA measured against 400 mA rated; "unreasonably hot" after 40 s; clicking when held below full power |
| [UCLA students](https://newsroom.ucla.edu/stories/how-two-ucla-students-built-self-playing-piano-does-impossible) | Solenoids under the keys, three staggered rows | None | First solenoids too weak, larger ones did not fit; rods misaligned and rotated |
| [Logos Foundation](https://www.logosfoundation.org/instrum_gwr/playerpiano.html) | Ledex 195207-228, 88 keys, above a grand piano's keys | 24 V pulse, about 12 V hold | Controller crash left outputs on and melted eight solenoids; plungers need periodic cleaning |
| [Bradley Gannon](https://bradleygannon.com/blog/2024/self-playing-piano-part-two/) | Hand-wound, 24 V, upright | PWM above 20 kHz | Clicks from loose joints and hard contact, fixed with soft pads and glue; heat softened printed parts |
| [Urban Maker Kraft](https://urbanmakerkraft.com/2024/08/10/player-piano-project-v1/) | JF-1039B, 88 keys | Not checked | Frame flexed with 5 or more keys down, so solenoids bottomed out and clicked |

None of these write-ups describes position feedback.

## Commercial approaches

**Yamaha** pushes up the back of each key with a solenoid.

- Sensors track the key, and the controller corrects its position and velocity
  against a planned path ([US 7,279,630](https://patents.google.com/patent/US7279630B2/en)).
- Optical key sensors are used because sensors built into the solenoids are costly
  and the plunger can separate from the key
  ([US 6,969,791](https://patents.google.com/patent/US6969791B2/en)).
- Hot coils push less, so notes come out softer
  ([US 5,530,198](https://patents.google.com/patent/US5530198A/en)).
- An early design used felt cushions, staggered coils and shared yokes that spread
  heat ([US 4,513,652](https://patents.google.com/patent/US4513652A/en)).

**Burgett** (PianoDisc) patents describe timed drive without position feedback.

- Each strike has three phases: a strong pulse, a weaker trough and a clamp. PWM
  runs at 43 kHz ([US 5,756,910](https://patents.google.com/patent/US5756910A/en)).
- The same patent says force can vary by as much as 10 to 1 over the stroke.
- Two braking pulses quiet the key's return: about 15 ms starting 10 ms after
  release, then a stronger one of about 20 ms. Return takes about 38 ms instead of
  35 ms ([US 6,153,819](https://patents.google.com/patent/US6153819A/en)).

Google Patents lists all six as expired. That is not legal advice; get a
professional check before any commercial use.

## Effect on this project

| Finding | Change |
| --- | --- |
| The return stroke is a known noise source | Add REQ-N4; compare release methods in TP-001 |
| The plunger can separate from the key | Sense the key as well as the plunger |
| A listed solenoid drew nearly twice its rated current | Measure current and temperature before sizing the supply |
| Clicking when held at reduced power | Test hold noise with PWM at 20 kHz or higher |
| Commercial systems push from under the key backs | Preferred location for the full build; the rig may still press from above |
| A software crash destroyed solenoids | Keep a heat cutoff that works without the controller |
| A flexing frame causes clicks | Make the frame stiff enough for chords, not one key |
| Strong solenoids are wider than a key | Plan for staggered rows and guided, non-rotating rods |

## Limits of this review

- Long patents were read partly through generated summaries.
- One [hobby build](https://www.hackster.io/Netcamprojects/arduino-powered-player-pianos-and-player-xylophones-d4e36d)
  that reportedly measured noise could not be opened.
- The PianoProject source code, which should contain its timing values, has not
  been reviewed.
