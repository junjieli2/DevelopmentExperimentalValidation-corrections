# Corrections

"Article" is the published text and its Supporting Information (SI). Experiments are numbered as in
the article. Parameters were fitted again and the results recomputed on 23 December 2026.

## 1. Causes

### 1.1 Consumption of the solute

**Article.** The population balance was solved first, with the supersaturation of the start of the
step. The consumption `S_C = -rho_c k_v (B0 L0^3 + 3 sum w_i G(L_i) L_i^2)` was then evaluated from the
moments at the end of the step, limited to 90 % of `C/dt`, and applied in a separate equation for C.

- The mass taken from the solution was not exactly the mass gained by the crystals.
- The limit compared consumption with all the solute, not with the solute above saturation, so a
  long step could carry the solution below saturation.

**Now.** Growth, nucleation and dissolution conserve, in every cell,

    M = C + rho_c k_v m3

and the solute follows at every stage of the integration as `C = M - rho_c k_v m3`
(`soluteExchange` in OpenQBMM). The supersaturation is updated at every stage, growth ends at
saturation whatever the step, and no limit is needed. Aggregation does not change m3. The source
term printed in the article is the same physics, and remains valid as a differential equation.

The relative error of the mass balance over a run was up to 1.4e-4 in the archived simulations of the
eight experiments, and is below 1e-11 in the cases of this repository.

### 1.2 Solubility of K2SO4

With T in K and C* in g per kg of water:

| | C*(T) |
|---|---|
| Printed in the article (correct, Krumgalz 2018) | -688.306 + 3.5900 T - 0.0029415 T² |
| Used in the simulations of the article (wrong) | -249.369 + 0.3761 T **+** 0.0029415 T² |
| Now | -688.302247 + 3.59000071 T - 0.00294146913 T² |

Before the seeds of experiment 2 (307.24 K, C = 151.623) the relative supersaturation is 0.107; the
simulations used 0.054.

### 1.3 Basis of the concentration

The measurements and the solubility are in g per kg of water, and were used as kg per m³. Now
`C = rho c/(1000 + c)`, with the density of the solution rho = 1085 kg/m³. The supersaturation is still
that of the mass of solute per mass of water. The volume of the crystals is neglected.

### 1.4 Initial concentration

The simulations now start from the highest smoothed concentration measured before the crystals are
seen, and not from the first record.

### 1.5 Which correction matters

Experiments 1 and 2 were run with the parameters and initial concentrations of the article and the
corrected solver, with either solubility (the seeds are those of the cases here). Difference from the archived simulations of the article, as
root mean square from the first images on (relative for d32, over the maximum for the number):

| Solubility | d32, Exp. 1 | d32, Exp. 2 | Number, Exp. 1 | Number, Exp. 2 |
|---|---|---|---|---|
| that of the article's simulations | 4.1 % | 3.0 % | 0.028 | 0.015 |
| corrected | 64 % | 7.8 % | 0.303 | 0.251 |

The first row is the effect of 1.1 and 1.3 together, the second adds 1.2. The solubility therefore
dominates; the new exchange makes the balance exact and changes these two runs by a few percent.

## 2. Kinetic parameters (SI Table S7, "enhanced Ilievski")

| Parameter | Article | Corrected |
|---|---|---|
| Cg [m/s] | 8.3491e-6 | 3.0237e-5 |
| g | 1.3346 | 2.1813 |
| kb [1/(m³ s)] | 1.3740e9 | 6.6104e9 |
| b | 3.8125 | 5.4393 |
| Lc [m] | 1.5316e-3 | 4.7475e-3 |
| q_size | 3.1008 | 2.5972 |
| alpha [m] | 0.1558 | 0.1390 |
| psi0 | 4.3699e-4 | 2.6754e-4 |
| C_I [kg^-3/2 m^15/4 s^3/4] | 1.5272e-18 | 2.5792e-19 |

They were fitted to experiments 3 to 8 and one more that is not in the article (0.5 K/min, 350 rpm,
seeded). The fit used NSGA-III (96 individuals, 61 generations with the initial one, seeds 11, 29 and
47), then CMA-ES from the compromise of seed 47 (60 iterations of 18), within the same bounds.
Experiments 1 and 2 were held out.

The exponents g and b are close to their upper bounds, 2.2 and 5.5. The set describes these
experiments with this model; it is not a measurement of the separate mechanisms.

## 3. Values replaced in the article

