---
id: tyc-3798-1630-1-archival-velocities
name: TYC 3798-1630-1
short_description: Ground spectra test the orbit of a star with a faint companion
claim: Nine nights of ground velocities support the published 36-day Gaia orbit of TYC 3798-1630-1. The companion
  remains unidentified.
claim_type: confirmation
status: candidate
kind: radial-velocity-check
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-05'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/096b175842d2b4ee6680e09dda90f198a547993b/findings/assets/tyc-3798-1630-1-archival-velocities/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/096b175842d2b4ee6680e09dda90f198a547993b/findings/assets/tyc-3798-1630-1-archival-velocities/field.jpg
  cutout_label: Legacy Surveys DR10 · north up, east left
  crosshair: false
  fov_arcsec: 51.2
  scale_label: 51.2″ field
  figure_caption: APOGEE and LAMOST velocities folded on the Gaia DR4 period. The instruments have separate
    velocity zero points. Field for context only. Legacy Surveys / D. Lang (Perimeter Institute) (CC BY 4.0).
coords:
  ra_deg: 132.369873
  dec_deg: 54.21873
identifiers:
- TYC 3798-1630-1
- Gaia DR4 1029970820150687488
viewer_data:
  plot:
    mode: phase
    x_label: Fractional barycentric MJD / period
    y_label: Velocity (km/s)
    invert_y: false
    series:
    - label: APOGEE-apo25m
      points:
      - - 0.7976523801257239
        - -47.81464767456055
        - 0.20158018802276434
      - - 0.8261536659743879
        - -52.624141693115234
        - 0.20260840705514624
    - label: LAMOST-LRS
      points:
      - - 0.5760899659355608
        - 2.1
        - 5.618051263561058
      - - 0.020217177624631724
        - -59.17603328462
        - 2.3745928766504485
    - label: LAMOST-MRS
      points:
      - - 0.8695485010277276
        - -57.55
        - 1.4866068747318506
      - - 0.8974948201716864
        - -58.78
        - 1.45
      - - 0.9526356801655531
        - -58.5
        - 1.4427751037497147
      - - 0.008878167030845692
        - -51.6
        - 1.4427751037497147
      - - 0.01254195335866052
        - -50.56
        - 1.3254810447531868
reproduce:
  command: python3 findings/code/tyc-3798-1630-1-archival-velocities/rebuild.py
  files:
  - path: findings/code/tyc-3798-1630-1-archival-velocities/orbit.csv
    label: orbit.csv
  - path: findings/code/tyc-3798-1630-1-archival-velocities/rebuild.py
    label: Rebuild the measurements
  - path: findings/code/tyc-3798-1630-1-archival-velocities/velocities.csv
    label: velocities.csv
  data_inputs: Gaia DR4 AstroSpectroSB1, public APOGEE and LAMOST velocities including LAMOST DR12 MRS. Times
    are barycentric MJD and velocities are km/s.
credit:
  observed_by: ESA Gaia and DPAC, SDSS APOGEE and LAMOST
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Gaia, APOGEE and LAMOST
  release: Gaia DR4 AstroSpectroSB1, public APOGEE and LAMOST velocities including LAMOST DR12 MRS. Times are
    barycentric MJD and velocities are km/s.
  usage_rules: Public archival measurements. Credit the named surveys, archives and original observers.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and open PRs
  - arXiv
  - ADS
  - Zenodo
  - OpenAlex
  - SIMBAD
  - NED
  - VSX
  - VizieR TIC
  - ExoFOP
  result: On 16 December UTC I checked Skydex and the attachment to Ricardo Pinho’s Zenodo 24962371. The table
    includes this Gaia ID and companion estimate. The Skydex green-notes exclusion list also credits Pinho.
    This entry tests that orbit with archival velocities. OpenAlex was rate limited.
reported_to: '[Data and code, 16 December 2026](https://doi.org/10.5281/zenodo.25270669)'
---

## Evidence

Gaia published the orbit. [Ricardo Pinho’s catalogue](https://doi.org/10.5281/zenodo.24962371) includes this system in its faint-companion screen. I checked its radial velocity curve against two APOGEE, two low-resolution LAMOST and five medium-resolution LAMOST nights. The final DR12 night was added after the initial comparison.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=132.369873&dec=54.21873&pixscale=0.1&size=512&layer=ls-dr10) · [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/096b175842d2b4ee6680e09dda90f198a547993b/findings/assets/tyc-3798-1630-1-archival-velocities/figure.png). APOGEE and LAMOST velocities folded on the Gaia DR4 period. The instruments have separate velocity zero points.

On MJD 60389 LAMOST measured −50.56 ± 0.87 km/s. Gaia’s eccentric orbit predicts −50.61 km/s. The table adds an instrumental floor to the quoted measurement uncertainty. The graph folds the velocities at the Gaia period. Each instrument has a separate velocity zero point.

## Inferred

The agreement supports an unseen companion. Inferring a compact remnant depends on the assumed mass of the visible star and on whether additional stars contribute light.

## Confidence

Vetted (checked by two independent AI reviews) for the orbital corroboration. A specific companion type remains unproven.

## Left out

No claim of a new source, neutron star or individual remnant. The simple circular check ignores the small eccentricity and fixes the period before fitting.

## Open questions

High-resolution spectra at velocity extrema could reveal a second spectrum. Follow-up ultraviolet constraints would help test a hot white dwarf companion.

## Reproduce

Run `python3 findings/code/tyc-3798-1630-1-archival-velocities/rebuild.py` from the repository root. NumPy fits a sinusoid with independent instrument offsets before and after adding the ninth night. It also compares the last measurement to the archived full-orbit prediction.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
