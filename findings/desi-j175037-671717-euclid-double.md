---
id: desi-j175037-671717-euclid-double
name: J175037+671717
short_description: Euclid resolves a 0.248-arcsecond double in the field of a known quasar at redshift 2.214.
claim: Two compact components fit the Euclid VIS images of DESI 39633465863308900 better than one point source plus the tested extended profiles. Their physical relationship remains unknown.
claim_type: link
kind: quasar pair
uat:
- Quasars
- Active galactic nuclei
- Double quasars
status: candidate
topic: extragalactic
moving: false
discoverer: '@SinatrasC, with Paradigma Discovery Well'
discovered_date: '2026-12-31'
viewer: figure
images:
  figure: findings/assets/desi-j175037-671717-euclid-double/figure.webp
  figure_caption: Euclid VIS and near-infrared cutouts, signed VIS residuals after subtracting the compact sources and then the extended component.
coords:
  ra_deg: 267.654637913691
  dec_deg: 67.288003463864
identifiers:
- DESI DR1 39633465863308900
- Gaia DR4 1633635482991257216
- Euclid DR1 MER 2676547534672879847
- AllWISE J175037.03+671716.6 (blended association)
summary_rows:
- label: DESI spectroscopic redshift
  value: '2.21382588'
  dim: ±0.00021167, blended
- label: VIS separation
  value: 0.248″
  dim: 0.007″ scatter among wide fits
- label: A to B
  value: 289.4° east of north
reproduce:
  command: python3 -I findings/code/desi-j175037-671717-euclid-double/reproduce.py
  files:
  - path: findings/code/desi-j175037-671717-euclid-double/reproduce.py
    label: Offline verification
  - path: findings/code/desi-j175037-671717-euclid-double/data/all_pairs.csv
    label: All pairs
  - path: findings/code/desi-j175037-671717-euclid-double/data/ancillary.csv
    label: Ancillary
  - path: findings/code/desi-j175037-671717-euclid-double/data/astrometry.csv
    label: Astrometry
  - path: findings/code/desi-j175037-671717-euclid-double/data/colors.csv
    label: Colors
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_colors.csv
    label: Core colors
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_crossmatch.csv
    label: Core crossmatch
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_epochs.csv
    label: Core epochs
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_gaia.csv
    label: Core gaia
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_gravlens.csv
    label: Core gravlens
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_maxima.csv
    label: Core maxima
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_mer.csv
    label: Core mer
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_milliquas.csv
    label: Core milliquas
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_models.csv
    label: Core models
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_pixels.csv
    label: Core pixels
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_prior.csv
    label: Core prior
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_sir.csv
    label: Core sir
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_tests.csv
    label: Core tests
  - path: findings/code/desi-j175037-671717-euclid-double/data/core_wise.csv
    label: Core wise
  - path: findings/code/desi-j175037-671717-euclid-double/data/cutouts.csv
    label: Cutouts
  - path: findings/code/desi-j175037-671717-euclid-double/data/decomposition.csv
    label: Decomposition
  - path: findings/code/desi-j175037-671717-euclid-double/data/desi_spectra.csv
    label: Desi spectra
  - path: findings/code/desi-j175037-671717-euclid-double/data/epochs.csv
    label: Epochs
  - path: findings/code/desi-j175037-671717-euclid-double/data/exclusions.csv
    label: Exclusions
  - path: findings/code/desi-j175037-671717-euclid-double/data/flags.csv
    label: Flags
  - path: findings/code/desi-j175037-671717-euclid-double/data/funnel.json
    label: Funnel
  - path: findings/code/desi-j175037-671717-euclid-double/data/gravlens.csv
    label: Gravlens
  - path: findings/code/desi-j175037-671717-euclid-double/data/hypotheses.csv
    label: Hypotheses
  - path: findings/code/desi-j175037-671717-euclid-double/data/lines.csv
    label: Lines
  - path: findings/code/desi-j175037-671717-euclid-double/data/motion.csv
    label: Motion
  - path: findings/code/desi-j175037-671717-euclid-double/data/qsoc.csv
    label: Qsoc
  - path: findings/code/desi-j175037-671717-euclid-double/data/radio_pixels.csv
    label: Radio pixels
  - path: findings/code/desi-j175037-671717-euclid-double/data/redshift_options.csv
    label: Redshift options
  - path: findings/code/desi-j175037-671717-euclid-double/data/scorecard.csv
    label: Scorecard
  - path: findings/code/desi-j175037-671717-euclid-double/data/selection.csv
    label: Selection
  - path: findings/code/desi-j175037-671717-euclid-double/data/shape_test.csv
    label: Shape test
  - path: findings/code/desi-j175037-671717-euclid-double/data/sir.csv
    label: Sir
  - path: findings/code/desi-j175037-671717-euclid-double/data/variability.csv
    label: Variability
  data_inputs: DESI DR1 iron sv3 dark HEALPix 11607, Gaia DR4 GaiaSource and EpochPhotometry, Euclid DR1 MER tiles 101836921 and 102160057, and SIR object 2676547534672879847. Offline statistics use the attached derived tables.
