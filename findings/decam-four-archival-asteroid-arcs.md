---
id: decam-four-archival-asteroid-arcs
name: Four DECam asteroid arcs
short_description: Archival images trace two near-Earth candidates and two other asteroids
claim: DECam astrometry supports four proposed asteroid tracks, including two near-Earth candidates and a possible
  Trojan link to Subaru observations.
claim_type: link
status: candidate
kind: archival-asteroid-astrometry
moving: true
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: solar-orbit
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/1ec1a3d6d5c86cf7c1f2fcac50654adec4988396/findings/assets/decam-four-archival-asteroid-arcs/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/1ec1a3d6d5c86cf7c1f2fcac50654adec4988396/findings/assets/decam-four-archival-asteroid-arcs/cutout.webp
  cutout_label: H500687 · DECam 2018-09-05 g · N up, E left
  crosshair: true
  fov_arcsec: 18
  scale_label: 18″ field
  figure_caption: H500687 at the centre of the field. DECam, CTIO Blanco, programme 2014B-0404 via the NOIRLab
    Astro Data Archive. Exposure 768978, S28. This later measurement was used in the combined fit. Only the
    2015 DECam positions shown in the plot are in the submitted packet.
coords:
  ra_deg: 357.50822
  dec_deg: -5.681635
  epoch_mjd: 59814.32120197918
identifiers:
- T000
viewer_data:
  orbits:
  - label: T000
    a: 2.6176810744422476
    e: 0.6928064615883002
    i: 10.915859032043352
    node: 339.33753059876335
    peri: 273.3335177248059
  - label: CVG22A1
    a: 1.894547213149526
    e: 0.48689285181695546
    i: 5.192868559943052
    node: 329.66124639450345
    peri: 327.2098057503384
  - label: H500687
    a: 5.106531000444692
    e: 0.0210859679189414
    i: 4.326849836148685
    node: 214.02636878244542
    peri: 301.9219715611791
  - label: CVG14B
    a: 1.9767186855562469
    e: 0.11887167959083603
    i: 23.786979318308504
    node: 174.25598339728623
    peri: 258.3324258643348
  el:
    a: 2.6176810744422476
    e: 0.6928064615883002
    i: 10.915859032043352
    node: 339.33753059876335
    peri: 273.3335177248059
    M0: 14.840373578953699
    n: 0.2327174632633901
    epoch: 2459814.8679469214
  obs_jd: 2459814.821201979
batch_count: 4
reproduce:
  command: python3 findings/code/decam-four-archival-asteroid-arcs/rebuild.py
  files:
  - path: findings/code/decam-four-archival-asteroid-arcs/astrometry.csv
    label: astrometry.csv
  - path: findings/code/decam-four-archival-asteroid-arcs/catalog.csv
    label: catalog.csv
  - path: findings/code/decam-four-archival-asteroid-arcs/rebuild.py
    label: Rebuild the measurements
  data_inputs: NOIRLab Astro Data Archive, DECam W84. Subaru Hyper Suprime-Cam T09 positions from the MPC ITF
    support H500687. The data release includes individual observing credits and submission identifiers.
credit:
  observed_by: CTIO Blanco DECam teams, including the DEEP survey, and Subaru HSC observers credited in the
    MPC records.
    Subaru HSC T09 tracklets measured and reported by participants in the COIAS citizen-science project
    (https://web-coias.u-aizu.ac.jp/).
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: DECam and Subaru HSC
  release: NOIRLab Astro Data Archive, DECam W84. Subaru Hyper Suprime-Cam T09 positions from the MPC ITF support
    H500687. The data release includes individual observing credits and submission identifiers.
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
    for movers. OpenAlex rate limits and empty TIC responses are inconclusive. Tests included MPCORB, weak-orbit
    comparisons at the dates of observation and the isolated tracklet file. H500687 uses existing Subaru positions.
    No claim of priority.
reported_to: Submitted to the MPC on 15–16 December 2026. The MPC decides designation and credit. [Files and
  receipts](https://doi.org/10.5281/zenodo.25270138).
---

## Evidence

Separate image reductions and fits support the tracks. T000 was recovered on two additional nights. CVG22A1 has only five hours of submitted data. CVG14B appears on three nights. For H500687, the joint fit links DECam to Subaru. Fitting only the seven submitted DECam positions would not establish that link.

## Measured

[Open the astrometry plot](https://raw.githubusercontent.com/CraigVG/skydex/1ec1a3d6d5c86cf7c1f2fcac50654adec4988396/findings/assets/decam-four-archival-asteroid-arcs/figure.png)

H500687 at the centre of the field. DECam, CTIO Blanco, programme 2014B-0404 via the NOIRLab Astro Data Archive. Exposure 768978, S28. This later measurement was used in the combined fit. Only the 2015 DECam positions shown in the plot are in the submitted packet.

The [December release](https://doi.org/10.5281/zenodo.25270138) includes the MPC packets. The companion table preserves their station codes, UTC times and positions. It has 9 T000, 12 CVG22A1, 7 H500687 and 14 CVG14B measurements. Positional errors are in arcseconds.

## Inferred

The T000 and CVG22A1 orbits pass within 1.3 au of the Sun. The H500687 joint fit is consistent with a Jupiter Trojan. The chart shows nominal fits and cannot predict accurate present-day positions for short arcs.

## Confidence

Vetted (checked by two independent AI reviews) for the tracks. The proposed identities are candidates, submitted to the MPC, not yet designated. There is no calibrated false-positive rate for this heterogeneous set.

## Left out

No alert or impact assessment follows. The proposed extra ZTF night for CVG22A1 is outside the packet. Only the seven measured 2015 positions for H500687 are tabulated here. The chart uses 29 positions including other epochs for that object.

## Open questions

Follow-up astrometry in another season could separate these trajectories from competing solutions. A longer arc would test the Trojan interpretation.

## Reproduce

Run `python3 findings/code/decam-four-archival-asteroid-arcs/rebuild.py` from the repository root. Python 3 checks coordinates, duplicate observations, counts and time ranges, and recomputes perihelia from the supplied osculating elements. The script does not perform a new dynamical fit. Angles are degrees. The catalogue labels distinguish measured tracks from proposed identities.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.

2026-12-16 · Added credit for COIAS participants. I checked the COIAS volunteer link lists [Mira-Ao/COIAS_TNO](https://github.com/Mira-Ao/COIAS_TNO) and [dkbk/misc_coias](https://github.com/dkbk/misc_coias). None of the H tracklet IDs used in this entry appeared in either list.