| Place | Article | Corrected |
|---|---|---|
| Abstract, conclusions: scores of Exp. 1 / Exp. 2 | 0.507 / 0.389 | 0.711 / 0.338 |
| Methods: generations of the enhanced campaign | 40 | 61 |
| Methods: time step of the well-mixed cases (fit) | 1 s | 2 s (the cases here use 1 s) |
| Peak heat release, Exp. 1 | 1.268 W at 4569 s | 0.883 W at 3980 s |
| Peak heat release, Exp. 2 | 0.726 W at 3764 s | 0.629 W at 3414 s |
| Temperature scale of that heat, Exp. 1 / Exp. 2 | 0.079 / 0.045 K | 0.055 / 0.039 K |
| Shift of the solubility at that scale | 0.08–0.14 g/L | 0.07–0.10 g/L |
| Individuals per generation / pooled | 100 / 300 | 96 / 288 |
| Nondominated solutions, first / last generation | 18 / 167 | 90 / 223 |
| Largest normalized f_M0, f_d32, f_CSD | 4.29, 1.72, 3.16 | 1.00, 1.27, 1.08 |
| Best weighted distance, first / last generation | 0.421 / 0.169 | 0.171 / 0.094 |
| Median distance, first / last generation | 0.963 / 0.267 | 0.310 / 0.214 |
| Lower bound of f_M0, first / last | 0.476 / 0.443 | 0.684 / 0.602 |
| Lower bound of f_d32, first / last | 1.028 / 0.631 | 0.809 / 0.797 |
| Lower bound of f_CSD, first / last | 0.213 / 0.192 | 0.147 / 0.146 |
| Range of the d32 RMSE, Exp. 3–7 | 51.91–114.86 µm | 66.25–205.05 µm |
| Range of the normalized M0 RMSE, Exp. 3–7 | 0.0525–0.2416 | 0.1361–0.2374 |
| Pooled d32 RMSE, calibration / validation | 84.82 / 69.32 µm | 145.08 / 70.09 µm |
| Pooled normalized M0 RMSE, calibration / validation | 0.1503 / 0.1080 | 0.1788 / 0.2013 |
| Within ±25 %, calibration (d32 / M0) | 90.0 % / 76.7 % | 78.3 % / 73.3 % |
| Within ±25 %, validation (d32 / M0) | 87.5 % / 87.5 % | 79.2 % / 87.5 % |

The agreement is lower than reported for most of these measures. The score of experiment 2 improves
and that of experiment 1 gets worse.

Figures 8 to 13 are replaced by those in `figures/`.

## 4. Values replaced in the Supporting Information

**Table S4**, initial concentration (now g per kg of water) and supersaturation:

| Exp. | C0, article | sigma0, article | C0, corrected | sigma0, corrected |
|---|---|---|---|---|
| 1 | 146.3594 | -0.05630 | 151.0216 | -0.02624 |
| 2 | 151.6230 | -0.02882 | 152.8844 | -0.02074 |
| 3 | 149.4187 | -0.04294 | 151.0328 | -0.03260 |
| 4 | 149.2400 | -0.04409 | 152.0113 | -0.02633 |
| 5 | 147.6985 | -0.04234 | 150.9005 | -0.02158 |
| 6 | 155.1703 | -0.00610 | 156.1495 | 0.00017 |
| 7 | 154.2085 | -0.01226 | 156.7333 | 0.00391 |
| 8 | 148.4072 | -0.04942 | 150.9320 | -0.03325 |

**Table S5**, seeds. M0 in 1/m³; the other moments are `M_k = M0 L^k` with L = 250 µm:

| Exp. | M0, article | M0, corrected |
|---|---|---|
| 2 | 3.4758e7 | 3.2984e7 |
| 6 | 3.5571e7 | 3.3593e7 |
| 7 | 3.5351e7 | 3.3701e7 |
| 8 | 3.4021e7 | 3.2618e7 |

**Table S8**, residuals of the enhanced screening:

| Exp. | | f_M0 | f_d32 | f_CSD | Score |
|---|---|---|---|---|---|
| 1 | article | 0.625 | 0.473 | 0.121 | 0.507 |
| 1 | corrected | 0.913 | 0.577 | 0.258 | 0.711 |
| 2 | article | 0.405 | 0.446 | 0.195 | 0.389 |
| 2 | corrected | 0.438 | 0.249 | 0.174 | 0.338 |

**Table S9**, bounds of the enhanced search that changed:

| Parameter | Article | Corrected |
|---|---|---|
| log10 Cg | [-5.5, -4.3] | [-5.8, -4.3] |
| g | [1, 1.8] | [1, 2.2] |
| log10 kb | [7.5, 10.2] | [7, 10.5] |
| b | [2.3, 4.6] | [2.3, 5.5] |
| log10 Lc | [-4, -2.8] | [-4, -2] |
| q_size | [1, 3.5] | [1, 5] |
| log10 C_I | [-19.5, -17.2] | [-19.5, -17] |

**Onset threshold of 25 / 50 / 100 crystals**, scores:

| Exp. | Article | Corrected |
|---|---|---|
| 1 | 0.351 / 0.507 / 0.499 | 0.934 / 0.711 / 0.625 |
| 2 | 0.387 / 0.389 / 0.382 | 0.351 / 0.338 / 0.271 |

**Supersaturation measured** at the addition of the seeds: about 0.12, not 0.05; peaks of the unseeded
experiments 0.11–0.18, not 0.12–0.20. The conclusion on Ostwald ripening does not change.

Figure S1 and Figure S5(C) are replaced by those in `figures/`.

## 5. Not recomputed

- **The preliminary screening of Hounslow against Ilievski** (Figure 7, the two preliminary columns
  of Table S7, the preliminary rows of Table S8, Figure S5(B)) still rests on the wrong solubility. The
  choice of Ilievski has not been tested again with the corrected solver.
- **The Taylor–Couette benchmark** (Figure 6) was run with the earlier solver. The solubility of
  L-lysine in the article fits a table in g per 100 mL of water and was used as kg per m³ of solution.
  OpenQBMM now converts it; the benchmark has not been repeated.
- **The Linnikov kernel** is given in the SI with A = 2.386e-12 m³/s. Its own derivation gives
  2 V K1D3 = 4.772e-12 m³/s, which is the correct factor. This kernel was not used in any fit.
