---
id: gaia-dr4-grav-lens-nine-new-quasar-time-delays
name: "Nine Strongly Lensed Quasar Time Delays from Gaia DR4 grav_lens_observation"
short_description: "Nine Gaia DR4 quasar lens time delays (eight newly measured; SDSS J1322+1052 independent), 9/10 pre-cut sign-matched"
claim: "An all-sky Bayesian Damped Random Walk Gaussian process sweep of 220 confirmed strongly lensed quasars in Gaia DR4 grav_lens_observation blindly recovers 20 Raiteri et al. (2026) delays (r = 0.9976, median bias -0.65 d, 17/20 within 1 sigma) and measures 9 delays absent from Raiteri et al. (2026), Galluccio et al. (2026), and Millon et al. (2020) COSMOGRAIL (convention dt = t_B - t_A, positive = A leads B): J1033-8249 (+277.3 +/- 20.0 d; matches Kadlec 2026 Zenodo +281 +/- 19 d), J0907+6224 (+137.9 +/- 16.4 d), J1550+0221 (+161.5 +/- 22.8 d), SDSS J1322+1052 (+136.1 +/- 19.6 d, independent space-based measurement matching A-leads-B lens geometry and opposing Donnan et al. 2021 Table 3's +105.6 +10.0/-11.5 d COSMOGRAIL-convention B-leads-A ground fit), DES J0245-0556 (+70.4 +/- 21.5 d), KiDS J2307-3039 (+64.4 +/- 26.5 d), J0140-1152 (-57.9 +/- 14.2 d), WGA J0146-1133 (+33.5 +/- 8.4 d), and SDSS J1406+6126 (+27.4 +/- 13.9 d). All nine pass 1,000-trial independent-DRW nulls (p <= 0.006), zero-lag exclusion, deseasonalization, and 96-100% jackknife stability. Pre-cut, 9/10 light-curve survivors with a collinear intervening Legacy DR10 FITS deflector (dBIC >= 75, cos(ADB) < -0.8) matched arrival-order sign (one-sided binomial p = 0.0107; J0526-3933 failed sign; r = 0.892 vs SIS H_0 = 70). Follow-up PR #6287 confirms <= 0.14 expected chance matches from 2,936 real cross-quasar pairs and 9/9 recovery under a second model, while flagging J0140-1152, SDSS J1406+6126, and DES J0245-0556 as model-sensitive when DRW hyperparameters float."
claim_type: new discovery
kind: time-delay-cosmography-catalog
uat:
  - "Strong gravitational lensing"
  - "Quasars"
  - "Hubble constant"
  - "Quasar microlensing"
moving: false
hunt: resolve-hubble-tension

discoverer: "@SinatrasC, with Paradigma Discovery Well"
discovered_date: "2026-12-17"

viewer: figure

images:
  figure: "findings/assets/gaia-dr4-grav-lens-nine-new-quasar-time-delays/figure.webp"
  figure_caption: "Gaia DR4 DRW GP time-delay validation: 20-lens benchmark (r = 0.9976), 9-lens SIS cross-check (r = 0.892), 4 showcase curves, and DRW nulls."

identifiers:
  - "J1033-8249"
  - "J0907+6224"
  - "SDSS J1322+1052"
  - "J1550+0221"
  - "WGA J0146-1133"
  - "J0140-1152"
  - "DES J0245-0556"
  - "SDSS J1406+6126"
  - "KiDS J2307-3039"

summary_rows:
  - label: Blind 20-lens benchmark
    value: "r = 0.9976"
    dim: "bias -0.65 d, 17/20 within 1 sigma"
  - label: Gaia DR4 delays
    value: "9 confirmed lenses"
    dim: "8 newly published + SDSS J1322+1052 (indep.)"
  - label: Pre-cut arrival-order sign
    value: "9 / 10 matched"
    dim: "binomial p = 0.0107 (9/9 kept), r = 0.892 vs SIS"
  - label: Highest-precision delay
    value: "+277.3 ± 20.0 d"
    dim: "J1033-8249 (7.2%, matches Kadlec 2026 +281 ± 19 d)"

