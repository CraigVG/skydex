---
id: webb-three-cluster-fields
name: Three variable points in Webb cluster fields
short_description: One point faded in two steps and two appeared between visits
claim: NIRCam recorded changes at fixed positions in the MACS J0416, MACS J1423 and RXC J0600 fields.
claim_type: archival characterization
status: candidate
kind: transient-candidates
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  figure: findings/assets/webb-three-cluster-fields/figure.webp
  survey: auto
  cutout: findings/assets/webb-three-cluster-fields/j0416.webp
  cutout_label: NIRCam F277W · north up, east left
  crosshair: false
  fov_arcsec: 1.58
  scale_label: 0.30″ bar
  figure_caption: Each row uses one filter. The MACS J1423 difference uses a separate aperture measurement.
    The bottom row shows two independent November visits and one January visit.
coords:
  ra_deg: 64.066185
  dec_deg: -24.1178793
identifiers:
- MACS J0416 flank (64.0661850°, -24.1178793°)
- MACS J1423 (215.9589917°, +24.0921736°)
- RXC J0600 north-east (90.0838723°, -20.1162995°)
viewer_data:
  plot:
    mode: timeseries
    x_label: Visit midpoint (MJD)
    y_label: F277W total flux (nJy)
    invert_y: false
    series:
    - label: MACS J0416 flank
      points:
      - - 59955.8986
        - 15.087
        - 1.071
      - - 59985.48281
        - 6.931
        - 1.403
      - - 60182.76319
        - 0.279
        - 0.933
batch_count: 3
reproduce:
  command: python3 findings/code/webb-three-cluster-fields/rebuild.py
  files:
  - path: findings/code/webb-three-cluster-fields/photometry.csv
    label: photometry.csv
  - path: findings/code/webb-three-cluster-fields/exposures.csv
    label: exposures.csv
  - path: findings/code/webb-three-cluster-fields/rebuild.py
    label: rebuild.py
  data_inputs: Public NIRCam exposure identifiers and estimated total fluxes in nJy. The script checks the
    visit medians and their uncertainties.
credit:
  observed_by: NASA, ESA and CSA via STScI/MAST. CANUCS 1208, PEARLS 1176, PANORAMIC 2514, VENUS 6882 and JWST
    6796.
  measured_by: Craig Vander Galien with AI assistance
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: JWST NIRCam
  release: Public calibrated detector exposures via MAST
  usage_rules: Credit the observing programmes and NASA, ESA, CSA and STScI.
known_check:
  date: '2026-12-25'
  sources:
  - Transient Name Server
  - Skydex
  - DataCite
  - arXiv
  - MAST
  - GLASS
  - CANUCS
  - DJA
  result: No match identified for these changes in the positions and literature checked. The Transient Name Server listed nothing within 10 arcsec of the three positions on 25 December 2026 UTC.
reported_to: No submission.
---

## Evidence

A point near the edge of the MACS J0416 field faded between January and February 2023. By August it was indistinguishable from the background. Two other points were visible in 2026 where earlier images showed no point source. Both NIRCam channels recorded each bright point in multiple exposures.

![Three north-up sequences with flux estimates](assets/webb-three-cluster-fields/figure.webp)

## Measured

Positions are ICRS. Fluxes are estimates of the total point-source light in nanojanskys, with 1σ errors.

* **[MACS J0416](assets/webb-three-cluster-fields/j0416.webp)** (64.0661850°, -24.1178793°). In F277W the flux fell from 15.1 ± 1.1 on 11 January to 6.9 ± 1.4 on 10 February and 0.3 ± 0.9 on 26 August. February exceeds August by 3.95σ.
* **[MACS J1423](assets/webb-three-cluster-fields/j1423.webp)** (215.9589917°, +24.0921736°). Subtracting the 26 February 2023 images from those of 5 March 2026 gives 105.3 ± 5.6 in F150W and 104.3 ± 9.5 in F444W. The point lies 0.56″ southeast of a spiral nucleus.
* **[RXC J0600 north-east](assets/webb-three-cluster-fields/rxc0600.webp)** (90.0838723°, -20.1162995°). F090W gave 1.9 ± 1.5 and 2.4 ± 1.5 on 29 November 2025, then 46.8 ± 2.8 on 16 January 2026. Its approximate 95% motion limit was 6.2 milliarcseconds per hour. [MACS0600-C01](https://skydex.org/macs0600-c01) is 201.2″ away.

## Inferred

A supernova is plausible for either point projected on galaxy light. The J1423 galaxy has a [GLASS](https://archive.stsci.edu/hlsp/glass) redshift of 1.410, also listed by [CANUCS](https://niriss.github.io/data_release1.html). The RXC point has no secure host. A foreground flare, a magnified star and a supernova remain possible.

## Confidence

Candidate variability. The nearby galaxies may be unrelated. No transient has a secure type or distance.

## Left out

A CANUCS detection at the J0416 position may include the transient itself. Direct fits can retain galaxy light. The data do not establish strong magnification.

## Open questions

A repeat outburst would challenge a supernova interpretation. A prior identification at a matching position and date would change the attribution.

The [Transient Name Server](https://www.wis-tns.org/) listed nothing within 10″ of any of the three positions on 25 December 2026 UTC. An unregistered report elsewhere is still possible.

## Reproduce

[Visit totals](code/webb-three-cluster-fields/photometry.csv) use fixed-position stellar profiles with an encircled-energy correction. [Individual estimates](code/webb-three-cluster-fields/exposures.csv) give the median per visit and filter. The [script](code/webb-three-cluster-fields/rebuild.py) checks those medians and the larger of the sky and scatter errors. J1423 difference rows use corrected apertures on registered median stacks with separate sky errors.

Webb data via [MAST](https://mast.stsci.edu/), NASA, ESA, CSA and STScI. CANUCS (1208, Chris Willott), PEARLS (1176, Rogier Windhorst), PANORAMIC (2514, Christina Williams and Pascal Oesch), VENUS (6882, Seiji Fujimoto and Dan Coe) and 6796 (Seiji Fujimoto and John Chisholm). GLASS spectroscopy by Treu et al. and Schmidt et al.

## AI disclosure

OpenAI Codex found and measured the candidates. Google Gemini checked them independently and measured the total fluxes. Claude coordinated the work. Craig Vander Galien is responsible.
