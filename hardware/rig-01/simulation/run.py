"""Simulate the demo's solenoid switch in LTspice and check it against limits.

    python run.py           run every case, print a table, exit 1 if a check fails
    python run.py --plot    also redraw strike.png (needs matplotlib)

Needs LTspice 26 on Windows. Set LTSPICE to its .exe if it is somewhere else.
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
LTSPICE = os.environ.get("LTSPICE") or os.path.expandvars(
    r"%LOCALAPPDATA%\Programs\ADI\LTspice\LTspice.exe")

HOLD = dict(TON="{0.3*50u}", PERIOD="50u", NPULSE="200",  # 20 kHz, 30% on
            TOFF="15m", TEND="20m", TMAX="0.5u")
HOLD90 = dict(HOLD, TON="{0.9*50u}")  # high strength: most current at every switch-off
# Slow, weak gate drive heats the MOSFET most. Fast drive with little damping gives the
# highest voltage. They cannot be one worst case.
HEAT = dict(VSUP="12.36", RCOIL="11", VDRV="4.75", RDRV="30")
VOLTS = dict(VSUP="12.36", RCOIL="11", VDRV="5.25", RDRV="7", RDAMP="1k", LDIODE="0.5u")
CASES = {
    "strike, 5 mH": dict(LCOIL="5m"),
    "strike, 20 mH": {},
    "strike, 100 mH": dict(LCOIL="100m"),
    "strike, worst heat": HEAT,
    "strike, worst volts, 1 uH": VOLTS,
    "strike, worst volts, 2 uH": dict(VOLTS, LWIRE="2u"),
    "strike, worst volts, 5 uH": dict(VOLTS, LWIRE="5u"),
    "hold 30%": HOLD,
    "hold 30%, worst heat": dict(HOLD, **HEAT),
    "hold 30%, worst volts, 5 uH": dict(HOLD, **dict(VOLTS, LWIRE="5u")),
    "hold 90%, worst heat": dict(HOLD90, **HEAT),
    "hold 90%, worst volts, 1 uH": dict(HOLD90, **VOLTS),
    "hold 90%, worst volts, 5 uH": dict(HOLD90, **dict(VOLTS, LWIRE="5u")),
    "gate wire comes off": dict(TOPEN="30m"),
    "gate wire off, 100 mH": dict(TOPEN="30m", LCOIL="100m",  # slow coil: sample later
                                  TON="90m", TOFF="95m", TEND="140m"),
    "no Diode 1, 5 mH": dict(DIODE="0", LCOIL="5m"),
    "no Diode 1, worst, 100 mH": dict(VOLTS, DIODE="0", LCOIL="100m"),
    "hold, no Diode 1": dict(HOLD, DIODE="0"),
}

# Limits, from the datasheets linked in parts.lib unless marked as our choice.
FETS = {
    # breakdown V, on-resistance ohm, capacitances pF
    "IRLZ44N": dict(bv=55.0, ron=0.025, ciss=1700, coss=400, crss=150),
    "IRLZ44": dict(bv=60.0, ron=0.028, ciss=3300, coss=1200, crss=200),
}
AVALANCHE_LIMIT = 1.1e-3  # J per switch-off: our choice, 10% of the IRLZ44N's 11 mJ
#                           repetitive rating. The IRLZ44 sheet gives no repetitive figure.
GATE_LIMIT = 10.0         # V, IRLZ44, the stricter of the two
FET_HEATING = 62.0        # C per W without a heatsink
FET_RISE_LIMIT = 40.0     # C, our choice
DIODE_AMPS = 5.0          # SB560
DIODE_VOLTS = 60.0        # SB560
OFF_AMPS = 0.01           # A, our choice: the coil counts as off


def set_params(text, values):
    for name, value in values.items():
        text, count = re.subn(r"(?m)^(\.param\b[^;\n]*?\b%s=)(\{[^}]*\}|\S+)" % name,
                              lambda m: m.group(1) + value, text, count=1)
        if count != 1:
            raise ValueError("no .param named " + name)
    return text


def simulate(folder, name, text):
    path = folder / (re.sub(r"\W+", "_", name) + ".cir")
    path.write_text(text)
    subprocess.run([LTSPICE, "-b", str(path)], timeout=50, check=True)
    raw = path.with_suffix(".log").read_bytes()
    log = raw.decode("utf-16-le" if raw[1:2] == b"\0" else "latin-1")
    found = re.findall(r"(?m)^(\w+): .*?(?:=(-?[\d.]+(?:e[-+]?\d+)?)(?: FROM| at)|AT (\S+))", log)
    values = {k: float(a or b) for k, a, b in found}
    for key, decibels in re.findall(r"(?m)^(\w+): .*?=\((-?[\d.]+(?:e[-+]?\d+)?)dB", log):
        values[key] = 10 ** (float(decibels) / 20)
    return values, path.with_suffix(".raw")


def read_raw(path):
    """Return {signal: values} from a transient .raw file."""
    data = path.read_bytes()
    mark = "Binary:\n".encode("utf-16-le")
    start = data.index(mark) + len(mark)
    header = data[:start].decode("utf-16-le")
    names = re.findall(r"(?m)^\t\d+\t(\S+)\t", header)
    points = int(re.search(r"No\. Points:\s*(\d+)", header).group(1))
    record = struct.Struct("<d%df" % (len(names) - 1))
    if len(data) - start != points * record.size:
        raise ValueError("unexpected .raw layout")
    columns = list(zip(*record.iter_unpack(data[start:])))
    columns[0] = [abs(t) for t in columns[0]]
    return {n.lower(): c for n, c in zip(names, columns)}


def expected_current(values):
    """Hand calculation of the settled coil current, to cross-check LTspice."""
    volts, ohms = float(values.get("VSUP", 12)), float(values.get("RCOIL", 12))
    on = float(values["TON"][1:4]) if "NPULSE" in values else 1.0
    return (on * volts - (1 - on) * 0.4) / (ohms + (0.15 if on == 1.0 else 0))  # 0.4 V diode, 0.15 ohm wiring


def plot(raws):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, muted, grid = "#191919", "#666666", "#e7e7e7"
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8, 7), dpi=130)
    for name, label, color in (("no Diode 1", "Without Diode 1", "#f47230"),
                               ("strike, 20 mH", "With Diode 1", "#257de0")):
        data = read_raw(raws[name])
        ms = [t * 1e3 for t in data["time"]]
        top.plot([(t - 55) for t in ms], data["v(drain)"], color=color, lw=2, label=label)
        bottom.plot([(t - 55) for t in ms], data["i(lcoil)"], color=color, lw=2, label=label)
    top.text(1.95, 56, "IRLZ44N breakdown, 55 V minimum", color=muted, ha="right", va="bottom")
    top.axhline(55, color=muted, lw=1, ls="--")
    top.set(xlim=(-0.5, 2), ylim=(0, 70), title="Voltage across the MOSFET at switch-off (V)")
    bottom.set(xlim=(-0.5, 8), ylim=(0, 1.1), title="Current in the solenoid (A)",
               xlabel="Milliseconds after the MOSFET switches off")
    for ax in (top, bottom):
        ax.title.set(color=ink, fontsize=11)
        ax.set_title(ax.get_title(), loc="left", color=ink, fontsize=11)
        ax.set_title("")
        ax.grid(axis="y", color=grid, lw=0.8)
        ax.set_axisbelow(True)
        ax.tick_params(colors=muted, length=0)
        ax.xaxis.label.set_color(muted)
        for side in ax.spines.values():
            side.set_visible(False)
    top.legend(frameon=False, loc="center right", labelcolor=ink)
    fig.text(0.01, 0.005, "Simulated, not measured. Assumes a 20 mH solenoid and 1 uH of wiring, IRLZ44N.",
             color=muted, fontsize=8)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(HERE / "strike.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    if not Path(LTSPICE).exists():
        sys.exit("LTspice not found at " + LTSPICE)
    failures = []

    def check(ok, message):
        if not ok:
            failures.append(message)

    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        shutil.copy(HERE / "parts.lib", folder)
        base = (HERE / "solenoid-driver.cir").read_text()
        jobs = {}
        for fet in FETS:
            text, count = re.subn(r"(?m)^(M1 .* )\w+_FIT$", r"\g<1>%s_FIT" % fet, base)
            if count != 1:
                raise ValueError("MOSFET line not found")
            for name, values in CASES.items():
                jobs[fet + ": " + name] = set_params(text, values)
        jobs["plot"] = set_params(base, dict(DIODE="0"))
        for name in ("models", "capacitance"):
            jobs[name] = (HERE / (name + ".cir")).read_text()
        with ThreadPoolExecutor(4) as pool:
            done = dict(zip(jobs, pool.map(lambda j: simulate(folder, *j), jobs.items())))

        got = dict(done["models"][0], **done["capacitance"][0])
        print("Model checks, simulated against datasheet:")
        pairs = [("SB560 forward V", got["vf"], 0.65)]
        for fet, spec in FETS.items():
            key = fet[4:].lower()
            pairs.append((fet + " on-resistance ohm", got["ron_" + key], spec["ron"]))
            for cap in ("ciss", "coss", "crss"):
                pairs.append(("%s %s pF" % (fet, cap), got[cap + "_" + key] * 1e12, spec[cap]))
        for label, value, target in pairs:
            print("  %-28s %8.4g  %8.4g" % (label, value, target))
            check(abs(value / target - 1) < 0.1, label + " is off its datasheet")

        for fet, spec in FETS.items():
            print("\n%s\n%-28s %6s %7s %7s %7s %7s %8s %6s" % (
                fet, "case", "peak V", "coil A", "FET W", "diode A", "fall ms", "off mJ", "~rev V"))
            for name, values in CASES.items():
                m = done[fet + ": " + name][0]
                label = fet + ", " + name
                if "NPULSE" in values:
                    m["e_fet_off"] = float("nan")  # many switch-offs: judged by FET W instead
                off = 15e-3 if "NPULSE" in values else 55e-3
                if "TOPEN" in values:
                    off = 30e-3
                fall = (m["t_low"] - off) * 1e3 if "t_low" in m else float("nan")
                print("%-28s %6.1f %7.3f %7.4f %7.2f %7.1f %8.4f %6.1f" % (
                    name, m["vd_peak"], m["i_end"], m["p_fet"], m["i_diode"], fall,
                    m["e_fet_off"] * 1e3, m["vr_diode"]))
                breakdown = m["vd_peak"] >= spec["bv"] * 0.99
                if values.get("DIODE") == "0":
                    check(breakdown, label + ": expected breakdown without Diode 1")
                    continue
                if "TOPEN" in values:
                    check(abs(m["i_end"]) < OFF_AMPS, label + ": the coil stayed on")
                else:
                    hand = expected_current(values)
                    check(abs(m["i_end"] / hand - 1) < 0.06,
                          "%s: %.3f A, hand calculation %.3f A" % (label, m["i_end"], hand))
                check(fall == fall, label + ": the coil current never fell")
                if breakdown:
                    print("%-28s ^ reaches breakdown" % "")
                    check(values.get("LWIRE") is not None,
                          label + ": breakdown even with short wiring")
                    if "NPULSE" not in values:
                        check(m["e_fet_off"] < AVALANCHE_LIMIT,
                              label + ": too much avalanche energy")
                check(-GATE_LIMIT < m["vg_min"] and m["vg_max"] < GATE_LIMIT,
                      label + ": gate over its voltage rating")
                check(m["p_fet"] * FET_HEATING < FET_RISE_LIMIT, label + ": MOSFET too hot")
                check(m["i_diode"] < DIODE_AMPS, label + ": diode over its current rating")
                check(m["vr_diode"] < DIODE_VOLTS, label + ": diode over its voltage rating")
        if args.plot:
            plot({"no Diode 1": done["plot"][1],
                  "strike, 20 mH": done["IRLZ44N: strike, 20 mH"][1]})
    for failure in failures:
        print("FAIL:", failure)
    print("%d check(s) failed" % len(failures) if failures else "All checks passed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
