---
id: euclid-transient-pair
name: Two variable sources in Euclid VIS
short_description: One source brightened in two days and another faded over six months
claim: Euclid images show opposite brightness changes in two point sources without secure host identifications.
claim_type: archival characterization
status: candidate
kind: transient-candidates
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/7834a9ed850c40f321e52cf4bd8ce86e60ebfb5a/findings/assets/euclid-transient-pair/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/7834a9ed850c40f321e52cf4bd8ce86e60ebfb5a/findings/assets/euclid-transient-pair/field.jpg
  cutout_label: Legacy Surveys DR10 · north up, east left
  crosshair: false
  fov_arcsec: 51.2
  scale_label: 51.2″ field
  figure_caption: Euclid DR1 VIS changes under different selections of the same exposures. Positive values indicate
    fading. The field shows the position of sr2_077. Field for context only. Legacy Surveys / D. Lang (Perimeter
    Institute) (CC BY 4.0).
coords:
  ra_deg: 19.2502725
  dec_deg: -52.8563312
identifiers:
- '-192502724528563311'
- '-667446413358102764'
viewer_data:
  plot:
    mode: scatter
    x_label: Time between visits (days)
    y_label: Change in VIS (mag)
    invert_y: false
    series:
    - label: sr2_077
      points:
      - - 1.9330359896994196
        - -0.18620942413913033
      - - 1.9453739755335846
        - -0.22808772911298192
    - label: sr2_073
      points:
      - - 193.50934537505964
        - 1.7251244443129718
      - - 193.5031763822626
        - 1.7281862140989281
      - - 193.509345363389
        - 1.786440951126705
batch_count: 2
reproduce:
  command: python3 findings/code/euclid-transient-pair/rebuild.py
  files:
  - path: findings/code/euclid-transient-pair/catalog.csv
    label: catalog.csv
  - path: findings/code/euclid-transient-pair/changes.csv
    label: changes.csv
  - path: findings/code/euclid-transient-pair/n395.csv
    label: n395.csv
  - path: findings/code/euclid-transient-pair/rebuild.py
    label: Rebuild the measurements
  data_inputs: Euclid DR1 source identifiers and VIS differential photometry. Changes are second minus first
    in magnitudes, dt in days and common the number of shared comparison stars. The DECam N395 file identifies
    the original exposure.
credit:
  observed_by: ESA Euclid and the Euclid Consortium via NASA/IPAC IRSA, DECam on the CTIO Blanco telescope
    via the NOIRLab Astro Data Archive
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Euclid DR1 VIS and NISP, DECam
  release: Euclid DR1 source identifiers and VIS differential photometry. Changes are second minus first in
    magnitudes, dt in days and common the number of shared comparison stars. The DECam N395 file identifies
    the original exposure.
  usage_rules: Public archival measurements. Credit the named surveys, archives and original observers.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main and open PRs
  - TNS
  - SIMBAD
  - NED
  - VSX
  - TIC and ExoFOP
  - ADS
  - arXiv
  - OpenAlex (limited)
  - Zenodo
  result: 16 December UTC. Source IDs, sky positions and aliases checked on Skydex, the listed catalogues and
    literature. No TNS source within two arcminutes in the 16 December public table. SN 2024yyq was recovered
    as a control. No matching Skydex event found. OpenAlex rate limited. The southern fields have limited ZTF
    coverage.
reported_to: No TNS submission.
---

## Evidence

I compared matched Euclid exposures using reference stars present at both visits. DECam detected sr2_077 in N395 only 0.15 arcsec from the Euclid position 7.87 hours before the first VIS midpoint. The second source has a nearby galaxy 3.6 arcsec away, with a substantial chance of coincidence.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=19.2502725&dec=-52.8563312&pixscale=0.1&size=512&layer=ls-dr10) · [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/7834a9ed850c40f321e52cf4bd8ce86e60ebfb5a/findings/assets/euclid-transient-pair/figure.png). Euclid DR1 VIS changes under different selections of the same exposures. Positive values indicate fading. The field shows the position of sr2_077.

At 19.2502725°, −52.8563312°, sr2_077 brightened by 0.228 mag in 1.945 days in the clean short exposures. At 66.7446414°, −35.8102764°, sr2_073 faded by 1.728 mag in 193.503 days in the clean long exposures. The graph compares alternate reductions, which share the same visits.

## Inferred

Either source could have a faint underlying host or could vary repeatedly. Two epochs do not determine a transient type.

## Confidence

Candidate (passes our checks; needs outside confirmation: late imaging through the same filters to test for persistent light or another episode).

## Left out

For sr2_077 no first-visit long exposure had an entirely clean core. Including those flagged measurements gives a 0.186 mag rise. I assign no temperature, secure host, redshift or supernova classification.

## Open questions

Deep VIS imaging at the same positions could reveal a persistent stellar source, a faint galaxy or another outburst. Please report repeat variability or earlier detections.

## Reproduce

Run `python3 findings/code/euclid-transient-pair/rebuild.py` from the repository root. Python reads the differential aperture measurements for each duration and mask selection, converts changes to flux ratios and reports the DECam separation. It does not redo the image reduction.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
