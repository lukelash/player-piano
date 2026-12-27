# Cost estimates

US dollars, December 2026. Excludes shipping, tax and tools.

## Single-key rig

See the itemized [parts list](../../hardware/bom.csv).

## 12-key version

Based on the JF-1039B at 24 V. With the Adafruit 413, 14 solenoids cost about $188 at
the 10-unit price of $13.46, near the top of the range, and 12 at once need about
12 A at 12 V (144 W).
With the Ledex 195207-228, 14 cost about $500 to $600 at single-unit prices of $36
to $43, and 12 striking at once need about 15 A at 24 V (360 W).

| Part | Estimate | Basis |
| --- | --- | --- |
| 14 solenoids, including 2 spares | $70 to $185 | Listings: $4 to $5 in bulk, about $13 retail |
| 12 drivers with current sensing | $50 to $100 | Estimate |
| 12 key sensors, if used | $25 to $50 | Estimate |
| Teensy 4.1 | $32 to $36 | [SparkFun](https://www.sparkfun.com/teensy-4-1.html) |
| 24 V 350 W supply, enclosure, fuses, stop button | $60 to $90 | Supply about [$32](https://www.jameco.com/z/LRS-350-24-MEAN-WELL-350-4W-24VDC-14-6A-Single-Output-Enclosed-Power-Supply_2219823.html); rest estimated |
| Frame, felt, rubber, rod guides | $50 to $100 | Estimate |
| Wiring, connectors, boards | $40 to $70 | Estimate |
| **Subtotal** | **$327 to $631** | |
| **With 20% contingency** | **about $390 to $760** | |

The Raspberry Pi is already on hand. Some rig parts carry over.

**Power:** a builder measured 18 W per solenoid, so 12 at once need about 216 W.

**Main uncertainty:** if the solenoid is unsuitable and a replacement costs $30 to
$40, the total rises by roughly $250 to $450.
