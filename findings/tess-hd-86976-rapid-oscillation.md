---
id: tess-hd-86976-rapid-oscillation
name: HD 86976
short_description: A chemically unusual star shows a 14.24-minute brightness cycle in two TESS visits nearly five years apart.
claim: A signal near 1170 µHz recurs in the TESS aperture of HD 86976. It is a candidate rapid Ap pulsation with unresolved source attribution.
claim_type: candidate
status: candidate
topic: stars
kind: variable-star
uat:
- Pulsating variable stars
- Chemically peculiar stars
moving: false
known_host: true
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
reported_to: not yet
viewer: figure
images:
  figure: findings/assets/tess-hd-86976-rapid-oscillation/figure.webp
  figure_caption: The 1170 µHz peak repeats in HD 86976.
coords:
  ra_deg: 150.26533535958936
  dec_deg: -40.866318449228864
  epoch_mjd: null
identifiers:
- HD 86976
- HIP 49084
- TIC 286760054
- Gaia DR4 5418903273217482240
summary_rows:
- label: Rapid period
  value: 854.58–854.68 s
  dim: Range of sector fits
- label: Semi-amplitude
  value: 32–37 ppm
- label: Slow modulation
  value: 3.9805 d
  dim: Possible surface rotation
- label: Evidence
  value: One rapid mode candidate
  dim: Source unresolved
credit:
  observed_by: NASA TESS and ESA Gaia
  measured_by: TESS Science Processing Operations Center and Gaia Data Processing and Analysis Consortium; @SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: TESS, Gaia, MWDD, VSX and VizieR
  release: Public SPOC sectors 36 and 99, Gaia DR4, TIC and Renson & Manfroid III/260
  usage_rules: Public archive data. Credit the missions, archive and source catalogues.
known_check:
  date: '2026-12-31'
  sources:
  - SIMBAD
  - VizieR
  - VSX
  - Gaia DR4
  - Skydex
  - OpenAlex
  - arXiv
  - Live SIMBAD (all 25 refs), NED, VizieR/VSX, and full-text arXiv HTML checks (Cunha+2019, Holdsworth+2021/2024, Balona 2022, Mathys+2024, Rolo+2026 arXiv:2604.19255)
  result: Known Ap star. Gaia flags possible variability. No 14.24-minute attribution located in these checks. ADS results were inaccessible and priority remains open. Live full-text clearance confirms 0 prior roAp, pulsation, or TESS detections across all 25 SIMBAD refs, VSX, Cunha+2019, Holdsworth+2021/2024, Balona 2022 (S1-S44), Mathys+2024, and Rolo+2026.
reproduce:
  command: python3 -I findings/code/tess-hd-86976-rapid-oscillation/reproduce.py
  data_inputs: MAST public SPOC products listed in products.csv. Resolve each product using https://mast.stsci.edu/api/v0.1/Download/file/?uri=mast:TESS/product/ followed by its filename.
  files:
  - path: findings/code/tess-hd-86976-rapid-oscillation/reproduce.py
    label: Standard-library numerical checks and file hashes
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/comparison.csv
    label: Same-detector comparison stars
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/controls.csv
    label: Known pulsator recoveries
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/corrected_fast_localization.csv
    label: Sector 36 corrected fast centroid
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/corrected_fast_pixels.csv
    label: Sector 36 corrected fast pixel coefficients
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/corrected_localization.csv
    label: Two-minute centroids after motion regression
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/corrected_pixels.csv
    label: Two-minute maps after motion regression
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/fast_localization.csv
    label: Sector 36 fast centroid
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/fast_neighbours.csv
    label: Sector 36 fast pixel sky projection
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/fast_pixels.csv
    label: Sector 36 fast pixel coefficients
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/localization.csv
    label: Two-minute centroids before motion regression
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/modes.csv
    label: Rapid peak solutions and sample indices
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/neighbours.csv
    label: Gaia field projected onto each two-minute pixel stamp
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/pixels.csv
    label: Complex Fourier maps from two-minute stamps
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/products.csv
    label: Input product IDs and original SHA-256 checksums
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/residuals.csv
    label: Peak power after subtraction of the rapid signal
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/rotation.csv
    label: Modulation, harmonics and sideband fits
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s107_120.csv
    label: Filtered time series s107 120
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_120.csv
    label: Filtered time series s36 120
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_20_01.csv
    label: Filtered time series s36 20 01
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_20_02.csv
    label: Filtered time series s36 20 02
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_20_03.csv
    label: Filtered time series s36 20 03
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_20_04.csv
    label: Filtered time series s36 20 04
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s36_20_05.csv
    label: Filtered time series s36 20 05
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/s99_120.csv
    label: Filtered time series s99 120
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/spectra.csv
    label: Zoomed amplitude spectra for the figure
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/spin_profiles.csv
    label: Local four-harmonic likelihood profiles, sector 0 denotes joint fit
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/stability.csv
    label: Half-sector and full-sector fits
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/supplement.csv
    label: Independent aperture amplitudes and formal error estimates
  - path: findings/code/tess-hd-86976-rapid-oscillation/data/survey.csv
    label: Survey, selections, peak brackets and exclusions
---

## Plain-language summary

In two visits nearly five years apart, TESS measured a small rise and fall in brightness every 14.24 minutes near HD 86976. Each cycle changes the measured light by only a few dozen parts per million, and the telescope blends the star with much fainter neighbors.

## Introduction

The [Renson and Manfroid catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=III/260) identifies HD 86976 as an A5 star with unusual strontium, europium and chromium lines. The TESS Input Catalog places it at 8192 K and log g of 3.90, making rapid acoustic oscillations worth testing.

## Methods

We searched 783 light curves of 736 stars for sinusoidal signals, fitting a constant alongside each frequency. We checked both the original aperture photometry and the pipeline-corrected flux, mapped the fitted sine and cosine components in each detector pixel, and tested twelve nearby comparison stars per sector. The same analysis recovered the [known HD 42659 triplet](https://arxiv.org/abs/1908.10146) with 4.3404 µHz spacing.

## Results

| Sector | Sampling | Frequency (µHz) | Semi-amplitude (ppm) | Nominal grid false-alarm probability |
|---|---:|---:|---:|---:|
| 36 | 20 s | 1170.029 ± 0.036 | 32.3 | 1.18 × 10⁻⁷ |
| 36 | 120 s | 1170.064 ± 0.040 | 34.2 | 2.82 × 10⁻⁶ |
| 99 | 120 s | 1170.169 ± 0.035 | 36.7 | 7.79 × 10⁻⁶ |

The two sector 36 products share observations. The inter-sector shift fits inside one frequency resolution element but exceeds twice the combined formal error, so phase coherence across the gap remains unproven. After subtraction, no second significant rapid mode remains, and the 3.9805-day modulation lacks detectable sidebands around the rapid peak.

## Discussion

The false-alarm estimates assume white noise and cover a single light curve's frequency grid. In the two-minute data the in-phase centroid initially missed the star by 0.92 and 0.97 pixels, shrinking to 0.15 and 0.39 pixels after motion regression, which can suppress real variability elsewhere in the stamp. The 20-second stamp gives offsets of 0.35 and 0.24 pixels before and after regression. With a faint Gaia neighbor only 1.74 arcseconds from the aperture target coordinate, rapid spectroscopy resolving the star's peculiar absorption lines would test whether the oscillation belongs to HD 86976.

## Corrections

- 2026-12-31: Initial submission.
