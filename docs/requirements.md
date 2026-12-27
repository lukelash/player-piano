# Requirements

Targets marked **(P)** are provisional engineering judgments, to be confirmed or
revised using TP-001 results.

## Scope

The first complete version plays one octave (12 adjacent keys, black and white).
An acoustic piano is the final target, reached in stages: the Casio CTK-2500, then
a weighted digital piano, then an acoustic
([decision 0004](decisions/0004-staged-test-instruments.md)). Loudness requirements
(REQ-F2, REQ-C1, REQ-C3) do not apply on the Casio, which has one volume.

The design must be able to scale to 88 keys. A person does
not need to play at the same time. Songs are stored in advance; live MIDI input is
out of scope ([decision 0003](decisions/0003-play-stored-files-only.md)).

The piano is not chosen. The apparatus may press the keys from above or be
installed inside, depending on cost and sound quality.

## Functional

| ID | Requirement | Verified by |
| --- | --- | --- |
| REQ-F1 | Play stored Standard MIDI Files | System test |
| REQ-F2 | Produce at least 8 distinguishable, monotonic loudness levels per key **(P)** | TP-001 |
| REQ-F3 | Hold any note for its written duration without overheating | TP-001 |
| REQ-F4 | Repeat one key at 8 notes per second or faster **(P)** | TP-001 |
| REQ-F5 | Play all 12 prototype keys at once | 12-key test |
| REQ-F6 | Perform a stored song with no PC connected | System test |
| REQ-F7 | Receive song files over home Wi-Fi and keep them after power-off | System test |
| REQ-F8 | Let the user choose songs from a list, queue them and stop playback | System test |
| REQ-F9 | Finish the current song if Wi-Fi fails | Fault test |

## Score import

An offline job, separate from playback. See [score import](analysis/score-import.md).

| ID | Requirement | Verified by |
| --- | --- | --- |
| REQ-I1 | Convert printed piano sheet music (PDF or image) to a MIDI file | Import test |
| REQ-I2 | Let the user review and correct the result before it is played | Import test |
| REQ-I3 | Report failed pages and suspect measures instead of hiding them | Import test |

## Quietness

| ID | Requirement | Verified by |
| --- | --- | --- |
| REQ-N1 | Mechanism noise at least 20 dB below the piano note at the same MIDI velocity, at 1 m **(P)** | TP-001 |
| REQ-N2 | No audible drive whine; PWM at 20 kHz or higher | TP-001 |
| REQ-N3 | No fan needed for the 12-key prototype | 12-key test |
| REQ-N4 | Key release is no louder than the strike's mechanism noise at the same velocity **(P)** | TP-001 |

## Consistency

| ID | Requirement | Verified by |
| --- | --- | --- |
| REQ-C1 | Strike-to-strike loudness standard deviation of 1 dB or less over 100 strikes **(P)** | TP-001 |
| REQ-C2 | Note onset standard deviation of 5 ms or less **(P)** | TP-001 |
| REQ-C3 | Loudness drift of 1 dB or less between cold and warm actuator **(P)** | TP-001 |

## Efficiency, cost and safety

| ID | Requirement | Verified by |
| --- | --- | --- |
| REQ-E1 | Reduce power after the strike to the minimum that holds the key down | TP-001 |
| REQ-E2 | Report cost per key, extrapolated to 88 keys, for every actuator option | Analysis |
| REQ-S1 | All keys release on loss of power, control or communication | Fault test |
| REQ-S3 | No key moves at power-up until someone presses Play | Fault test |
| REQ-S4 | A physical stop button cuts solenoid power without software | Fault test |
| REQ-S2 | No permanent damage to the piano, and no force on a key beyond hard human playing | TP-001 |
