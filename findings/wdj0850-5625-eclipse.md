---
id: wdj0850-5625-eclipse
name: WDJ085047.34−562524.78
short_description: A white dwarf eclipsed for about 17 minutes every 21.8 hours
claim: Eclipses localised to WDJ085047.34−562524.78 recur every 0.90952594 days in a candidate white dwarf and late-M
  dwarf binary.
claim_type: new discovery
status: candidate
kind: eclipsing-white-dwarf-binary
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-06'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/wdj0850-5625-eclipse/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/wdj0850-5625-eclipse/field.jpg
  cutout_label: unWISE · north up, east left
  crosshair: false
  fov_arcsec: 204.8
  scale_label: 204.8″ field
  figure_caption: TESS flux loss around the predicted eclipse minimum. Each bin spans three minutes. Field for
    context only. unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute) (CC BY 4.0).
coords:
  ra_deg: 132.69710166541404
  dec_deg: -56.423404142082006
identifiers:
- WDJ085047.34-562524.78
- Gaia DR3 5304636660443551360
- Gaia DR4 5304636660443551360
- TIC 809291440
summary_rows:
- label: Period
  value: 0.90952594 ± 0.00000080 d
- label: DECam r eclipse
  value: 3.46 ± 0.18 mag
viewer_data:
  plot:
    mode: timeseries
    x_label: Minutes from predicted eclipse
    y_label: Light lost (electrons per second)
    invert_y: false
    series:
    - label: TESS, 200 s exposures
      points:
      - - -48.0
        - 1.624882707251586
        - 0.8909051029455212
      - - -45.0
        - -1.2256626818018237
        - 0.9526890350200972
      - - -42.0
        - 0.6584453045728437
        - 0.9161918184506918
      - - -39.0
        - 1.2663164713927098
        - 0.9731729442337549
      - - -36.0
        - 1.787762972810041
        - 1.068760377796616
      - - -33.0
        - 0.9597086952873543
        - 0.9691206618165131
      - - -30.0
        - 0.5697398983983294
        - 0.962203259800158
      - - -27.0
        - 0.4255455980276181
        - 0.9199624318150103
      - - -24.0
        - -1.1919693414396397
        - 0.959638511281708
      - - -21.0
        - -0.37514039146551525
        - 1.0849203019407248
      - - -18.0
        - 0.7390716088182419
        - 0.9534819938805943
      - - -15.0
        - 2.269165064119708
        - 0.9637710914875104
      - - -12.0
        - 0.6003848345151879
        - 1.0831809202379954
      - - -9.0
        - 1.9056200275963149
        - 0.9507376645458517
      - - -6.0
        - 4.5750526936407026
        - 1.014247785697663
      - - -3.0
        - 3.7244770896538855
        - 1.0187244697511633
      - - 0.0
        - 2.231760540733576
        - 0.9829002925846423
      - - 3.0
        - 2.2347256947649186
        - 1.1076496387155284
      - - 6.0
        - 4.377365137610841
        - 0.9555318903794389
      - - 9.0
        - 0.11064930904514286
        - 0.9079017744525879
      - - 12.0
        - -1.2843062741911384
        - 0.9653536778230682
      - - 15.0
        - -0.024677819120572868
        - 1.009734931126089
      - - 18.0
        - -0.0231784526395265
        - 0.9912450344136255
      - - 21.0
        - -0.2602377086734711
        - 0.9706879974056694
      - - 24.0
        - 1.7696666731873663
        - 0.9089847801912068
      - - 27.0
        - -0.6501546775902755
        - 1.0065608594842326
      - - 30.0
        - -0.4845121924362957
        - 1.0140204011538545
      - - 33.0
        - 0.8750909141260718
        - 0.8497766568057145
      - - 36.0
        - 1.6099497061357835
        - 1.1912878358239058
      - - 39.0
        - -0.060452705421526066
        - 0.9876165713281061
      - - 42.0
        - -0.6450134919455641
        - 1.1169684412233136
      - - 45.0
        - 1.6052947222003042
        - 0.9265101355770639
      - - 48.0
        - -1.020218520199264
        - 1.0430667634734794
reproduce:
  command: python3 findings/code/wdj0850-5625-eclipse/rebuild.py
  files:
  - path: findings/code/wdj0850-5625-eclipse/rebuild.py
    label: Rebuild the measurements
  - path: findings/code/wdj0850-5625-eclipse/tess.csv
    label: tess
  - path: findings/code/wdj0850-5625-eclipse/timing.csv
    label: timing
  data_inputs: TIC 809291440 TESS sectors 62, 63, 89 and 90 for the plotted profile. Separate period estimates use
    ten sectors and ATLAS. DECam exposures 811475 and 811484.
