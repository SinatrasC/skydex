---
id: tic-233005602-eclipse-timing
name: A 199-day timing signal in the eclipses of NSVS 1070798
short_description: Both eclipses shift in time near the period of a Gaia orbit, suggesting a third star.
subtitle: TIC 233005602 · 41 TESS sectors · Gaia DR4 1647117282252534784
topic: stars
uat:
- Eclipsing binary stars
- Trinary stars
- Contact binary stars
kind: compact-hierarchical-triple-candidate
claim: The timing of the known eclipsing binary is consistent with its participation in the 199-day orbit published by Gaia DR4. The association remains provisional.
claim_type: candidate
status: candidate
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/tic-233005602-eclipse-timing/figure.webp
  cutout: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: []
  figure_caption: Both eclipses shift in time near the period of a Gaia orbit, suggesting a third star.
coords:
  ra_deg: 242.39636740421517
  dec_deg: 70.32595000638935
  epoch_mjd: 57936.375
identifiers:
- TIC 233005602
- Gaia DR4 1647117282252534784
- NSVS 1070798
- TYC 4422-1345-1
- 2MASS J16093517+7019329
summary_rows:
- label: Eclipsing pair
  value: 0.35992970 days
  dim: 3,827 individual timings and 163 paired timing blocks
- label: Candidate outer orbit
  value: 198.55 days
  dim: Gaia-constrained fit with a 48.7-second projected light-travel scale
- label: Pixel localization
  value: 0.014 to 0.145 pixels
  dim: Both eclipses in sectors 24, 25 and 26
reproduce:
  command: python3 -I findings/code/tic-233005602-eclipse-timing/reproduce.py
  files:
  - path: findings/code/tic-233005602-eclipse-timing/reproduce.py
    label: Offline orbit fit and data checks
  - path: findings/code/tic-233005602-eclipse-timing/data/manifest.json
    label: Data integrity manifest
  - path: findings/code/tic-233005602-eclipse-timing/data/survey.json
    label: Selection counts and cross-checks
  - path: findings/code/tic-233005602-eclipse-timing/data/screen.csv
    label: Wide scan by target
  - path: findings/code/tic-233005602-eclipse-timing/data/holdouts.csv
    label: Excluded and ambiguous systems
  - path: findings/code/tic-233005602-eclipse-timing/data/products.csv
    label: TESS light curve identifiers and receipts
  - path: findings/code/tic-233005602-eclipse-timing/data/eclipses.csv
    label: Individual eclipse times and depths
  - path: findings/code/tic-233005602-eclipse-timing/data/depths.csv
    label: Sector medians of resolved eclipses
  - path: findings/code/tic-233005602-eclipse-timing/data/paired.csv
    label: Paired timing blocks used for the fit
  - path: findings/code/tic-233005602-eclipse-timing/data/series.csv
    label: Detrended sector timings and predictions
  - path: findings/code/tic-233005602-eclipse-timing/data/profile.csv
    label: Inner phase profile and sector spread
  - path: findings/code/tic-233005602-eclipse-timing/data/gaia.json
    label: Gaia astrometry and radial velocities
  - path: findings/code/tic-233005602-eclipse-timing/data/orbit.json
    label: Model parameters and sensitivity tests
  - path: findings/code/tic-233005602-eclipse-timing/data/jackknife.csv
    label: Fits omitting one sector at a time
  - path: findings/code/tic-233005602-eclipse-timing/data/sensitivity.json
    label: Unconstrained period search and phase tests
  - path: findings/code/tic-233005602-eclipse-timing/data/neighbors.csv
    label: Gaia sources near the binary
  - path: findings/code/tic-233005602-eclipse-timing/data/pixels.csv
    label: Six median difference images
  - path: findings/code/tic-233005602-eclipse-timing/data/centroids.csv
    label: Pixel offsets and target pixel file receipts
  - path: findings/code/tic-233005602-eclipse-timing/data/sed.csv
    label: Eight-band flux model in magnitudes
  - path: findings/code/tic-233005602-eclipse-timing/data/rvs.csv
    label: Gaia epoch velocities
  - path: findings/code/tic-233005602-eclipse-timing/data/prior_art.json
    label: Literature and catalogue audit
