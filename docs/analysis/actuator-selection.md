# Actuator selection

**Status:** first pass, from published figures and a simple model. No measurements.
See [prior art](prior-art.md) for how others have built these systems.

## Conclusion

Start with a **solenoid that has soft stops, stays in contact with the key, and is
controlled using position feedback**. It is the approach described in Yamaha's
automatic-piano patents [1] and the most plausible route to an affordable 88 keys.
Test it against a voice coil, which should be quieter but costs far more.

Choose a solenoid by its force **at the start of the stroke**, not its headline
rating. Aim for roughly 15 N averaged over 10 mm of travel.

## What the key needs

| Quantity | Value | Basis |
| --- | --- | --- |
| Force to start a slow press | about 0.5 N (50 g) | Sourced [2] |
| Key travel | about 10 mm | Sourced [3] |
| Hammer speed, medium-soft playing | 0.7 to 1.25 m/s | Sourced [4] |
| Hammer speed, practical legato limit | about 4 m/s | Sourced [4] |
| Hammer speed, maximum struck touch | 6.8 m/s | Sourced [4] |
| Hammer moving mass | 11 g | Estimate |
| Hammer-to-key speed ratio | 5.5 | Estimate |
| Key and action mass felt at the key | 100 g | Estimate |
| Actuator moving mass | 50 g | Estimate |

`tools/actuator_sizing.py` assumes constant force over 9 mm of travel, up to
where the hammer is released:

| Hammer speed (m/s) | Average force (N) | Travel time (ms) |
| --- | --- | --- |
| 0.70 | 1.0 | 141 |
| 1.25 | 2.0 | 79 |
| 2.00 | 4.1 | 49 |
| 4.00 | 14.8 | 25 |
| 6.80 | 41.6 | 15 |

The times are plausible against published key-bottom times, which range from about
20 ms to 230 ms [4]. The forces depend on the estimated masses and need measuring.

What this means:

- **Force rises with the square of hammer speed.** Setting the limit at 4 m/s
  instead of 6.8 m/s cuts the force by almost two thirds.
- **Soft playing is the control problem.** Very soft notes need about 1 N, half of
  it just to overcome the key's resistance. Small friction changes matter most here.
- **Holding is cheap.** It needs roughly the 0.5 N scale of force, so power can
  drop sharply after the strike.
- **Actuator mass matters.** It costs force, and its energy becomes stop noise.

Pushing the back of the key from inside changes the leverage: less travel, more
force. Commercial systems work this way, and it is the preferred location for the
full build. Repeat the sizing once the piano's geometry is known.

## Candidates

Ratings are engineering judgment unless a source is given.

| Option | Quietness | Consistency | Cost per key | Verdict |
| --- | --- | --- | --- | --- |
| Solenoid, open loop | Poor: impacts at both ends | Fair: changes with heat | Low | Baseline only |
| Solenoid, damped, closed loop | Good if tuned | Good | Low to medium | **Lead** |
| Voice coil | Very good | Very good: force proportional to current [5] | High | Benchmark |
| Gimbal motor with lever | Potentially very good | Very good | Medium | Test one |
| Hobby servo | Poor: gear noise | Fair | Low | Reject |
| Pneumatic | Poor: valves and compressor | Fair | Medium | Reject |

### Solenoids

Force falls steeply as the air gap grows, so a solenoid is weakest at the start of
the stroke, where the key needs accelerating. One hobby part, the JF-1039B, is
listed at 25 N with 10 mm travel at 12 V and 400 mA [6]. That is under 5 W, so 25 N
is probably available only near the end of the stroke. A builder using the 24 V
version measured 750 mA (18 W) and found it "unreasonably hot" after 40 seconds
[10]. Reduce power once the key is down. Require a force-stroke curve, or measure
one.

**First test parts:** compare two on rig 01, one of each, before buying 12.

| | Adafruit 413 | Ledex 195207-228 [11] |
| --- | --- | --- |
| Unit price | $14.95 | about $36 to $43 (search summaries) |
| Force at 9.5 to 10 mm | 6 N at 12 V | 7.4 N at 24 V; 2.1 N at 12 V |
| Force at 6.4 mm | Not published | 11.1 N at 24 V; 3.3 N at 12 V |
| Force at 3.2 mm | Not published | 18.0 N at 24 V; 7.2 N at 12 V |
| Limit at strike power | 50% duty | 25% duty, 32 s |