credit:
  observed_by: ESA Gaia/DPAC, NASA TESS and MAST, ATLAS (University of Hawaiʻi and partners), CTIO Blanco/DECam
    via NSF NOIRLab, ESO/VISTA
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Gaia, ATLAS, TESS, DECam and VISTA
  release: Gaia DR4, TESS full-frame images, NSC DR2, NOIRLab imaging, ATLAS forced photometry, VHS DR5
  usage_rules: Public archive measurements. Please credit the named surveys and archives.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and all open pull requests
  - ADS
  - arXiv
  - OpenAlex
  - Zenodo
  - SIMBAD
  - VSX
  - NED
  - VizieR TIC v8.2
  - ExoFOP TOI and CTOI lists
  - Crossref RNAAS
  result: Checked 2026-12-16 UTC by identifiers and coordinates, including 15 arcsec SIMBAD, VSX, NED and ExoFOP
    searches. No matching Skydex claim found. Devine flags a WD plus M dwarf and one dip. No earlier periodic eclipse
    solution found. The VSX type L star nearby has a different Gaia ID.
reported_to: Craig Vander Galien, Research Notes of the AAS, submitted 2026-12-06, AAS84615. No published article
  located in the journal index check.
---

## Evidence

Two faint Gaia G transits led to a search for eclipses. The timing from Gaia and early ATLAS measurements predicted a later ATLAS deficit of 82.9 ± 13.5 µJy across 12 nights. The opposite phase gave only 0.9σ. In ten TESS sectors the white-dwarf-centred aperture lost light in every sector, with a combined 10.4σ signal against at most 1.6σ in 30 off-phase tests.

Two 30-second Blanco DECam r exposures on 2019 January 13 locate the eclipse. Their separation was 13.3 minutes. After matching the point spread functions and calibrating against 21 stars, the residual light was 4.13 ± 0.69% of the initial flux. The difference centroid lies 0.023 arcsec from the propagated Gaia position. A variable 10.5 arcsec away stayed constant.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=132.69710166541404&dec=-56.423404142082006&pixscale=0.4&size=512&layer=unwise-neo7) · [unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/wdj0850-5625-eclipse/figure.png). TESS flux loss around the predicted eclipse minimum. Each bin spans three minutes.

The joint TESS and ATLAS primary minimum is BJD (TCB) = 2460032.11815(42) + 0.90952594(80) E for integer cycle E. Parentheses give formal uncertainties on the final digits. The 200-second TESS data suggest about 17 minutes between first and last contact. The graph tests an earlier prediction from Gaia and ATLAS, before the TESS timing fit.

## Inferred

Pelisoli and Vos (2019) selected an extremely low-mass white dwarf candidate. Vincent et al. (2024) classified the optical spectrum as DA. [Philip Devine’s catalogue](https://doi.org/10.5281/zenodo.24903799) independently flags one dip and a WD plus M dwarf interpretation in its near-infrared table. The periodic eclipses and their localisation are the result reported here.

Outside eclipse VHS DR5 gives J = 17.392 ± 0.031 and Ks = 16.746 ± 0.078 mag (Vega). At 368 ± 13 pc, the companion light after subtracting a white dwarf model is consistent with an M5.5–M6 dwarf on the Pecaut and Mamajek scale.

## Confidence

Vetted (checked by two independent AI reviews) for the measured eclipses. The recurring loss of light is secure. The late-M subtype is a candidate interpretation. Blending with the companion affects single-star estimates of the white dwarf mass.

## Left out

The DECam Y exposure samples ingress and cannot set the full depth. I use only sectors 62, 63, 89 and 90 in the plotted profile to limit time smearing.

## Open questions

Radial velocities and resolved ingress and egress would test the component masses and radii.

## Reproduce

[Data and analysis](https://doi.org/10.5281/zenodo.25270643). Run `python3 findings/code/wdj0850-5625-eclipse/rebuild.py` using Python 3. The script combines the two separate period estimates by inverse variance. It bins the TESS flux deficits in three-minute intervals with a four-scaled-MAD cut. Times are BJD (TCB) minus 2400000.5. The supplied minute offsets use the prediction 57815.10270566413 + 0.9095262843504571 E on that scale. Positive flux deficits indicate lost light.

## AI disclosure

Anthropic Claude Opus 5.5 planned the analysis. OpenAI Codex (GPT-6.2-astra) wrote and ran the search and photometry code. Google Gemini (Gemini 4 Neon) independently reduced the images and checked the literature. OpenAI Codex (GPT-6.3-astra) checked prior reports and prepared the entry and reproduction code. Craig Vander Galien takes responsibility for the analysis and text.

## Corrections

2026-12-16 · Added images of the field and measurements. Clarified the scope of internal checks. The measurements are unchanged.