reproduce:
  command: "python3 findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/reproduce.py"
  files:
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/reproduce.py
      label: Pure-stdlib DRW GP marginal-likelihood and benchmark verification script
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/platinum9_gaia_lc.csv
      label: Binned 66-month Gaia DR4 grav_lens_observation light curves for all 9 measured lenses
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/platinum9_fits_and_sis.csv
      label: Raw Legacy DR10 FITS 2-PSF + Sersic deflector geometry, SIS predictions, and DRW null metrics
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/benchmark20_controls.csv
      label: Blind 20-lens benchmark against Raiteri et al. (2026) Gaia DR4 time delays
    - path: findings/code/gaia-dr4-grav-lens-nine-new-quasar-time-delays/summary.json
      label: Machine-readable summary of benchmark and measured time delays
  repo: null
  data_inputs: "ESA Gaia DR4 grav_lens_component and grav_lens_observation (66-month per-transit photometry), Legacy Surveys DR10/DR9 griz FITS cutouts, Lemon et al. (2023) & SIMBAD confirmed lensed quasar catalogs"

credit:
  observed_by: "ESA Gaia Mission (Data Release 4) & DESI Legacy Imaging Surveys (DR10/DR9)"
  measured_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis; not human peer-reviewed)"
  found_by: "@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent validation; not human peer-reviewed)"

data:
  survey: "Gaia DR4 + Legacy Surveys DR10"
  release: "ESA Gaia DR4 grav_lens_observation & DESI Legacy Imaging Surveys DR10/DR9"
  usage_rules: "Public archival data; cite ESA Gaia DR4 and Legacy Surveys DR10."

known_check:
  date: "2027-01-02"
  sources:
    - "Gaia DR4 Time Delays in Lensed Quasars (Raiteri et al. 2026, arXiv:2612.02659)"
    - "Gaia DR4 GravLens Catalogue (Galluccio et al. 2026, arXiv:2612.05683)"
    - "COSMOGRAIL / TDCOSMO (Millon et al. 2020; Dux et al. 2024)"
    - "Donnan, Horne & Hernandez Santisteban (2021, MNRAS 508, 5449, Table 3)"
    - "Kadlec (2026, Zenodo 10.5281/zenodo.24964774)"
    - "Lemon et al. (2023) & SIMBAD confirmed lensed quasar catalogs"
    - "Prior Skydex resolve-hubble-tension entries and follow-up PR #6287"
  result: "Zero overlap with Raiteri et al. (2026), Galluccio et al. (2026), or Millon et al. (2020) COSMOGRAIL delays. Two prior entries identified post-publication: (1) Donnan et al. (2021, Table 3) reported tau_AB = +105.6 +10.0/-11.5 d (COSMOGRAIL convention t_A - t_B, meaning B leads A, with P_{i,0} = +1.6613 mag confirming identical A/B labels) for SDSS J1322+1052 from Millon et al. (2020)'s noisy ground curve, opposite in sign to our Gaia DR4 A-leads-B result (t_A - t_B = -136.1 +/- 19.6 d); (2) Kadlec (2026-12-08, Zenodo 24964774) listed J1033-8249 at +281 +/- 19 d without methods, consistent with our +277.3 +/- 20.0 d. The remaining seven systems have no prior time-delay measurements."

reported_to: "not yet"
---

## Plain-language summary

When a foreground galaxy splits a quasar's light into two images, brightness variations arrive weeks to months apart, directly constraining $H_0$. Using Gaia DR4's deblended lens transit archive, we benchmarked a Bayesian timer on 20 known lenses and measured nine delays absent from Raiteri et al. (2026), Galluccio et al. (2026), and Millon et al. (2020). One target (`SDSS J1322+1052`) has a prior opposite-sign ground fit in Donnan et al. (2021), making Gaia DR4 an independent space-based measurement with the physically expected arrival order; another (`J1033-8249`) matches a December 2026 Zenodo table. Follow-up testing confirms a low chance-match rate overall while noting three model-sensitive delays.

