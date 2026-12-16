---
parent: euclid-dr1-cosmos-18-tnos
id: euclid-jwst-second-opposition
title: Earlier imaging of ECOS07 and ECOS01 in COSMOS
kind: follow-up
author: Craig Vander Galien (@CraigVG)
date: '2026-12-16'
summary: David Jiménez Alba reported both 2024 tracks. Euclid 2023 observations and, for ECOS01, JWST imaging
  extend the proposed arcs beyond one year.
reproduce:
  command: python3 findings/followups/euclid-dr1-cosmos-18-tnos/code/euclid-jwst-second-opposition/rebuild.py
  files:
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/euclid-jwst-second-opposition/astrometry.csv
    label: astrometry.csv
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/euclid-jwst-second-opposition/catalog.csv
    label: catalog.csv
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/euclid-jwst-second-opposition/rebuild.py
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
  - label: ECOS07
    points:
    - - 149.76158606
      - 2.49991789
    - - 149.76177449
      - 2.499576
    - - 149.76204458
      - 2.49908782
    - - 149.762264
      - 2.49867948
    - - 149.76228497
      - 2.49864246
    - - 149.76231329
      - 2.49859618
    - - 149.76252479
      - 2.49818126
    - - 149.7625469
      - 2.49810891
    - - 149.76264403
      - 2.49794544
    - - 149.76270269
      - 2.4978324
    - - 149.76272189
      - 2.49779104
    - - 149.76289807
      - 2.49746851
    - - 149.76304782
      - 2.49715787
    - - 149.76332885
      - 2.4965949
    - - 149.76336233
      - 2.49650812
    - - 149.76385483
      - 2.4954116
    - - 150.77329727
      - 2.46111267
    - - 150.77364005
      - 2.46054679
    - - 150.77371161
      - 2.46043439
    - - 150.77400852
      - 2.45991097
    - - 150.77477545
      - 2.45854175
    - - 150.77568848
      - 2.45676832
    - - 150.77628756
      - 2.45548812
    - - 150.77679312
      - 2.45429996
    - - 150.77721245
      - 2.45323667
    - - 150.7776179
      - 2.45209166
    - - 150.7778258
      - 2.45142547
    - - 150.77811861
      - 2.45041273
    - - 150.778275
      - 2.44982634
    - - 150.77852597
      - 2.44867587
    - - 150.77860964
      - 2.44823996
    - - 150.77877008
      - 2.44718891
    - - 150.77888965
      - 2.4461534
  - label: ECOS01
    points:
    - - 150.19158392
      - 2.32276027
    - - 150.19169062
      - 2.32240643
    - - 150.191729
      - 2.32223221
    - - 150.19185853
      - 2.32172829
    - - 150.19192026
      - 2.32145048
    - - 150.19202067
      - 2.32104853
    - - 150.19214474
      - 2.32049571
    - - 150.19232673
      - 2.31967544
    - - 150.19239206
      - 2.31935982
    - - 150.19243783
      - 2.31909414
    - - 150.19248232
      - 2.31883031
    - - 150.19254122
      - 2.3185636
    - - 150.19267861
      - 2.31780057
    - - 150.19287945
      - 2.31647815
    - - 150.19292225
      - 2.31622351
    - - 150.19295732
      - 2.31596103
    - - 150.19301538
      - 2.31543035
    - - 150.19306018
      - 2.31517694
    - - 150.19310849
      - 2.31465083
    - - 150.68540682
      - 1.96000057
    - - 150.68541897
      - 1.95990533
    - - 150.68551381
      - 1.95928387
    - - 150.68563708
      - 1.95856487
    - - 150.6857473
      - 1.95776897
    - - 150.68590143
      - 1.95644266
    - - 150.68607577
      - 1.95432253
    - - 150.68612794
      - 1.95355303
    - - 150.68615884
      - 1.95227428
    - - 150.68615527
      - 1.95163943
    - - 150.68613568
      - 1.95017736
    - - 150.68608013
      - 1.94890294
    - - 150.68602388
      - 1.9483289
    - - 150.68589839
      - 1.94702441
    - - 150.68572804
      - 1.94574806
    - - 150.05506677
      - 2.26227717
    - - 150.05503327
      - 2.26227792
    - - 150.05497965
      - 2.2622782
    - - 150.05494921
      - 2.26227828
    - - 150.05487341
      - 2.2622835
    - - 150.054843
      - 2.26228715
    - - 150.0547894
      - 2.2622869
    - - 150.05475643
      - 2.26228777
    - - 150.00169686
      - 2.26605105
    - - 150.00092791
      - 2.26612817
    - - 150.00088545
      - 2.26612872
    - - 150.00083085
      - 2.26613872
    - - 150.00078954
      - 2.26614245
    - - 150.00070715
      - 2.26614759
    - - 150.00066546
      - 2.26615056
    - - 150.00060653
      - 2.26615915
    - - 150.00057183
      - 2.26616335
---

## Evidence

David Jiménez Alba reported ECOS07 and ECOS01 in the 2024 COSMOS search. The 2024 stacks and individual exposures agree in shared VIS visits. Separate reductions of the earlier Euclid data recover both tracks. JWST NIRCam short-wavelength frames independently recover ECOS01 near the predicted positions in December 2023 and January 2024.

## Measured

ECOS07 (EUCC0013) · 33 positions · 2026-12-16T05:00:41.803Z · MPC `2026-12-16T05:00:41.803_0000CQ0X`

ECOS01 (EUCC0014) · 51 positions · 2026-12-16T05:00:46.369Z · MPC `2026-12-16T05:00:46.369_0000CQ0Y`

## Inferred

These proposed associations connect two Euclid seasons. They reduce the range of possible orbits. No dynamical class or size follows from this comparison.

## Confidence

Vetted (checked by two independent AI reviews) for the linkage evidence. Each proposed identity remains a candidate, submitted to the MPC, not yet designated.

## Left out

Only the submitted astrometry is included. I claim no JWST detection of ECOS07 and no extension for the other COSMOS objects.

## Open questions

Independent imaging at another opposition would test these links. Please compare against a propagated orbit before assigning a new identity.

## Prior work and checks

16 December 2026 UTC. I reviewed this entry and its follow-ups, compared positions, dates and survey identifiers with the submissions, and searched Skydex main and open PRs. The overlap is with David Jiménez Alba’s listed objects. Existing orbit checks used MPCORB and the isolated observations file. OpenAlex was rate limited. Pending identifications may be invisible.

## Data and credit

ESA Euclid and the Euclid Consortium, NASA, ESA and CSA JWST, COSMOS-Web (program 1727), STScI and MAST. The table keeps submitted UTC times, ICRS positions in degrees, coordinate uncertainties in arcseconds and station codes. Spacecraft vectors retain their ADES system and centre fields. Craig Vander Galien measured the archival extension.

## Reporting

Submitted to the MPC on 15–16 December 2026 as part of the archival series. Times above are the MPC acknowledgement times on 16 December UTC. Designation and credit rest with the MPC.

## Reproduce

Run `python3 findings/followups/euclid-dr1-cosmos-18-tnos/code/euclid-jwst-second-opposition/rebuild.py` from the repository root. The script checks station and time uniqueness and rebuilds the submitted arcs. It does not refit orbits or reproduce the parent photometry.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