The Ledex is the only candidate found with a published force curve. Logos
Foundation chose it for its [grand piano player](https://www.logosfoundation.org/instrum_gwr/playerpiano.html),
which pulses at 24 V and holds at about 12 V. It has no return spring, and a spring
uses some of its force. Its force at the start is still below the 15 N average
estimated for loud weighted notes, so test it on the lever first.

[Adafruit 413](https://www.adafruit.com/product/413), 12 V. It
replaces the JF-1039B, whose listing was unavailable on 2026-12-26. It publishes a
6 N **starting** force, which matches the 6 N Casio target but leaves no margin.
Force normally rises through the stroke, so a fast press should still be possible.
It is not sized for weighted keys, which may need about 15 N. A reseller lists an
older 24 V version at 15 N for similar power, which is inconsistent with the 12 V
figure and should not be relied on.

Rejected or unverified in the 2026-12-26 search:

| Option | Reason |
| --- | --- |
| JF-1250B, JF-1253B and similar (42 to 60 N) | No starting force published |
| Heschen HS-1564B (60 N) | Listed starting force is only 3 N |
| Geeplus push-pull range | Stroke over 6 mm only in large, heavy models |
| Kendrion LHS0500014 | 17.5 N at the start, but $455 each |
| Used PianoDisc solenoids, about $15 | Made for this job, but no specifications found |

Reddit could not be searched: it blocks the search tool.

One 88-key hobby build settled on 25 N solenoids with PWM velocity control [7].

Sources of solenoid noise, and the planned remedies:

| Source | Remedy |
| --- | --- |
| Plunger hitting its end stop | Let the key bottom first; elastomer stop |
| Plunger hitting the key | Keep a felt tip resting on the key |
| Return impact | Ramp the current down, or apply timed braking pulses |
| Sliding rattle | Low-friction guide, close fit |
| Coil whine | PWM at 20 kHz or higher |
| Frame resonance | Stiff frame, isolated mounting |

### Voice coils

Force is proportional to current and there is no iron plunger to slam. Industrial
units are expensive: one surplus unit was listed at $159 and one new unit at
$1,801 [8][9]. At 88 keys, even $159 each is about $14,000. A custom-wound design
would need to be far cheaper to be viable for the full build.

### Gimbal motors

A direct-drive brushless motor with a short lever has no gears, and its force is
also controllable. The unknowns are the price of 88 motor drivers and the space:
white keys are only about 23.5 mm apart, so motors would need staggering.

## Drive and sensing

- 24 V supply (12 V for the Adafruit 413), one low-side logic-level MOSFET and flyback path per key.
- Control **current**, not just PWM duty. Coil resistance rises about 0.39% per °C,
  so a coil 50 °C warmer draws about 16% less current at the same voltage.
- Sense position with a linear Hall sensor and magnet, or a reflective optical
  sensor. Yamaha's patents describe both plunger and key sensing, and note that
  the plunger and key do not always move together [1]. Sense both in TP-001, and
  use the key as the reference.
- Teensy 4.1 is the provisional rig controller, for its USB MIDI support and
  processing headroom. Reconsider for the 88-key design.

## Sources

1. Yamaha patents [US 7,279,630](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7279630)
   and [US 6,969,791](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6969791).
   Check patent status before any commercial use.
2. [Sweetwater, key weight experiment](https://www.sweetwater.com/insync/keyboard-action-and-key-weight-experiment/)
3. [Steinway KMD analysis report](https://higherlogicdownload.s3.amazonaws.com/PTG/d907a2ed-72af-49c3-a4eb-b72ee7020db5/UploadedImages/KMD_Analysis_Report_-_Steinway.pdf)
4. [Goebl, Bresin and Galembo (2005)](https://iwk.mdw.ac.at/goebl/papers/Goebl-Bresin-Galembo_JASA2005_PianoAction.pdf)
   and [related work by the same group](https://www.researchgate.net/publication/2472699_The_piano_action_as_the_performer's_interface_Timing_properties_dynamic_behaviour_and_the_performer's_possibilities)
5. [UCLouvain, voice-coil piano key actuator](https://research.dial.uclouvain.be/bitstreams/cc4de38d-7cc3-42a4-b911-5ccd68408f45/download)
6. [Arduino forum, JF-1039B](https://forum.arduino.cc/t/looking-for-solenoid-datasheet/919332)
   and [reseller listing](https://www.theengineerstore.in/products/dc-12v-25n-10mm-push-pull-solenoid-electromagnet)
7. [Arduino blog, 88-key solenoid piano](https://blog.arduino.cc/2025/02/18/this-robotic-piano-has-solenoids-for-all-88-keys/)
8. [eBay voice coil listings](https://www.ebay.com/shop/voice-coil-actuator?_nkw=voice+coil+actuator)
9. [H2W NCC04-10-005-1A](https://www.e-motionsupply.com/product_p/ncc04-10-005-1a.htm)
10. [PianoProject](https://github.com/bbswitzer/PianoProject)
11. [Ledex Model 100 STA push datasheet](https://assets.rs-online.com/v1698862038/Datasheets/03e21462ff9ae95b3410a27c0fc7c6db.pdf),
    read directly; forces converted from ounces

Most sources were read as search summaries on 2026-12-25. The patents in [1] and
source 10 were read more closely. Check the originals before relying on a figure
for a purchase.