known_check:
  date: '2026-12-31'
  sources:
  - Gaia DR4 non-single-star and radial-velocity solutions
  - SIMBAD, VSX, GAMS, VizieR contact binaries and multiple-star catalogues
  - Skydex index, changing-eclipse sample and compact-triple entries
  - Roberts 2026 data releases, arXiv and indexed literature
  - Live SIMBAD, NED, VizieR (Czavalinga+2023, Prsa+2022, Rappaport+2022/2023/2024, Mitnyan+2024, MSC), and full-text arXiv HTML checks (Borkovits/Rappaport+2024-2026)
  result: The binary and Gaia orbit are known. No earlier timing association was located in the checked material. The Gaia identifier occurs in a Roberts input file. Direct OpenAlex queries were rate-limited and supplement coverage is incomplete. Live check confirms TYC 4422-1345-1 has only 1 SIMBAD reference (Ding+2024 contact-binary catalog) and 0 prior triple or ETV/LTTE reports across VizieR/VSX and Borkovits/Rappaport+2022-2026.
reported_to: not yet
credit:
  observed_by: NASA TESS (MAST), ESA Gaia (DR4), 2MASS, AllWISE, and NSVS
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: TESS, Gaia, 2MASS, AllWISE, NSVS
  release: TESS SPOC/QLP light curves & TPFs (Sectors 14-86), Gaia DR4 NSS & epoch RVs, 2MASS, AllWISE
  usage_rules: Public mission archive data and derived eclipse-timing diagnostics. Retain NASA/MAST and ESA/Gaia acknowledgements.
---

NSVS 1070798 fades twice every 8.64 hours. If that pair travels around a third star, light takes a little longer to reach us during one part of the outer orbit. Both eclipses should then arrive late together. That pattern appears in the TESS data.

## What the eclipse times show

Across 41 sectors from 2019 through 2024, the primary and secondary timing shifts have a correlation of 0.90 after removing a smooth trend from each. Four sectors have unusually large residuals. Omitting them leaves a correlation of 0.76. Opposite shifts from rotation of the inner orbit's line of apsides would struggle to explain this common signal.

A search without Gaia period constraints peaks at 199.72 days for the mean timing and 199.51 days for the primary eclipse. **The secondary alone favors 31.47 days.** Changing surface brightness, sampling and extraction effects remain possible sources of timing errors.

## What Gaia adds

[Gaia DR4](https://gaia.aip.de/metadata/gaiadr4/nss_two_body_orbit/) gives the light centre an orbit of 198.78 ± 0.63 days. Fitting the timings with Gaia constraints gives 198.55 days, eccentricity 0.383 and a projected orbital radius of 0.0976 astronomical units. The median absolute timing residual falls from 29.5 to 11.1 seconds. The [leading dynamical correction](https://arxiv.org/abs/1412.5759) assumes a circular inner orbit and coplanarity. Its predicted 4.2-second peak-to-peak signal is too small to isolate here.

Assuming a combined inner mass of 1.6 solar masses gives a minimum third-star mass of 0.218 solar masses, or 0.308 at Gaia's inclination. The inner mass is uncertain. Light from a third star would also move the measured light centre relative to the pair's centre of mass.

## Which star fades

Six difference images from three TESS sectors place both eclipses within 0.146 pixels of the Gaia position. The nearest catalogued neighbor is 28.15 arcseconds away and 7.16 magnitudes fainter. A closer unresolved blend remains possible.

The [contact binary](https://cdsarc.cds.unistra.fr/viz-bin/ReadMe/J/AJ/167/192?format=html) and the Gaia orbit were already catalogued. [Roberts](https://doi.org/10.5281/zenodo.25149326) used the same general timing test. This Gaia identifier appears in a supporting input table but was absent from the 1,839 tested systems. The proposed link between the two clocks remains a candidate. Independent eclipse times and velocities that separate the binary components would test it.

## Corrections

- 2026-12-31: Initial submission.