credit:
  observed_by: DESI Collaboration, ESA Gaia and Euclid missions, WISE and the radio and X-ray survey teams
  measured_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
  found_by: '@SinatrasC, with Paradigma Discovery Well (AI-assisted analysis and independent automated verification; not human peer-reviewed)'
data:
  survey: DESI, Euclid, Gaia
  release: DESI DR1, Euclid DR1, Gaia DR4
  usage_rules: Public survey data. Retain the survey acknowledgments and follow each archive's data-use and citation terms.
known_check:
  date: '2026-12-31'
  sources:
  - Milliquas
  - Gaia DR4 GravLens
  - Gaia Focused Product Release
  - Gaia GraL X
  - Lemon 2023
  - Chen 2026 MGQPC
  - Skydex
  - Live SIMBAD and NED 30-arcsec cones (2026-12-31)
  result: Milliquas lists the DESI quasar once. Gaia GravLens reports one component. No matching pair in the checked subset. Prior-art coverage is incomplete and priority is unverified. Live 30-arcsec SIMBAD returns 0 objects; NED confirms the known DESI QSO WISEA J175037.03+671716.6 (z=2.21253, 0.00") with no prior resolved-double report.
reported_to: not yet
---

## Plain-language summary

Euclid sees an elongated core where a ground-based spectrum identifies a distant quasar. Across eleven images, two compact sources explain that shape better than one point source plus the smooth galaxy profile we tested. Only one quasar is established.

## Introduction

A nearby star, a second active galaxy or a second image of the same quasar could all produce this pattern. Gaia flagged unusually scattered positions for a single source. Its astrometric solution is unreliable.

## Methods

Of 358,992 spectroscopic targets screened, 32,242 fell inside the indexed Euclid or Roman footprints. We fitted the deep Euclid visible-light image with three nearby stellar point-spread functions, each describing the response to an unresolved source. We repeated the fit in ten wide mosaics and fixed the relative positions when fitting the lower-resolution infrared bands. The mosaics may share exposures.

## Results

The reference fit puts A at (267.65480441°, +67.28797916°) and B at (267.65463594°, +67.28800204°). Their separation is 0.248″ at 289.4° east of north. Wide-image fits span 0.240–0.263″, with sample standard deviation 0.007″. At the same distance, the projected separation would be 2.10 kiloparsecs.

The two-point-source B/A ratios in VIS, Y, J and H are 0.479, 0.456, 0.634 and 0.486. Changing the stellar template or adding a smooth galaxy substantially alters the infrared ratios. The extended VIS model reaches its minimum allowed size and axis ratio. No distinct foreground deflector is established.

The DESI spectrum gives a blended redshift of 2.21382588 ± 0.00021167. The fitted C IV and Mg II emission profiles each have one maximum. The expected [O III] line core falls on flagged Euclid spectral pixels.

## Discussion

Gaia supplies one usable light curve with 16 retained transits. It cannot measure relative motion or a delay between the components. The available colors still permit a foreground star. Milliquas identifies the quasar, and the partial catalogue checks do not establish priority for the split. Spectra resolving A and B separately would test for stellar absorption or a second broad-line source. Matching redshifts alone would leave lensing open.

## Corrections

- 2026-12-31: Initial submission.
