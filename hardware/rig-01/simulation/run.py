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
WORST = dict(VSUP="12.36", VDRV="4.75", RCOIL="11")  # high adapter, weak gate, low coil
CASES = {
    "strike, 5 mH": dict(LCOIL="5m"),
    "strike, 20 mH": {},
    "strike, 100 mH": dict(LCOIL="100m"),
    "strike, worst case": dict(WORST),
    "strike, worst + 5 uH wiring": dict(WORST, LWIRE="5u"),
    "hold": dict(HOLD),
    "strike, no Diode 1": dict(DIODE="0"),
    "strike, no Diode 1, 100 mH": dict(DIODE="0", LCOIL="100m"),
    "hold, no Diode 1": dict(HOLD, DIODE="0"),
}

VDS_LIMIT = 55.0      # IRLZ44N, the lower-rated of the two allowed MOSFETs
FET_HEATING = 62.0    # C per W without a heatsink, IRLZ44 datasheet
FET_RISE_LIMIT = 40.0  # C, our own margin
DIODE_LIMIT = 5.0     # A, SB560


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
    return {k: float(a or b) for k, a, b in found}, path.with_suffix(".raw")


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
    on = 0.3 if "NPULSE" in values else 1.0
    return (on * volts - (1 - on) * 0.4) / (ohms + (0.15 if on == 1.0 else 0))


def plot(raws):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ink, muted, grid = "#191919", "#666666", "#e7e7e7"
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8, 7), dpi=130)
    for name, label, color in (("strike, no Diode 1", "Without Diode 1", "#f47230"),
                               ("strike, 20 mH", "With Diode 1", "#257de0")):
        data = read_raw(raws[name])
        ms = [t * 1e3 for t in data["time"]]
        top.plot([(t - 55) for t in ms], data["v(drain)"], color=color, lw=2, label=label)
        bottom.plot([(t - 55) for t in ms], data["i(lcoil)"], color=color, lw=2, label=label)
    top.axhline(VDS_LIMIT, color=muted, lw=1, ls="--")
    top.text(1.95, VDS_LIMIT - 1, "IRLZ44N limit, 55 V", color=muted, ha="right", va="top")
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
    fig.text(0.01, 0.005, "Simulated, not measured. Assumes a 20 mH solenoid and 1 uH of wiring.",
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
        jobs = {name: set_params(base, values) for name, values in CASES.items()}
        jobs["models"] = (HERE / "models.cir").read_text()
        with ThreadPoolExecutor(4) as pool:
            done = dict(zip(jobs, pool.map(lambda j: simulate(folder, *j), jobs.items())))

        models = done["models"][0]
        print("Models: MOSFET %.4f ohm (datasheet max 0.028), diode %.3f V (max 0.65)"
              % (models["ron"], models["vf"]))
        check(abs(models["ron"] / 0.028 - 1) < 0.1, "MOSFET model is off its datasheet")
        check(abs(models["vf"] / 0.65 - 1) < 0.1, "diode model is off its datasheet")

        print("%-29s %8s %8s %8s %8s %9s %9s" % (
            "case", "peak V", "coil A", "FET W", "diode A", "fall ms", "FET mJ"))
        for name, values in CASES.items():
            m = done[name][0]
            off = 15e-3 if "NPULSE" in values else 55e-3
            fall = (m["t_low"] - off) * 1e3 if "t_low" in m else float("nan")
            print("%-29s %8.1f %8.3f %8.4f %8.2f %9.1f %9.2f" % (
                name, m["vd_peak"], m["i_end"], m["p_fet"], m["i_diode"], fall,
                m["e_fet_off"] * 1e3))
            if values.get("DIODE") == "0":
                check(m["vd_peak"] > VDS_LIMIT, name + ": expected an over-voltage")
                continue
            hand = expected_current(values)
            check(abs(m["i_end"] / hand - 1) < 0.06,
                  "%s: %.3f A, hand calculation %.3f A" % (name, m["i_end"], hand))
            check(m["vd_peak"] < VDS_LIMIT, name + ": MOSFET over its voltage rating")
            check(m["p_fet"] * FET_HEATING < FET_RISE_LIMIT, name + ": MOSFET too hot")
            check(m["i_diode"] < DIODE_LIMIT, name + ": diode over its current rating")
        if args.plot:
            plot({name: done[name][1] for name in CASES})
    for failure in failures:
        print("FAIL:", failure)
    print("%d check(s) failed" % len(failures) if failures else "All checks passed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
