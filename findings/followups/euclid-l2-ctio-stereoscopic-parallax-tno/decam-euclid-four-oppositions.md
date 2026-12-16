---
parent: euclid-l2-ctio-stereoscopic-parallax-tno
id: decam-euclid-four-oppositions
title: Earlier DECam detections extend EBL2_548_2366 to four oppositions
kind: follow-up
author: Craig Vander Galien (@CraigVG)
date: '2026-12-16'
summary: David Jiménez Alba measured the simultaneous Euclid and CTIO parallax. Earlier DECam positions extend
  the proposed arc back to 2016.
reproduce:
  command: python3 findings/followups/euclid-l2-ctio-stereoscopic-parallax-tno/code/decam-euclid-four-oppositions/rebuild.py
  files:
  - path: findings/followups/euclid-l2-ctio-stereoscopic-parallax-tno/code/decam-euclid-four-oppositions/astrometry.csv
    label: astrometry.csv
  - path: findings/followups/euclid-l2-ctio-stereoscopic-parallax-tno/code/decam-euclid-four-oppositions/catalog.csv
    label: catalog.csv
  - path: findings/followups/euclid-l2-ctio-stereoscopic-parallax-tno/code/decam-euclid-four-oppositions/rebuild.py
    label: Rebuild the measurements
  data_inputs: The table keeps submitted UTC times, ICRS positions in degrees, coordinate uncertainties in
    arcseconds and station codes. Spacecraft vectors retain their ADES system and centre fields. Craig Vander
    Galien measured the archival extension.
plot:
  mode: scatter
  x_label: Right ascension (deg)
  y_label: Declination (deg)
  invert_y: false
  series:
  - label: EBL2_548_2366
    points:
    - - 1.97749628
      - 5.01933609
    - - 1.97743839
      - 5.01932412
    - - 5.81250564
      - 5.69359749
    - - 5.81249762
      - 5.69356599
    - - 13.12609688
      - 6.07043458
    - - 13.12610905
      - 6.07041474
    - - 13.1260933
      - 6.07034901
    - - 13.12611832
      - 6.07042605
    - - 13.11203703
      - 6.060501
    - - 13.11206854
      - 6.06049112
    - - 13.11213119
      - 6.06047734
    - - 13.11230019
      - 6.06043646
    - - 13.11233387
      - 6.06043052
    - - 13.11243381
      - 6.06040552
    - - 13.1124667
      - 6.06039985
    - - 13.11253118
      - 6.06038582
    - - 13.11284225
      - 6.06031892
    - - 13.11290785
      - 6.06030352
    - - 13.11294255
      - 6.06029696
    - - 13.11311328
      - 6.06026338
---

## Evidence

David Jiménez Alba identified EBL2_548_2366 in contemporaneous Euclid and CTIO data and [reported the parallax](https://doi.org/10.5281/zenodo.25108471). Four CTIO positions on 31 December 2023 agree with his stacked position to within 0.34 arcsec. Independent image reductions recover four earlier nights in 2016–2018. Omitting the strongest night still leaves a stronger combined signal than any of 16 null searches.

## Measured

EBL2_548_2366 (EUC077_0088) · 20 positions · 2026-12-16T04:57:53.323Z · MPC `2026-12-16T04:57:53.323_0000CQ0V`

## Inferred

The 2016–2023 submitted positions support a multi-opposition trans-Neptunian orbit. The longer arc adds time leverage to the parent range measurement.

## Confidence

Vetted (checked by two independent AI reviews) for the linkage evidence. Each proposed identity remains a candidate, submitted to the MPC, not yet designated.

## Left out

I exclude a blended August 2018 night as independent evidence. Weak signals in 2022 and additional analysis frames are outside this submitted table.

## Open questions

Independent imaging at another opposition would test these links. Please compare against a propagated orbit before assigning a new identity.

## Prior work and checks

16 December 2026 UTC. I reviewed this entry and its follow-ups, compared positions, dates and survey identifiers with the submissions, and searched Skydex main and open PRs. The overlap is with David Jiménez Alba’s listed objects. Existing orbit checks used MPCORB and the isolated observations file. OpenAlex was rate limited. Pending identifications may be invisible.

## Data and credit

ESA Euclid and the Euclid Consortium, CTIO Blanco DECam and NOIRLab. The table keeps submitted UTC times, ICRS positions in degrees, coordinate uncertainties in arcseconds and station codes. Spacecraft vectors retain their ADES system and centre fields. Craig Vander Galien measured the archival extension.

## Reporting

Submitted to the MPC on 15–16 December 2026 as part of the archival series. Times above are the MPC acknowledgement times on 16 December UTC. Designation and credit rest with the MPC.

## Reproduce

Run `python3 findings/followups/euclid-l2-ctio-stereoscopic-parallax-tno/code/decam-euclid-four-oppositions/rebuild.py` from the repository root. The script checks station and time uniqueness and rebuilds the submitted arcs. It does not refit orbits or reproduce the parent photometry.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
