---
id: euclid-two-known-object-recoveries
name: 2016 OT17 and 2019 VF72
short_description: Euclid images extend the tracks of two known minor planets
claim: Eighteen Gaia-registered VIS positions support proposed arc extensions for 2016 OT17 and 2019 VF72.
claim_type: confirmation
status: candidate
kind: archival-recovery
moving: true
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-07'
viewer: solar-orbit
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/96eab5685f5b64a7c4a0c16dfad1eb101a2bcc61/findings/assets/euclid-two-known-object-recoveries/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/96eab5685f5b64a7c4a0c16dfad1eb101a2bcc61/findings/assets/euclid-two-known-object-recoveries/cutout.webp
  cutout_label: 2016 OT17 · Euclid VIS 2023-12-23 · N up, E left
  crosshair: true
  fov_arcsec: 6
  scale_label: 6″ field
  figure_caption: 2016 OT17 at the centre of the first exposure. ESA Euclid DR1 VIS, observation 66204 via NASA/IPAC
    IRSA. The points trace the two objects relative to their separate first detections.
coords:
  ra_deg: 6.14601106
  dec_deg: 3.38626576
  epoch_mjd: 60301.96598790493
identifiers:
- 2016 OT17
- 2019 VF72
viewer_data:
  dots:
  - - 6.14601106
    - 3.38626576
    - 34.55
  - - 10.70886588
    - 3.9849277
    - 18.0
  obs_jd: 2460302.465987905
batch_count: 2
reproduce:
  command: python3 findings/code/euclid-two-known-object-recoveries/rebuild.py
  files:
  - path: findings/code/euclid-two-known-object-recoveries/history.csv
    label: history.csv
  - path: findings/code/euclid-two-known-object-recoveries/measurements.csv
    label: measurements.csv
  - path: findings/code/euclid-two-known-object-recoveries/rebuild.py
    label: Rebuild the measurements
  data_inputs: Euclid DR1 VIS. UTC times and ICRS coordinates in degrees. Spacecraft vectors are relative to
    Earth in au. The history file has the published MPC time limits on 16 December 2026.
credit:
  observed_by: ESA Euclid and the Euclid Consortium via NASA/IPAC IRSA, ESA Gaia and DPAC, MPC contributors
    and JPL Horizons
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Euclid VIS
  release: Euclid DR1 VIS. UTC times and ICRS coordinates in degrees. Spacecraft vectors are relative to Earth
    in au. The history file has the published MPC time limits on 16 December 2026.
  usage_rules: Public archival measurements. Credit the named surveys, archives and original observers.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and open PRs
  - MPCORB
  - MPC and JPL ephemerides
  - SIMBAD
  - NED
  - VSX
  - VizieR TIC
  - ExoFOP
  - arXiv
  - ADS
  - Zenodo
  - OpenAlex (partial)
  result: 16 December 2026 UTC. I checked names and positions on Skydex, including pending entries, and searched
    the listed catalogues and literature. Stellar cones are limited for moving objects. OpenAlex queries were
    rate limited. The public MPC histories ended in August 2016 and December 2019 with 30 and 13 positions
    respectively. Neither contained a Euclid 273 observation. I excluded 2015 RH278 and 2015 RZ277 because
    David Jiménez Alba already discusses them on Skydex.
reported_to: '[Measurements, 16 December 2026](https://doi.org/10.5281/zenodo.25270679). No MPC submission.'
---

## Evidence

I compared the motion against known orbits, allowed for the spacecraft position and independently measured the individual exposures against Gaia stars. Fitting the historical positions and only the first Euclid position predicted the remaining VIS detections. The old arcs alone leave large uncertainties.

## Measured

[Open the astrometry plot](https://raw.githubusercontent.com/CraigVG/skydex/96eab5685f5b64a7c4a0c16dfad1eb101a2bcc61/findings/assets/euclid-two-known-object-recoveries/figure.png)

2016 OT17 at the centre of the first exposure. ESA Euclid DR1 VIS, observation 66204 via NASA/IPAC IRSA. The points trace the two objects relative to their separate first detections.

The ten positions for 2016 OT17 span 4.743 arcsec on 23–24 December 2023. The eight for 2019 VF72 span 10.637 arcsec on 28 December 2023. The first and last timestamps would span 3,083.74 days and 1,518.44 days respectively, up from 382.98 and 56.98 days.

## Inferred

The proposed identities would connect two short historical arcs to the 2023 images. The two dots show the sight lines at approximate fitted distances of 34.55 and 18 au.

## Confidence

Vetted (checked by two independent AI reviews) for the archival positions and association tests. Both objects already have designations. No MPC submission or acceptance is claimed for these rows.

## Open questions

Independent orbit fits with the spacecraft positions are welcome. An incompatible intermediate observation would count against the proposed identification.

## Left out

The linked deposit includes two more objects also discussed in [David Jiménez Alba’s ecliptic survey](https://skydex.org/euclid-dr1-beta0-13-distant-tnos). These two do not enter this sample.

## Reproduce

Run `python3 findings/code/euclid-two-known-object-recoveries/rebuild.py` from the repository root. The standard-library script calculates the angular separations and time spans from the position and history tables. It does not refit the orbits.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