## Methods

Cross-matching 924 lensed quasars (SIMBAD `LeQ`/`LeI`, Lemon et al. 2023, STRIDES, Raiteri et al. 2026) to `gaiadr4.grav_lens_component` yields 220 variable systems ($\ge 2$ components, $N_{\mathrm{obs}} \ge 18$, $\sigma_G \ge 0.04\,\mathrm{mag}$; `~35,100` transits). After $4\sigma$ clipping and 10-day binning ($0.015\,\mathrm{mag}$ floor), we evaluate the exact Damped Random Walk (DRW) Gaussian process log-Bayes factor $\Delta\ln\mathcal{L}(\Delta t)$ across $[-450, +450]\,\mathrm{d}$ ($\tau = 300\,\mathrm{d}$, $\sigma_{\mathrm{jit}} = 0.02\,\mathrm{mag}$, profiling offset and linear microlensing). Throughout, **$\Delta t = t_B - t_A$** (positive means image A leads B), the negative of COSMOGRAIL's $\tau_{AB} = t_A - t_B$.

Survivors ($\Delta\ln\mathcal{L} \ge 8.0$) must pass: (1) 1,000-trial independent-DRW red-noise null ($p_{1000} \le 0.006$); (2) zero-lag rejection ($\Delta_0 \ge 5.3$); (3) stability under zero microlensing, $\tau \in \{150, 300, 500\}\,\mathrm{d}$, and annual/semi-annual harmonic removal; (4) $\ge 96\%$ leave-one-epoch-out jackknife agreement; and (5) Legacy DR10/DR9 FITS `2-PSF + Sérsic` collinear intervening deflector detection ($\Delta\mathrm{BIC} \ge 75$, $\cos\angle ADB < -0.8$) matching arrival-order sign ($\mathrm{sign}(\Delta t) = \mathrm{sign}(r_A - r_B)$).

## Results

On 20 blind Raiteri et al. (2026) controls ($23$–$411\,\mathrm{d}$), the pipeline reaches $r = 0.9976$, median bias $-0.65\,\mathrm{d}$ ($\mathrm{MAD} = 6.31\,\mathrm{d}$), $17/20$ within $1\sigma$, and $18/20$ within $2\sigma$ (also recovering WFI J2033-4723 at $-39.4 \pm 10.7\,\mathrm{d}$ vs $-36.2\,\mathrm{d}$).

Before the sign cut, **12** uncatalogued systems passed light-curve rules (1)–(4). Two failed deflector geometry (`SDSS J1304+2001`, $\cos\angle ADB = +0.075$; `J0332-6608`, $\Delta\mathrm{BIC} = 70.6$, $\cos\angle ADB = +0.704$). Of the **10** systems with a collinear intervening deflector, **9/10** matched arrival-order sign (one-sided binomial $p = 0.0107$; `J0526-3933` failed sign at $+60.6\,\mathrm{d}$ vs $r_A - r_B = -0.201''$). Across the nine kept doubles (`platinum9_fits_and_sis.csv`), delays correlate with SIS predictions at $r = 0.892$:

| System | $\theta$ ($''$) | $z_s$ ($z_d$) | $\Delta t$ (d, $t_B - t_A$) | $\Delta\ln\mathcal{L}$ | $p_{1000}$ | $\Delta t_{\mathrm{SIS}}$ (d) | Note |
|---|---:|---|---:|---:|---:|---:|---|
| J1033-8249 | 2.34 | 1.69 (0.71~) | +277.3 ± 20.0 | +15.0 | 0.001 | +371 | Matches Kadlec (2026) `+281 ± 19 d` |
| J0907+6224 | 2.48 | 1.86 (0.50~) | +137.9 ± 16.4 | +13.0 | 0.001 | +118 | New |
| J1550+0221 | 2.04 | 2.40 (0.61~) | +161.5 ± 22.8 | +8.5 | 0.004 | +118 | New |
| SDSS J1322+1052 | 1.99 | 1.72 (0.60~) | +136.1 ± 19.6 | +9.9 | 0.001 | +63 | Indep.; opposes Donnan (2021) sign |
| DES J0245-0556 | 1.88 | 1.54 (0.49~) | +70.4 ± 21.5 | +9.6 | 0.004 | +100 | Model-sensitive (`4.1–4.7`) |
| KiDS J2307-3039 | 1.88 | 2.64 (0.46*) | +64.4 ± 26.5 | +9.5 | 0.006 | +45 | New |
| J0140-1152 | 1.46 | 1.81 (0.28*) | -57.9 ± 14.2 | +10.2 | 0.004 | -8 | Weakest / model-sensitive (`3.1–3.2`) |
| WGA J0146-1133 | 1.68 | 1.44 (0.42~) | +33.5 ± 8.4 | +11.0 | 0.002 | +44 | New |
| SDSS J1406+6126 | 2.00 | 2.13 (0.27*) | +27.4 ± 13.9 | +14.0 | 0.001 | +24 | Model-sensitive (`3.1–3.5`) |

## Prior literature, follow-up, and caveats

- **SDSS J1322+1052 vs. Donnan et al. (2021):** Millon et al. (2020, COSMOGRAIL XIX) reported no delay because image B was faint and noisy ($<0.1\,\mathrm{mag}$ variation). Donnan, Horne & Hernández Santisteban (2021, MNRAS 508, 5449, Table 3) later fitted those ground curves with PyROA, reporting $\tau_{AB} = +105.6^{+10.0}_{-11.5}\,\mathrm{d}$ and $P_{i,0} = +1.6613\,\mathrm{mag}$ (confirming identical labels: bright SE A, faint NW B, matching Gaia $m_B - m_A = +1.73\,\mathrm{mag}$). Because Donnan et al. (§4.1) negate $\tau_2$ to match COSMOGRAIL's $\tau_{AB} = t_A - t_B$, their $+105.6\,\mathrm{d}$ means **B leads A** — opposing both our Gaia DR4 result ($t_A - t_B = -136.1 \pm 19.6\,\mathrm{d}$, A leads B; reproduced at $+132 \pm 14\,\mathrm{d}$, $\Delta\ln\mathcal{L}_0 = 18$ in PR #6287) and lens geometry ($r_A = 1.29'' > r_B = 0.76''$). We present `SDSS J1322+1052` as an independent space-based measurement opposing Donnan's sign, not a first-ever entry.
- **J1033-8249:** Kadlec (2026-12-08, Zenodo `10.5281/zenodo.24964774`) listed `+281 ± 19 d` without methods, corroborating `+277.3 ± 20.0 d`.
- **Follow-up PR #6287 (`test-with-4000-random-pairs`):** Owen Colegrove (`@emrgnt-cmplxty`) tested our six rules on 2,936 real cross-quasar pairs, finding 8 passes (`4/2,974` in a second implementation; $\le 0.14$ expected chance matches, 95% CI `0.02–0.35`, up to `0.36`), and recovered all 9/9 within `25 d` under a floating-DRW model. With free DRW parameters, six delays stay strong ($\Delta\ln\mathcal{L}_0 \ge 5.7$), while three drop below $\Delta_0 = 5.3$ and are model-sensitive: `J0140-1152` (weakest, `3.1–3.2`; `7/1,000` in 5,000-trial nulls; SIS `-8 d`), `SDSS J1406+6126` (`3.1–3.5`), and `DES J0245-0556` (`4.1–4.7`).

## Next steps

Spectroscopic $z_d$ and $\sigma_v$ for the six color-estimated deflectors (`~`), HST/AO astrometry (`J0140-1152`, `SDSS J1322+1052`), and Rubin/ZTF monitoring are needed for $<3\%$ $H_0$ precision and to resolve the three model-sensitive systems.
