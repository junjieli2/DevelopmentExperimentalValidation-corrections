# Corrections to the K2SO4 simulations of AIChE Journal (2026) e70777

This repository holds the changes made after publication to

> J. Li, S. Qiu, B. Kong, *Development and experimental validation of CFD–PBM simulation
> for cooling crystallization using quadrature-based moment methods*, AIChE Journal (2026)
> e70777. https://doi.org/10.1002/aic.70777

and the eight potassium sulfate experiments of the article as cases of the corrected solver.

- [CORRECTIONS.md](CORRECTIONS.md): what was wrong, what changed, and every value of the
  article and its Supporting Information that is replaced.
- `cases/experiment1` to `experiment8`: OpenFOAM cases with the measurements, numbered as in the article.
- `figures/`: Figures 8–13, S1 and S5, drawn again.
- `results/`: the output of `scripts/compare.py` for the eight cases.

## In short

1. **Solute consumption.** The solute is no longer consumed by a separate, limited source term.
   Crystals and solution exchange mass inside the integration of the population balance, so that
   `C + rho_c k_v m3` stays constant in every cell.
2. **Solubility.** The simulations used the wrong sign for the quadratic term of the solubility of
   K2SO4. The equation printed in the article is right. This has the larger effect on the results.
3. **Basis of the concentration.** Grams per kilogram of water are converted to mass per volume of
   solution, where before they were taken as equal.
4. **Kinetic parameters.** They were fitted again with the three corrections. Those of Table S7
   ("enhanced Ilievski") must not be used with the corrected solver.

## Running the cases

The cases need OpenFOAM v2606 and [OpenQBMM](https://github.com/OpenQBMM/OpenQBMM), branch
`development-openfoam.com`, at commit `33be8d9a` or later. The comparison needs Python with numpy
and matplotlib.

```sh
cases/Allrun            # all eight, about a minute
cases/Allrun 1 2        # or some of them
python3 scripts/compare.py
```

Each vessel is one cell at the measured temperature. In the seeded cases `Allrun` stops at the time
of the seeds, adds them with `setExprFields`, and goes on. `experiment.json` gives the conditions.

Root mean square differences from the measurements (`results/summary.csv`):

| Exp. | Cooling [K/min] | rpm | Seeds | In the refit | C [kg/m³] | d32 [µm] | Number / max |
|---|---|---|---|---|---|---|---|
| 1 | 0.30 | 250 | no | no | 3.55 | 92.4 | 0.262 |
| 2 | 0.30 | 350 | yes | no | 1.53 | 35.6 | 0.112 |
| 3 | 0.05 | 250 | no | yes | 3.61 | 205.0 | 0.136 |
| 4 | 0.10 | 250 | no | yes | 3.29 | 96.0 | 0.142 |
| 5 | 0.30 | 250 | no | yes | 2.89 | 66.2 | 0.237 |
| 6 | 0.10 | 250 | yes | yes | 1.82 | 117.5 | 0.154 |
| 7 | 0.10 | 350 | yes | yes | 1.45 | 189.2 | 0.203 |
| 8 | 0.30 | 250 | yes | yes | 1.27 | 52.4 | 0.108 |

C is compared from the first image with 50 crystals on. Size and number are those of the crystals
the camera would see. Experiment 5 repeats the nominal conditions of experiment 1.

![The eight experiments](results/experiments.png)

Experiments 1 and 2 are also tutorials of OpenQBMM, in
`tutorials/crystallizationFoam/batchCooling` ([pull request 246](https://github.com/OpenQBMM/OpenQBMM/pull/246)).

## Acknowledgement

We warmly thank **Alberto Passalacqua**, principal investigator and main developer of OpenQBMM, for his contribution to these
corrections. While reviewing and merging our crystallization code he

- found that the limit on solute consumption acted on all the solute, not on the part above
  saturation, and replaced it with the conservative exchange used here
  ([f85570ba](https://github.com/OpenQBMM/OpenQBMM/commit/f85570ba),
  [a2aa6650](https://github.com/OpenQBMM/OpenQBMM/commit/a2aa6650));
- identified the basis of the solubility data and added the conversion with the density of the
  solution ([c16d6873](https://github.com/OpenQBMM/OpenQBMM/commit/c16d6873));
- recomputed experiments 1 and 2 independently and found that our curves needed a supersaturation
  lower by about 0.05, which led us to the wrong sign in the solubility;
- corrected further errors in the crystallization models and solver.

The discussion is public, in OpenQBMM pull requests
[244](https://github.com/OpenQBMM/OpenQBMM/pull/244),
[245](https://github.com/OpenQBMM/OpenQBMM/pull/245) and
[246](https://github.com/OpenQBMM/OpenQBMM/pull/246).
Any error that remains in this repository is ours.

## License

GPL-3.0-or-later, as OpenQBMM, from whose tutorials the cases derive: see [COPYING](COPYING).
Please cite the article, and this repository for the corrected values.
