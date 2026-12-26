# Test instrument: Casio CTK-2500

## Properties

| Property | Value | Basis |
| --- | --- | --- |
| Keys | 61, unweighted | [Manual](https://www.manua.ls/casio/ctk-2500/manual?p=26), retailers |
| Loudness response | None: one volume for any press | Confirmed by the owner |
| MIDI or USB | None | Manual |
| Headphone output | 6.3 mm stereo, up to 4.5 V RMS | Manual |
| Size | 946 x 307 x 92 mm | Retailer listing |
| Force that presses one key | 1.8 N or less | Measured 2026-12-26 |
| Travel at the front edge | 12.7 mm (7/8 in down to 3/8 in) | Measured 2026-12-26 |
| Visible white key length | 138 mm (5 7/16 in) | Measured 2026-12-26 |

The force is an upper limit: 0.75 US cup of water in a plastic cup, about 190 g,
was enough on a single key. The minimum was not found. Casio does not appear to
publish a key force.

## Where to press

The advertised solenoid stroke is 10 mm, and one listing says 8.5 mm. Both are
less than the 12.7 mm travel at the front edge. Travel shrinks evenly toward the
key's pivot, so the solenoid presses farther back.

**Press 1 3/4 in (44 mm) behind the front edge.** This is just in front of where
the black keys usually begin, about 2 in back. From `tools/press_point.py`:

| Pivot position | Travel at the press point | Force for a fast press |
| --- | --- | --- |
| At the end of the visible key | 8.6 mm | 5.8 N |
| 1 in farther back | 9.2 mm | 5.6 N |

**Design force: 6 N.** This assumes a 25 ms press, 30 g of key mass felt at the
front edge and a 50 g plunger. Both masses are estimates.

If the real stroke is 8.5 mm, the key may stop just short of the bottom. That is
acceptable if the note sounds reliably, and it would avoid the landing noise.

Black keys need a second row of solenoids farther back, sized from their own
measurements.
