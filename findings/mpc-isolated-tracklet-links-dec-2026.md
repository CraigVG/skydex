---
id: mpc-isolated-tracklet-links-dec-2026
name: 16 proposed minor planet identifications
short_description: Survey tracks may connect across years, including a recovery of 2021 XS1
claim: Sixteen proposed identifications link existing MPC tracklets. One is a candidate recovery of the designated
  asteroid 2021 XS1.
claim_type: link
status: candidate
kind: asteroid-links
moving: true
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: solar-orbit
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/mpc-isolated-tracklet-links-dec-2026/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/mpc-isolated-tracklet-links-dec-2026/cutout.webp
  cutout_label: P22rhxk · DECam 2014-08-29 g · N up, E left
  crosshair: true
  fov_arcsec: 18
  scale_label: 18″ field
  figure_caption: P22rhxk at the centre of the field. Dark Energy Survey, DECam, CTIO Blanco, programme 2012B-0001
    via the NOIRLab Astro Data Archive. Exposure 352802, S3. This independent check lies outside the identification
    packet. The plot shows the submitted Catalina and Pan-STARRS tracklets.
coords:
  ra_deg: 79.81008333333332
  dec_deg: 19.595888888888886
  epoch_mjd: 61383.331828000024
identifiers:
- P22s0HS
viewer_data:
  orbits:
  - label: P22s0HS
    a: 2.35662022628587
    e: 0.14811468063418629
    i: 11.071214842841464
    node: 88.00802103926215
    peri: 322.48941919058956
  - label: CF0XL72
    a: 2.621946124577068
    e: 0.23912693418359313
    i: 30.608858652858494
    node: 305.7218753672844
    peri: 232.2673085519791
  - label: CF306H2
    a: 3.1950553910937423
    e: 0.15303812941309286
    i: 26.197103328599265
    node: 258.3899511117261
    peri: 209.80233479780838
  - label: P22rP03
    a: 2.4849884469879955
    e: 0.5571122914587324
    i: 3.2568219406506107
    node: 97.72292021478803
    peri: 14.401979907546208
  - label: CF026J2
    a: 1.9366041712261692
    e: 0.23822886975765548
    i: 18.235749404185963
    node: 249.699840588048
    peri: 136.5817985911422
  - label: P22swu8
    a: 2.25448026069177
    e: 0.2720965503757448
    i: 23.918871233077482
    node: 88.18710309274184
    peri: 283.9928625931618
  - label: P22sidW
    a: 2.653221156943213
    e: 0.10414580368789546
    i: 23.231268502571915
    node: 99.46662183228982
    peri: 356.8011338369858
  - label: P22rJOL
    a: 2.5745382720048786
    e: 0.283056556381168
    i: 29.28130317429202
    node: 273.15189537496076
    peri: 115.54208770624021
  - label: P22tnuo
    a: 2.5492166414395228
    e: 0.18211815896667186
    i: 2.6154488304403882
    node: 154.4511107706503
    peri: 221.58582102903935
  - label: P22rhxk
    a: 3.0909165729575534
    e: 0.18716876311345554
    i: 29.38610747017898
    node: 32.48962910008259
    peri: 9.906749947440426
  - label: C1G4FD5
    a: 3.1983782627834336
    e: 0.25078455731905164
    i: 24.775396147189305
    node: 257.2915909380164
    peri: 77.30324146737678
  - label: CF3RQW2
    a: 2.634753228813486
    e: 0.4033301345427004
    i: 7.967705765792203
    node: 284.25177581760823
    peri: 177.72239415125958
  - label: CF059U2
    a: 1.7992112968066338
    e: 0.08751919182926728
    i: 19.02827336389689
    node: 266.12950957481684
    peri: 168.31301599913272
  - label: CF3RXF2
    a: 1.9970714580908968
    e: 0.20261113904285089
    i: 27.932283017322536
    node: 255.8742132707243
    peri: 108.50111229616499
  - label: 2021 XS1
    a: 1.865201038773394
    e: 0.11108996649620323
    i: 18.889192158520014
    node: 244.53294507132728
    peri: 84.1303098301799
  - label: H501199
    a: 39.51474380227626
    e: 0.29331371235666454
    i: 25.957974185346085
    node: 170.84595784119207
    peri: 145.20120075210497
  el:
    a: 2.35662022628587
    e: 0.14811468063418629
    i: 11.071214842841464
    node: 88.00802103926215
    peri: 322.48941919058956
    M0: 12.90282517562607
    n: 0.2724392479001483
    epoch: 2461354.941529292
  obs_jd: 2461383.831828
