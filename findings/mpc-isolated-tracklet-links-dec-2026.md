---
id: mpc-isolated-tracklet-links-dec-2026
name: 21 proposed minor planet identifications
short_description: Three asteroid records now include some or all of the tracks proposed in December.
claim: The MPC records for 2026 VM58, 2013 XS45 and 2026 VO59 include six of six, five of eight and three of four proposed tracklets, respectively. Five further candidate links submitted on 20 December await a decision.
claim_type: link
status: candidate
kind: asteroid-links
uat: [Asteroids, Asteroid dynamics, Main belt asteroids]
moving: true
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: solar-orbit
images:
  cutout: findings/assets/mpc-isolated-tracklet-links-dec-2026/ps1-61569.webp
  cutout_label: 2013 XS45 candidate · Pan-STARRS1 r · 2013-12-12 14:47 UTC · N up, E left
  crosshair: [0.289, 0.733]
  cutouts:
    - src: findings/assets/mpc-isolated-tracklet-links-dec-2026/ps1-61569.webp
      label: 2013 XS45 candidate · PS1 r · 2013-12-12 14:47 UTC · N up, E left
      crosshair: [0.289, 0.733]
    - src: findings/assets/mpc-isolated-tracklet-links-dec-2026/ps1-62723.webp
      label: 2013 XS45 candidate · PS1 r · 2013-12-12 15:04 UTC · N up, E left
      crosshair: [0.764, 0.224]
  fov_arcsec: 16
  scale_label: 16″ field
  figure: findings/assets/mpc-isolated-tracklet-links-dec-2026/arcs.png
  figure_caption: >-
    Pan-STARRS1 3π Survey, GPC1, via STScI. Both r-band frames show the same field,
    north up and east left, with Gaussian smoothing (σ = 0.45″). The crosshairs
    follow a possible match to 2013 XS45. Neither exposure is in the proposal or
    the MPC record. The chart compares the submitted tracks with MPC observations
    on 20 December 2026.
coords:
  ra_deg: 109.5686375
  dec_deg: 20.271094444444444
  epoch_mjd: 56637.58019
identifiers: [P22s0HS, CF0XL72, CF306H2, P22rP03, CF026J2, P22swu8, P22sidW, P22rJOL, P22tnuo, P22rhxk, C1G4FD5, CF3RQW2, CF059U2, CF3RXF2, 2021 XS1, H501199, P22swsY, CF53EC2, P22swsJ, CF443P2, C1JA4T5, 2026 VM58, 2013 XS45, 2026 VO59]
viewer_data:
  orbits_file: findings/code/mpc-isolated-tracklet-links-dec-2026/catalog.csv
batch_count: 21
reproduce:
  command: python3 findings/code/mpc-isolated-tracklet-links-dec-2026/rebuild.py
  files:
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/catalog.csv
      label: Proposed orbits, send times and tracklet counts
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/astrometry.csv
      label: Submitted tracklets and their 573 positions
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/mpc.json
      label: Dated MPC observation and tracklet comparison
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/rebuild.py
      label: Verify positions, designations and counts offline
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/arcs.py
      label: Draw the observation chart with Matplotlib
    - path: findings/code/mpc-isolated-tracklet-links-dec-2026/plates.py
      label: Retrieve and display the two Pan-STARRS1 visits
  data_inputs: >-
    Proposal membership and UTC send times, MPC WAMO, query-identifier, get-obs
    and get-orb on 20 December 2026. The viewer uses the proposal fits, including
    the published discovery arc for the candidate recovery of 2021 XS1.
