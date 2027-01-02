---
id: ztf-rapid-white-dwarf-binary-vetting
name: A 72.77-minute brightness cycle in PG 0226+151
short_description: Gaia, ZTF and TESS reproduce a double wave that is too large for simple tidal distortion of the visible white dwarf.
claim: PG 0226+151 varies every 4365.932 seconds. At that period the second harmonic is about 0.49% in flux, at least 15 times an enlarged white-dwarf equilibrium-tide estimate. The cause remains open.
claim_type: candidate
topic: stars
kind: variable white dwarf candidate
status: candidate
uat:
- White dwarf stars
- Stellar rotation
- Close binary stars
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/ztf-rapid-white-dwarf-binary-vetting/figure.webp
  figure_caption: A local periodogram, observed and fitted double waves, phase-binned colour and Gaia colour–magnitude diagram for PG 0226+151.
  crosshair: false
coords:
  ra_deg: 37.207480201067206
  dec_deg: 15.342826033563144
  epoch_mjd: null
identifiers:
- PG 0226+151
- Gaia DR4 76147158818012928
- TIC 257841781
- 2MASS J02284972+1520340
- WDJ022849.74+152034.41
summary_rows:
- label: Photometric cycle
  value: 72.76553 min
  dim: Orbital interpretation unconfirmed
- label: Measurements
  value: 857 g, 1341 r and 59 Gaia G
  dim: TESS sectors 70 and 71 support the same cycle
- label: Second harmonic
  value: 0.48–0.50% of flux
  dim: Up to 0.030% from a generous equilibrium-tide model
reproduce:
  command: python3 -I findings/code/ztf-rapid-white-dwarf-binary-vetting/reproduce.py
  files:
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/reproduce.py
    label: Offline period, harmonic, geometry and control checks
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/inputs.json
    label: Gaia identifiers, coordinates, photometry, input priors and frequency brackets
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/ztf_part1.csv
    label: ZTF g/r photometric epoch table (part 1 of 2)
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/ztf_part2.csv
    label: ZTF g/r photometric epoch table (part 2 of 2)
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/folded.csv
    label: Phase-binned ZTF light curves
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/tess.csv
    label: Folded TESS photometry
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/coherence.csv
    label: Harmonic fits, time splits and alias checks
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/pixels.csv
    label: TESS sector 70 pixel test
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/survey.csv
    label: 500 requested positions and dispositions
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/funnel.json
    label: Selection and photometry counts
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/controls.csv
    label: Three independent positive controls
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/box_checks.csv
    label: Separate band fits at narrow box peaks
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/box_tess.csv
    label: TESS checks at predicted dip phases
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/spoc_checks.csv
    label: Independent sector periodograms
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/fit.json
    label: Refined periods, false alarm diagnostics and J2130 model
  - path: findings/code/ztf-rapid-white-dwarf-binary-vetting/data/prior.json
    label: Catalogue comparisons and limitations
  repo: null
  data_inputs: Montreal White Dwarf Database, Gaia DR4, ZTF public light curves, TESS SPOC and Pan-STARRS DR2
credit:
  observed_by: Zwicky Transient Facility, ESA Gaia and DPAC, NASA TESS, Pan-STARRS
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: Gaia, ZTF, TESS and Pan-STARRS
  release: Gaia DR4, public ZTF epochs through 2025, TESS sectors 70 and 71, Pan-STARRS DR2
  usage_rules: Public survey data and derived measurements
known_check:
  date: '2026-12-31'
  sources:
  - SIMBAD, AAVSO VSX, Gaia DR4 variability tables, MWDD
  - Burdge and van Roestel binary lists, mass-transferring binary catalogue, Skydex and literature searches
  - Live SIMBAD (15 refs), NED, VizieR/VSX, and full-text arXiv HTML checks (Reindl+2021/2023, Filiz+2024/2026, Bedard+2020/2022, Burdge+2020, Guidry+2021)
  result: Known star. No prior orbital identification established in these checks. No first-report claim. Independent live check confirms zero prior variability detections (Rodriguez-Lopez+2007, 10.1111/j.1365-2966.2007.11989.x reported a 2003 ground-based null; 0 hits in Reindl+2021/2023, Filiz+2024/2026, Burdge+2020, Guidry+2021, VSX).
reported_to: not yet
---

## What repeats

PG 0226+151 brightens and fades every **4,365.932 seconds**. Its light curve has a strong component at twice that frequency. A close companion can produce two brightness maxima per orbit by stretching a star. Here the measured size of the wave makes that explanation difficult.

We found this star while looking for ultracompact binaries among 407 blue compact stars with adequate observations in both Zwicky Transient Facility (ZTF) filters. Three known binaries served as separate tests. For J2130+4420 the strongest wave repeats twice per 39.340-minute orbit. Its light curve is shown for comparison.

## Independent checks

The two ZTF fields give consistent signals. In green light alone, a daily alias slightly outranks the adopted frequency when fitting one sinusoid. Fitting both harmonics favors the same frequency in green and red, and also in 59 Gaia G measurements. The fitted period has a local statistical uncertainty of about 0.004 seconds. That uncertainty assumes the selected peak.

TESS sees the same variation in sector 70 at 120-second cadence and sector 71 at 20-second cadence. The sector 70 pixel with the strongest response to the ZTF waveform is 0.60 pixel from the expected position after subtracting six-hour trends. The aperture contains other light, so TESS amplitudes are less reliable. The ZTF colour curve combines observations taken at different times.

## Is this an orbit?

The [Montreal White Dwarf Database](https://www.montrealwhitedwarfdatabase.org/) lists a helium-rich DO white dwarf. The older [SIMBAD classification](https://simbad.idia.ac.za/simbad/sim-id?Ident=PG+0226%2B151) is a hot subdwarf. The Gaia parallax gives 243 parsecs. At the catalogue temperature of 51,000 K, Pan-STARRS brightnesses imply roughly 0.011–0.012 solar radii in a simple blackbody estimate. Catalogue mass and gravity give 0.0125 solar radii.

Even increasing the radius to 0.025 solar radii and reducing the mass to 0.55 solar masses gives at most 0.030% fractional semiamplitude from the leading tidal term at this period. The measured second harmonic reaches 0.50% in green and 0.48% in red. This calculation tests distortion of the visible star alone.

Rotation of a nonuniform surface could produce this shape. We lack a magnetic-field measurement or an orbital velocity curve. There is no clear eclipse. **The period is photometric.** These data establish neither a companion mass nor a gravitational-wave prediction for PG 0226+151.

## Corrections

- 2026-12-31: Initial submission.
