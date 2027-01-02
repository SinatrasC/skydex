---
id: rubies-uds-813015-oxygen-burst
name: RUBIES UDS 813015
short_description: A compact galaxy whose oxygen and hydrogen lines dominate a JWST infrared band
claim: RUBIES UDS 813015 at z = 7.39433 is a candidate extreme emitter. Two NIRSpec modes give a shared rest [O III] + Hβ equivalent width of 3,738 Å and predict the NIRCam F410M excess.
claim_type: confirmation
kind: emission-line galaxy
topic: extragalactic
uat:
- High-redshift galaxies
- Emission line galaxies
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/rubies-uds-813015-oxygen-burst/figure.webp
  figure_caption: NIRSpec spatial traces and Gaussian fits, NIRCam cutouts and aperture fluxes, and the rest equivalent width.
coords:
  ra_deg: 34.3298746
  dec_deg: -5.3012049
identifiers:
  JWST_PID: '4233'
  MSA_ID: '813015'
  DJA_PRISM: rubies-uds43-v4_prism-clear_4233_813015.spec.fits
  DJA_G395M: rubies-uds43-v4_g395m-f290lp_4233_813015.spec.fits
  redshift: '7.39433'
  NIRCam_PIDs: 1837, 7814
summary_rows:
- label: Joint rest EW
  value: 3738 Å
  dim: 3393–4159 Å at 68%
- label: F410M half-light radius
  value: 0.64 kpc
  dim: PSF + exponential fit
viewer_data: {}
reproduce:
  command: python3 -I findings/code/rubies-uds-813015-oxygen-burst/reproduce.py
  files:
  - path: findings/code/rubies-uds-813015-oxygen-burst/reproduce.py
    label: reproduce.py
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/aperture.csv
    label: aperture.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/benchmark.json
    label: benchmark.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/blanks.csv
    label: blanks.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/colors.csv
    label: colors.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/ew.csv
    label: ew.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/fits.json
    label: fits.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/funnel.json
    label: funnel.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/imaging.json
    label: imaging.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/models.json
    label: models.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/morphology.json
    label: morphology.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/nitrogen.csv
    label: nitrogen.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/novelty.json
    label: novelty.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/photometry.csv
    label: photometry.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/physical.json
    label: physical.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/sha256.json
    label: sha256.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/shortlist.csv
    label: shortlist.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/spatial.json
    label: spatial.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/spectra.csv
    label: spectra.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/spectra_meta.json
    label: spectra_meta.json
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/throughput.csv
    label: throughput.csv
  - path: findings/code/rubies-uds-813015-oxygen-burst/data/trace.csv
    label: trace.csv
  data_inputs: DJA v4.6, RUBIES PID 4233 and STScI public NIRCam i2d images from PIDs 1837 and 7814. Product identifiers are frozen in the data tables.
credit:
  observed_by: JWST RUBIES, PRIMER and MINERVA
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: JWST NIRSpec and NIRCam
  release: DAWN JWST Archive v4.6 and MAST public Level 3
  usage_rules: Acknowledge DJA, STScI, MAST and the originating JWST programs.
known_check:
  date: '2026-12-31'
  sources:
  - DJA
  - Skydex
  - NED
  - SIMBAD
  - VizieR
  - OpenAlex
  - arXiv
  - ADS web index
  - Live SIMBAD, NED, and full-text arXiv HTML checks across 10 RUBIES/UDS/EELG papers (de Graaff+2025, Llerena+2025, Davis+2026, Cleri+2026, Endsley+2024, Boyett+2024, Tang+2024)
  result: Known survey source. No earlier object-specific EW analysis identified. ADS API unavailable and a Spitzer association remains possible. Priority unverified. Live NED identifies the 0.69" Spitzer neighbor as S-CANDELS J021719.20-051803.8 (2015ApJS..218...33A, no redshift); 0 prior individual EELG/oxygen-burst reports across all 10 checked RUBIES/UDS/JWST papers.
reported_to: not yet
---

## Plain-language summary

A galaxy in the Ultra Deep Survey field looks unusually bright through one of Webb’s infrared filters. Two spectra show that most of this light comes from glowing oxygen and hydrogen gas.

## Introduction

An emission line’s equivalent width measures its strength against the surrounding continuum. A faint continuum can inflate that ratio, so we tested whether two spectra of the same [RUBIES](https://arxiv.org/abs/2409.05948) target support an unusually large width.

## Methods

We screened 99,478 spectra from the [DAWN JWST Archive](https://dawn-cph.github.io/dja/spectroscopy/nirspec/) and fit Hβ and the [O III] doublet in PRISM and G395M with separate continua and line profiles. We checked the positive trace and negative copies from telescope nodding in both modes. We measured 11 NIRCam bands, fit a point source plus a Sérsic profile to the detected bands above 3σ and integrated the spectrum through the filter responses.

## Results

The shared rest equivalent width is **3,738 Å** with a 68% interval of **3,393–4,159 Å**. All six strong-line centers fall within 0.22 spatial pixel of the expected trace. The measured F410M/F444W flux-density ratio is **1.90 ± 0.09**, consistent with the spectral prediction of **1.93**. In F410M the fitted circularized half-light radius is **0.64 kpc**.

## Discussion

A narrower continuum window moves the lower 95% bound to 2,837 Å, so the 3,000 Å classification remains provisional. The data do not require broad Hβ, a second nucleus or a strong Balmer jump. Weak [O III] 4363 prevents a secure temperature measurement. This is an archival characterization of a catalogued galaxy. A Spitzer source lies 0.69″ away, and unindexed tables may already contain the measurement.

## Corrections

- 2026-12-31: Initial submission.