batch_count: 16
reproduce:
  command: python3 findings/code/mpc-isolated-tracklet-links-dec-2026/rebuild.py
  files:
  - path: findings/code/mpc-isolated-tracklet-links-dec-2026/astrometry.csv
    label: astrometry.csv
  - path: findings/code/mpc-isolated-tracklet-links-dec-2026/catalog.csv
    label: catalog.csv
  - path: findings/code/mpc-isolated-tracklet-links-dec-2026/rebuild.py
    label: Rebuild the measurements
  data_inputs: MPC ITF tracklet names, observing stations, UTC calendar dates with fractional day and equatorial
    coordinates. Receipt times identify each proposed link. The DOI covers the first fifteen links. The catalogue
    here also identifies the later Subaru link.
credit:
  observed_by: Original MPC observers at the station codes in the attached table, including Pan-STARRS, Catalina,
    DECam and Subaru HSC.
    Subaru HSC T09 tracklets measured and reported by participants in the COIAS citizen-science project
    (https://web-coias.u-aizu.ac.jp/).
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: MPC Isolated Tracklet File
  release: MPC ITF tracklet names, observing stations, UTC calendar dates with fractional day and equatorial
    coordinates. Receipt times identify each proposed link. The DOI covers the first fifteen links. The catalogue
    here also identifies the later Subaru link.
  usage_rules: Public archival measurements. Credit the named surveys, archives and original observers.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and open PRs
  - MPC observations and isolated tracklets
  - MPCORB
  - JPL Small-Body Database
  - Zenodo
  - arXiv
  - OpenAlex (partial)
  result: On 16 December UTC I checked Skydex names, aliases and measured positions against main and open PRs.
    I also checked the MPC receipt and status snapshot. Literature and stellar cone searches are incomplete
    for movers. OpenAlex rate limits and empty TIC responses are inconclusive. All submitted tracklets were
    isolated at submission. Comparison at weak orbits’ own last observation dates revealed 2021 XS1. Public
    catalogues can miss pending links.
reported_to: Submitted to the MPC on 15–16 December 2026. The MPC decides designation and credit. [Files and
  receipts](https://doi.org/10.5281/zenodo.25270138).
---

## Evidence

I fitted candidate tracklets together, tested omitted nights and compared against known and poorly constrained orbits. A control field of known asteroids yielded no mixed identities in 541 recovered links for one search pass. The control field has a different population from the isolated file. A batch-wide false-link rate is unknown.

## Measured

[Open the astrometry plot](https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/mpc-isolated-tracklet-links-dec-2026/figure.png)

P22rhxk at the centre of the field. Dark Energy Survey, DECam, CTIO Blanco, programme 2012B-0001 via the NOIRLab Astro Data Archive. Exposure 352802, S3. This independent check lies outside the identification packet. The plot shows the submitted Catalina and Pan-STARRS tracklets.

The catalogue lists one row per proposed identification. The astrometry table contains the published tracklet measurements. These belong to their observers. The [December release](https://doi.org/10.5281/zenodo.25270138) lists the first 15 groupings. The H501199 proposal followed that deposit at 05:40:32 UTC on 16 December. The MPC acknowledged receipt without issuing an ID.

## Inferred

A common orbit can explain each proposed grouping. Nine tracklets match the orbit of 2021 XS1 when its discovery observations are included. The chart uses the combined fit for that recovery. P22rP03 is a single-apparition near-Earth candidate. H501199 links 92 existing Subaru positions from one season. The sequential submissions suggest the observers were following this object. I claim no observational priority or resonance.

## Confidence

The confidence column concerns internal orbit checks. Vetted means two AI analyses checked the fit independently. Candidate links need an independent recovery. Submitted to the MPC, not yet designated, except for the known 2021 XS1. Acknowledgement does not establish credit.

## Left out

The attached measurement table excludes the already published 2021 discovery observations and additional single nights outside the submitted links. All reported positions are archival. The inconsistent brightness of MHJ1963 weakens photometric support for P22tnuo.

## Open questions

An independent night at the predicted location and rate would test each link. Inconsistent observations or a competing known orbit could overturn a grouping. Follow-up is welcome.

## Reproduce

Run `python3 findings/code/mpc-isolated-tracklet-links-dec-2026/rebuild.py` from the repository root. Python 3 checks coordinates, duplicate observations, counts and time ranges, and recomputes perihelia from the supplied osculating elements. The script does not perform a new dynamical fit. Angles are degrees. The catalogue labels distinguish measured tracks from proposed identities.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

2026-12-16 · Added images of the field and measurements. The reported data and conclusions are unchanged.

2026-12-16 · Added credit for COIAS participants. I checked the COIAS volunteer link lists [Mira-Ao/COIAS_TNO](https://github.com/Mira-Ao/COIAS_TNO) and [dkbk/misc_coias](https://github.com/dkbk/misc_coias). None of the H tracklet IDs used in this entry appeared in either list.
