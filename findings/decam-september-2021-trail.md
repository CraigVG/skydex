---
id: decam-september-2021-trail
name: DECam trail on 6 September 2021
short_description: A moving trail crossed two detectors in a single night
claim: Thirty-eight DECam positions trace about two hours of motion. The object’s identity and orbit remain
  uncertain.
claim_type: new discovery
status: candidate
kind: single-night-motion
moving: true
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-07'
viewer: solar-orbit
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/84cd0531028c769717f18eb65372944a6571a2c5/findings/assets/decam-september-2021-trail/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/84cd0531028c769717f18eb65372944a6571a2c5/findings/assets/decam-september-2021-trail/cutout.webp
  cutout_label: DECam VR 2021-09-06 · N up, E left
  crosshair: true
  fov_arcsec: 18
  scale_label: 18″ field
  figure_caption: DECam exposure 1029427, S11. Blanco at CTIO, programme 2019A-0337 via the NOIRLab Astro Data
    Archive. The plot shows the southward motion in the 38 retained frames.
coords:
  ra_deg: 355.81306123396433
  dec_deg: -2.342437984552276
  epoch_mjd: 59463.10833672434
identifiers:
- DECam 1029427
- T001
viewer_data:
  dots:
  - - 355.81306123396433
    - -2.342437984552276
    - 1
  - - 355.81311368009557
    - -2.345161974040466
    - 1
  - - 355.81328351978556
    - -2.3479980118133708
    - 1
  - - 355.81334043415865
    - -2.3501798399196456
    - 1
  - - 355.81340009431045
    - -2.353177496623749
    - 1
  - - 355.81351531078815
    - -2.3559233393417087
    - 1
  - - 355.81362392073447
    - -2.35852868482267
    - 1
  - - 355.8136823072606
    - -2.3612049111483313
    - 1
  - - 355.814447230756
    - -2.382447170341796
    - 1
  - - 355.81450778827593
    - -2.385095722568571
    - 1
  - - 355.81462341474787
    - -2.38758126151114
    - 1
  - - 355.81475396179377
    - -2.3903911945830347
    - 1
  - - 355.81480361004077
    - -2.393063317588877
    - 1
  - - 355.8148297811927
    - -2.395672485739429
    - 1
  - - 355.81490372435394
    - -2.3985439844142387
    - 1
  - - 355.814996767735
    - -2.4009064641814435
    - 1
  - - 355.8150373918157
    - -2.4036581062652562
    - 1
  - - 355.8151600739381
    - -2.406386625981778
    - 1
  - - 355.815191778262
    - -2.4089394209826445
    - 1
  - - 355.81537925754753
    - -2.411714106941762
    - 1
  - - 355.81541105405904
    - -2.414255754304155
    - 1
  - - 355.8154954200306
    - -2.4170925412808963
    - 1
  - - 355.8155653951124
    - -2.419637289365081
    - 1
  - - 355.81575465535883
    - -2.4274296316878856
    - 1
  - - 355.8158530274901
    - -2.4303323480113197
    - 1
  - - 355.81594569494104
    - -2.4329353425749525
    - 1
  - - 355.81602785305864
    - -2.435577832528288
    - 1
  - - 355.8162845062265
    - -2.4405999748867093
    - 1
  - - 355.8165191617381
    - -2.4515024716520797
    - 1
  - - 355.81664165782814
    - -2.4540340514736885
    - 1
  - - 355.8167021982769
    - -2.456835676585634
    - 1
  - - 355.81677336580054
    - -2.4594239088501024
    - 1
  - - 355.8168334574177
    - -2.4620861914004077
    - 1
  - - 355.81693456385483
    - -2.464644466469534
    - 1
  - - 355.8170077842632
    - -2.4673218770170147
    - 1
  - - 355.8170809915737
    - -2.4701231558972316
    - 1
  - - 355.81719065883453
    - -2.4727394261979607
    - 1
  - - 355.81730316032684
    - -2.475697219880173
    - 1
  obs_jd: 2459463.6083367243
reproduce:
  command: python3 findings/code/decam-september-2021-trail/rebuild.py
  files:
  - path: findings/code/decam-september-2021-trail/measurements.csv
    label: measurements.csv
  - path: findings/code/decam-september-2021-trail/rebuild.py
    label: Rebuild the measurements
  data_inputs: DECam Community Pipeline exposures at CTIO. The table gives exposure numbers, detector names,
    UTC times, ICRS coordinates in degrees and comparison measurements.
credit:
  observed_by: Blanco DECam observers, programme 2019A-0337 via the NOIRLab Astro Data Archive, ESA Gaia and
    DPAC
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: DECam
  release: DECam Community Pipeline exposures at CTIO. The table gives exposure numbers, detector names, UTC
    times, ICRS coordinates in degrees and comparison measurements.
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
    rate limited. The archival search included known orbits and historical satellite tracks. The T001 label
    occurs in unrelated catalogues. No matching Skydex trajectory was found. The satellite lists have gaps.
reported_to: '[Measurements, 16 December 2026](https://doi.org/10.5281/zenodo.25270681). No MPC submission.'
---

## Evidence

I fitted trails against Gaia-calibrated images as the source crossed from S11 to S5. Templates from other exposures gave a median signal-to-noise ratio of 0.17 at the corresponding positions. A detector defect would not explain the track across detectors.

## Measured

[Open the astrometry plot](https://raw.githubusercontent.com/CraigVG/skydex/84cd0531028c769717f18eb65372944a6571a2c5/findings/assets/decam-september-2021-trail/figure.png)

DECam exposure 1029427, S11. Blanco at CTIO, programme 2019A-0337 via the NOIRLab Astro Data Archive. The plot shows the southward motion in the 38 retained frames.

The 38 retained centroids span 02:36 to 04:40 UTC and give a mean apparent rate of 231.3 arcseconds per hour.

## Inferred

The motion permits both near-Earth and more distant orbits. The dots represent viewing directions on a unit sphere. The display radius is arbitrary. I report no distance or close approach.

## Confidence

Vetted (checked by two independent AI reviews) for the single-night trail. Candidate (passes our checks; needs outside confirmation: a second night of astrometry that identifies the object).

## Left out

Eight exposures were excluded. Neither the ZTF difference images nor TESS produced a secure extension. The adjacent-night DECam footprint did not overlap the sampled paths.

## Open questions

An independent search for archival exposures on the allowed trajectories is welcome. A known object compatible with the measured motion would resolve the identity.

## Reproduce

Run `python3 findings/code/decam-september-2021-trail/rebuild.py` from the repository root. The script fits the two components of the angular velocity and calculates the median template signal to noise.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