credit:
  observed_by: >-
    Original observers at the MPC station codes in the table, including Pan-STARRS,
    Catalina Sky Survey, DECam and Subaru HSC. Cutouts from the Pan-STARRS1
    Surveys and the PS1 public science archive at STScI.
  measured_by: >-
    Original observers and survey teams. Participants in COIAS
    (https://web-coias.u-aizu.ac.jp/) measured and reported the Subaru T09 tracks.
  found_by: Craig Vander Galien (@CraigVG) proposed the groupings.
data:
  survey: MPC Isolated Tracklet File and Pan-STARRS1 3π Survey
  release: MPC public astrometry and Pan-STARRS1 3π r-band warps, skycell 1790.019.
  usage_rules: Credit the original observers, survey teams, MPC and STScI.
known_check:
  date: '2026-12-20'
  sources:
    - MPC WAMO, query-identifier, get-obs and get-orb
    - MPEC 2026-Y48
    - MPCORB and JPL Small-Body Database
    - Skydex
  result: >-
    Compared every submitted tracklet against WAMO and the four named objects'
    observation histories. Of the 147 submitted tracklets, 14 appear in the three
    new records. All others, including the proposed additions to 2021 XS1, were
    still isolated. The earlier orbit and public proposal searches cannot rule
    out private or pending identifications.
reported_to: >-
  MPC identification proposals on 15–16 December (16) and 20 December 2026 (5), UTC.
  The MPC acknowledged receipt. The [December deposit](https://doi.org/10.5281/zenodo.25270138)
  covers the first 15 groupings.
---

## Plain-language summary

Surveys often observe an asteroid for just part of one night, creating a short track called a tracklet. Three Minor Planet Center (MPC) records now include tracklets I proposed linking.

## Introduction

I tested whether one orbit could explain separate tracks. The original 16 proposals include a possible recovery of 2021 XS1 and 92 Subaru positions grouped under H501199.

## Methods

I tested fitted orbits against omitted nights and competing known orbits. A control search mixed no identities in 541 recoveries, but its sample differs from this batch. On 20 December I matched observations by station, time and position.

## Results

| Proposal | MPC designation and class | Submitted tracklets included | Publication |
|---|---|---:|---|
| P22rP03 | 2026 VM58 · Amor near-Earth asteroid | 6 of 6 | [MPEC 2026-Y48](https://minorplanetcenter.net/mpec/K26/K26Y48.html), 18 December |
| P22sidW | 2013 XS45 · main belt | 5 of 8 | Pending (`p`) |
| CF059U2 | 2026 VO59 · Mars-crosser | 3 of 4 | Pending (`p`) |

**2013 XS45** also includes four Pan-STARRS1 tracklets from 2017, 2021 and 2025 that I found during review but did not submit. CF6N2P2, P22tAbd and CF83DQ2 remain isolated.

**2026 VO59** includes all three submitted G96 tracklets and two unsubmitted review matches from 2014 and 2020. P22tDCx (F52) remains isolated.

![Observed years and dates for the three asteroids, separating submitted, additional and still isolated tracks](assets/mpc-isolated-tracklet-links-dec-2026/arcs.png)

The MPC acknowledged five more proposals on 20 December. All 24 tracklets remained in its Isolated Tracklet File.

| Proposal | Submitted tracklets in observing order |
|---|---|
| P22swsY | P22swsY, P12sUPM, P22tGHz, CF96XJ2 |
| CF53EC2 | CF53EC2, P12tmpw, CF82WR2, JAN1787, P12tNyk |
| P22swsJ | P22swsJ, P12sUPD, P22tDDT, CF9HRM2 |
| CF443P2 | CF443P2, P22tcSw, CF5MM22, P22tOnY |
| C1JA4T5 | P10x42g, XVBF679, XXAA9D6, C1JA4T5, C1JDMV5, CF86V42, CFAWYY2 |

C1JA4T5 spans seven nights over 10.2 years. Its candidate Mars-crossing orbit has perihelion 1.605 au.

## Discussion

Catalina’s Mt. Lemmon Survey observed 2026 VM58 again as CF93RR2 about 7.7 hours after I sent the proposal. The circular and MPC records do not identify who made these links or show whether the MPC used my submissions. The MPC assigns [discovery credit at numbering](https://minorplanetcenter.net/mpec/K10/K10U20.html).

New observations at the predicted position and speed would test pending links. MHJ1963’s anomalous brightness weakens its association with P22tnuo.

## AI disclosure

Craig Vander Galien directed AI-assisted searches, coding and fit checks. Other models reviewed the analyses. OpenAI Codex prepared this update.

## Corrections

2026-12-16 · Added images of the field and measurements. The reported data and conclusions are unchanged.

2026-12-16 · Added credit for COIAS participants. I checked the COIAS volunteer link lists [Mira-Ao/COIAS_TNO](https://github.com/Mira-Ao/COIAS_TNO) and [dkbk/misc_coias](https://github.com/dkbk/misc_coias). None of the H tracklet IDs used in this entry appeared in either list.

2026-12-20 · Updated three designations, added five submissions and revised the catalogue and figures. Identification credit remains unknown.
