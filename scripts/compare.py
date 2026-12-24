#!/usr/bin/env python3
"""Compare the cases that have run with the measurements.

    python3 scripts/compare.py [output directory, default results]

Reads postProcessing/probes of cases/experiment*, and writes summary.csv and
experiments.png. Needs numpy and matplotlib.

A small crystal covers few pixels of an image and may not be found in it. The
size and the number compared with the images are therefore those of the
crystals the camera would see: every node of the quadrature, of length L, is
weighed by the probability of detection P(L) = 1/(1 + (L50/L)^(1/s)), with
L50 = 45 um and s = 0.56 (Supporting Information of the article). The number
is over its largest value from the first image with 50 crystals on.
"""
import csv
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
L50, S_DET = 45e-6, 0.56
CRYSTAL_MASS = 2666.0*math.pi/6     # rhoCrystal*k_v [kg/m^3]


def probe(case, field):
    """Times and values at the probe; a run that goes on from another
    replaces what the first wrote from its start on"""
    data = np.empty((0, 2))
    for d in sorted((case/"postProcessing/probes").iterdir(), key=lambda p: float(p.name)):
        new = np.loadtxt(d/field, comments="#", ndmin=2)
        data = np.vstack([data[data[:, 0] <= float(d.name)], new])
    return data[:, 0], data[:, 1]


def computed(case):
    t, C = probe(case, "C")
    seen = np.zeros((4, t.size))
    for i in range(3):
        w = probe(case, f"weight.node{i}.populationBalance")[1]
        L = np.maximum(probe(case, f"abscissa0.node{i}.populationBalance")[1], 1e-12)
        P = 1/(1 + (L50/L)**(1/S_DET))
        seen += np.array([P*w*L**k for k in range(4)])
    m = [probe(case, f"moment.{k}.populationBalance")[1] for k in range(4)]
    d32 = np.divide(1e6*seen[3], seen[2], out=np.full(t.size, np.nan), where=seen[2] > 0)
    return t, C, d32, seen[0], m[3]


def rms(x):
    return float(np.sqrt(np.mean(np.square(x))))


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"results"
    cases = [c for c in sorted((ROOT/"cases").glob("experiment*")) if (c/"postProcessing/probes").is_dir()]
    if not cases:
        sys.exit("No case has run: see README.md")
    out.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(len(cases), 3, figsize=(11, 2.3*len(cases)), squeeze=False, layout="constrained")
    rows = []
    for ax, case in zip(axes, cases):
        e = json.loads((case/"experiment.json").read_text())
        t, C, d32, n, m3 = computed(case)
        if t[-1] < e["end_time_s"] - 1:
            sys.exit(f"{case.name} stopped at {t[-1]:g} s, before {e['end_time_s']} s")
        n = n/n[t >= e["images_start_s"]].max()
        sol = np.loadtxt(case/"validation/validationData/solution.dat", comments="#")
        img = np.loadtxt(case/"validation/validationData/crystals.dat", comments="#")
        at = lambda y, x: np.interp(x, t, y)

        # Solute and crystals together; the seeds are added on the way
        mass = C + CRYSTAL_MASS*m3
        gain = mass[-1] - mass[0] - (e["seed_mass_kg_per_m3"] or 0)

        s = sol[sol[:, 0] >= e["images_start_s"]]
        rows.append({
            "experiment": e["experiment"],
            "used_in_refit": "yes" if e["used_in_refit"] else "no",
            "rms_C_kg_per_m3": f"{rms(at(C, s[:, 0]) - s[:, 4]):.2f}",
            "rms_d32_um": f"{rms(at(d32, img[:, 0]) - img[:, 1]):.2f}",
            "rms_normalized_number": f"{rms(at(n, img[:, 0]) - img[:, 3]):.4f}",
            "relative_mass_error": f"{abs(gain)/mass[0]:.1e}",
        })

        kind = "seeded" if e["seeded"] else "unseeded"
        role = "refit" if e["used_in_refit"] else "held out"
        ax[0].set_title(f"Exp. {e['experiment']}: {e['cooling_rate_K_per_min']:g} K/min, "
                        f"{e['stirring_rpm']} rpm, {kind} ({role})", loc="left", fontsize=9)
        i = t > max(e["images_start_s"], e["seed_time_s"] or 0)
        for a, x, y, ye, yc, mask, label in (
            (ax[0], sol[::10, 0], sol[::10, 4], None, C, t >= 0, "C [kg/m$^3$]"),
            (ax[1], img[:, 0], img[:, 1], img[:, 2], d32, i, "$d_{32}$ [µm]"),
            (ax[2], img[:, 0], img[:, 3], img[:, 4], n, i, "Number / max"),
        ):
            a.errorbar(x/60, y, ye, fmt="o", ms=3, lw=0.8, color="0.45", label="Measured")
            a.plot(t[mask]/60, yc[mask], color="#c0392b", lw=1.6, label="Computed")
            a.set_ylabel(label)
            a.spines[["top", "right"]].set_visible(False)
        ax[1].set_ylim(0)
        ax[2].set_ylim(0)
    axes[0, 0].legend(frameon=False, fontsize=8, loc="lower left")
    for a in axes[-1]:
        a.set_xlabel("Time [min]")
    fig.savefig(out/"experiments.png", dpi=150)

    with open(out/"summary.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print((out/"summary.csv").read_text(), end="")


if __name__ == "__main__":
    main()
