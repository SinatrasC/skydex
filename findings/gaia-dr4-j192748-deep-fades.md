---
id: gaia-dr4-j192748-deep-fades
name: Deep optical fades of J192748+143958
short_description: A star fades deeply in visible light while its infrared glow barely changes.
claim: Gaia and ZTF show recurrent fading of an infrared-bright source without a secure common period or chemical classification.
claim_type: candidate
kind: variable star
uat:
- R Coronae Borealis variable stars
- Variable stars
- Circumstellar dust
topic: stars
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/gaia-dr4-j192748-deep-fades/figure.webp
  figure_caption: Gaia, ZTF and NEOWISE photometry, color changes, two-temperature fit and mean Gaia spectrum. Shading marks the deep fade.
coords:
  ra_deg: 291.95003447376024
  dec_deg: 14.66633302335838
  epoch_mjd: null
identifiers:
- Gaia DR4 4319770358488364032
- Gaia DR3 4319770358488364032
- AllWISE J192748.00+143958.9
- 2MASS J19274799+1439590
summary_rows:
- label: Gaia G span
  value: 2.897 mag
- label: W1 central 90% span
  value: 0.258 mag
- label: W2 central 90% span
  value: 0.299 mag
reproduce:
  command: python3 -I findings/code/gaia-dr4-j192748-deep-fades/reproduce.py
  files:
  - path: findings/code/gaia-dr4-j192748-deep-fades/reproduce.py
    label: Offline photometry, spectral tests and model fits
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/associations.csv
    label: AllWISE and 2MASS colors and detection strengths
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/astrometry.csv
    label: ZTF r centroid offsets in arcseconds
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/audit.csv
    label: Individual decisions and catalog search counts
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/desi.csv
    label: DESI spectrum association for a rejected source
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/desi_lines.csv
    label: Unmasked DESI line and comparison windows in angstroms
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/emitter_ztf.csv
    label: Individual ZTF measurements of the emission source
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/environment.csv
    label: Nearby objects in the SIMBAD environment search
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/field.csv
    label: Gaia DR4 field within 15 arcseconds
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/gaia.csv
    label: Gaia G transits with paired BP and RP where usable
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/infrared.csv
    label: NEOWISE W1 and W2 seasonal medians
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/measurements.json
    label: Reference statistics, spectra, control tests and fits
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/neighbor.csv
    label: Near-simultaneous G measurements of both stars
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/patrol.csv
    label: ASAS-SN and TESS nightly measurements where available
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/quality.csv
    label: Gaia estimates and AllWISE quality diagnostics
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/regions.csv
    label: Gaia summary regions, row counts and initial hits
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/sample.csv
    label: Identities, positions, photometry, flags and counts
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/selection.csv
    label: Source-level pass and exclusion indicators
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/spectra0.csv
    label: Gaia XP samples and RVS windows, part 1 of 3
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/spectra1.csv
    label: Gaia XP samples and RVS windows, part 2 of 3
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/spectra2.csv
    label: Gaia XP samples and RVS windows, part 3 of 3
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/unmatched.csv
    label: Variability sources without a returned GaiaSource match
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/vsx_counts.csv
    label: VSX row counts by declination band
  - path: findings/code/gaia-dr4-j192748-deep-fades/data/ztf.csv
    label: ZTF nightly g, r and i medians
  data_inputs: Reduced public photometry and spectra, frozen matching indicators and counts. Run beside the data directory with Python 3.10 or newer.
credit:
  observed_by: ESA Gaia, ZTF, 2MASS, WISE and NEOWISE, ASAS-SN, TESS and DESI
  measured_by: Survey pipelines; @SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: Gaia, ZTF, 2MASS, AllWISE, NEOWISE, ASAS-SN, TESS, DESI
  release: Gaia DR4, IRSA public light curves and source catalogs, Sky Patrol V3, DESI DR1
  usage_rules: Public survey measurements and derived diagnostics. Retain mission and archive acknowledgements.
known_check:
  date: '2026-12-31'
  sources:
  - AAVSO VSX
  - SIMBAD
  - VizieR
  - 2020 and 2022 carbon-star tables
  - 2024 literature objects
  - 2026 HdC catalogue
  - Gaia DR3 variability
  - ASAS-SN variables
  - ATLAS
  - ZTF periodic variables
  - SPICY
  - Skydex
  result: No matching published classification or prior fading report found under the tested identifiers. Gaia already lists the source in its variability summary. Alias coverage is incomplete.
reported_to: not yet
---

## Plain-language summary

Gaia saw J1927+1439 lose about 93% of its visible G-band light between its brightest and faintest measurements. Infrared visits showed much smaller changes, a pattern compatible with material passing in front of the star.

## Introduction

Some hydrogen-poor carbon stars form clouds of soot that temporarily block our view. Young stars with dusty disks can look similar, so a deep fade alone cannot identify the star.

## Methods

We screened 403,061,676 Gaia DR4 variability summaries for large, positively skewed magnitude changes, then checked infrared colors, variable-star catalogs and prior reports. We inspected 29 targets alongside three known R Coronae Borealis stars and compared Gaia DR4 4319770358488364032 at 291.95003447376024°, +14.66633302335838° with a neighbor 1.32 arcseconds away. We fitted a partially covered star to the color changes and two reddened blackbodies to bright-state Gaia, 2MASS and AllWISE measurements taken at different times.

## Results

The 106 retained Gaia transits span G = 16.170–19.067, including a 1.26 mag decline in 3.33 days and a later 1.82 mag recovery between observations 28.56 days apart. Across 63 paired transits the neighbor varied by 0.19 mag while the target varied by 2.88 mag. The central 90% spans were 1.87 mag in 46 ZTF r nights and 0.26 and 0.30 mag in 20 NEOWISE W1 and W2 visits.

| Test | Result |
| --- | --- |
| Gaia color change | +0.089 mag of BP−RP per mag of G, correlation 0.13 |
| W2 versus G | Correlation −0.74 in 11 seasonal pairs, no unique lag |
| Dust temperature | 800 K at the best grid point, 1,025 K without flagged W2 |
| Infrared to stellar luminosity ratio | 0.35 at the best grid point, 0.07 without W2 |

## Discussion

The infrared excess survives changes to the fit, but the temperature, extinction and luminosity are poorly constrained. Seven of 13 transits fainter than G = 18 lack reliable colors, the neighbor can contaminate the photometry, and Gaia's mean spectrum cannot establish carbon enrichment or hydrogen deficiency. A spatially resolved optical spectrum near maximum light could test the Balmer lines and carbon bands and distinguish this unclassified fader from a young accreting star.

## Corrections

- 2026-12-31: Initial submission.
