---
id: j165855-southern-offset
name: An X-ray source east of 2MASX J16585305-6008300
short_description: Two Chandra detections coincide with a red, galaxy-like source. Its distance is unknown.
claim: 2CXO J165855.2-600828 is a candidate offset association. A background active galaxy remains plausible.
claim_type: link
kind: offset-xray-source-candidate
topic: high-energy
uat:
- X-ray sources
- Active galactic nuclei
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/j165855-southern-offset/figure.webp
  figure_caption: Legacy Surveys DR11, Chandra and VISTA images with the Chandra 95% position ellipse, two-epoch luminosities at the proposed distance and.
coords:
  ra_deg: 254.7304270697423
  dec_deg: -60.141169030857185
identifiers:
- 2CXO J165855.2-600828
- VHS J165855.27-600828.0
summary_rows:
- label: Possible host
  value: 2MASX J16585305-6008300
- label: 4XMM-DR14
  value: No source within 30 arcsec
- label: Host redshift
  value: '0.047216'
- label: Offset
  value: 16.036 arcsec
reproduce:
  command: python3 -I findings/code/j165855-southern-offset/reproduce.py
  files:
  - path: findings/code/j165855-southern-offset/reproduce.py
    label: Offline verification and spectral fitting
  - path: findings/code/j165855-southern-offset/data/centroids.csv
    label: Two independent event centroids
  - path: findings/code/j165855-southern-offset/data/chance.csv
    label: Number counts and chance probabilities
  - path: findings/code/j165855-southern-offset/data/coverage.csv
    label: Survey footprints and limits
  - path: findings/code/j165855-southern-offset/data/csc_swings_exod.csv
    label: Chandra screen before event checks
  - path: findings/code/j165855-southern-offset/data/derived.json
    label: Host geometry and optical diagnostics
  - path: findings/code/j165855-southern-offset/data/epochs.csv
    label: Observation quality and photometry
  - path: findings/code/j165855-southern-offset/data/fits.json
    label: Response-folded fits and flux intervals
  - path: findings/code/j165855-southern-offset/data/funnel.csv
    label: Survey selection counts
  - path: findings/code/j165855-southern-offset/data/gaia.csv
    label: Nearby Gaia DR4 sources
  - path: findings/code/j165855-southern-offset/data/gti.csv
    label: Time intervals used in the timing test
  - path: findings/code/j165855-southern-offset/data/host.json
    label: Catalog position and possible host
  - path: findings/code/j165855-southern-offset/data/manifest.json
    label: SHA-256 of all other frozen tables
  - path: findings/code/j165855-southern-offset/data/novelty.csv
    label: Known-source checks and open questions
  - path: findings/code/j165855-southern-offset/data/optical.csv
    label: DR11 aperture and comparison measurements
  - path: findings/code/j165855-southern-offset/data/photons.csv
    label: Chandra region events in the selected band
  - path: findings/code/j165855-southern-offset/data/rawcheck.csv
    label: Independent level-two aperture counts
  - path: findings/code/j165855-southern-offset/data/spectra.json
    label: Grouped source and background spectra with responses
  - path: findings/code/j165855-southern-offset/data/timing.csv
    label: Light curves and variability tests
  - path: findings/code/j165855-southern-offset/data/vista.csv
    label: VISTA counterparts
  - path: findings/code/j165855-southern-offset/data/wise.csv
    label: AllWISE photometry and flags
  - path: findings/code/j165855-southern-offset/data/xmm_swings_exod.csv
    label: XMM screen before event checks
  data_inputs: CSC 2.1 ObsIDs 14800 and 21002, region 21. HECATE v1.1 PGC 4077478. Legacy Surveys DR11, VISTA VHS DR5 and AllWISE.
credit:
  observed_by: Chandra, Legacy Surveys, VISTA and WISE
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: Chandra Source Catalog
  release: '2.1'
  usage_rules: Public archival data. Derived measurements supplied for verification.
known_check:
  date: '2026-12-31'
  sources:
  - NED
  - SIMBAD
  - Gaia DR4
  - VSX
  - Milliquas
  - HECATE
  - Walton 2022
  - Barrows 2019
  - Tranin 2024
  - EXOD DR1
  - CuDiDi
  - TNS
  - Skydex
  - Live SIMBAD and NED 30-arcsec cones (2026-12-31)
  result: The X-ray source is known. Host membership and novelty of the proposed association remain unverified. Live NED lists WISEA J165855.20-600827.9 (0.82" from 2CXO J165855.2-600828); SIMBAD notes candidate host 2MASX J16585305-6008300 (16.30") appears in the Chen+2022 (2022ApJS..258...29C) 6dF optical AGN catalog.
reported_to: not yet
---

## Plain-language summary

Chandra detected the same X-ray source twice, five years apart. If it lies in the outskirts of the nearby galaxy, it would be unusually luminous. The red object at the X-ray position could itself be a more distant galaxy.

## Introduction

The catalogued source 2CXO J165855.2-600828 lies 16.036″ from 2MASX J16585305-6008300. The 6dF redshift of 0.047216 belongs to the proposed host. Its HECATE distance of 187.18 ± 19.85 Mpc implies a projected separation of 13.27 kpc.

## Methods

We fitted the two Chandra spectra jointly, convolving each model with the corresponding detector response and fitting the background in each energy bin. We also measured counts directly in the independent event files, checked exposure maps and tested the photon arrival times. The cyan ellipse shows the catalogued 95% position uncertainty.

## Results

A power law with photon index 1.57 gives absorbed 0.5–8 keV luminosities of 2.12 and 2.91 × 10⁴¹ erg/s at the proposed distance. The respective 90% intervals are 1.64–2.68 and 2.27–3.66 × 10⁴¹ erg/s with distance and shape fixed. The factor of 1.37 is consistent with constant emission. A disk model with inner temperature 1.63 keV fits almost equally well. Neither epoch shows compelling evidence of a flare, eclipse or periodic signal.

## Interpretation

VISTA resolves a galaxy-like source 0.207″ from the X-ray position. A second object lies 2.28″ away. AllWISE flags both short-wavelength bands for halo contamination, so the apparent W1−W2 color of 0.30 ± 0.07 cannot exclude an active galaxy. The logarithmic X-ray to optical flux ratio is −0.19 using the observed r-band aperture.

The [full-band active-galaxy counts](https://arxiv.org/pdf/1204.1977#page=8) give a 0.186% probability of at least one unrelated source this bright within 16.036″ of a single preselected center. We searched many galaxies. This probability cannot establish membership. A spectrum of the red counterpart would test the proposed association. Neither a new hyperluminous source nor an intermediate-mass black hole is established.

## Corrections

- 2026-12-31: Initial submission.
