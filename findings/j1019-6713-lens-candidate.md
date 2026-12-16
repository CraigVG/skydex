---
id: j1019-6713-lens-candidate
name: J1019+6713
short_description: Three neighbours around a quasar could be additional images of it
claim: J1019+6713 is a candidate gravitationally lensed quasar with an unresolved image configuration.
claim_type: candidate interpretation
status: candidate
kind: gravitational-lens-candidate
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-05'
viewer: figure
images:
  figure: findings/assets/j1019-6713-lens-candidate/figure.png
  survey: auto
  cutout: findings/assets/j1019-6713-lens-candidate/vis.webp
  cutout_label: Euclid DR1 VIS · north up, east left
  crosshair: false
  fov_arcsec: 10.1
  scale_label: 10.1″ field
  figure_caption: The upper traces contain blended light. The lower panel compares joint and separate fits
    at the wavelength predicted from A. The negative peak at G warns of model error.
coords:
  ra_deg: 154.756346
  dec_deg: 67.230702
identifiers:
- J1019+6713
- DR4Gaia101901.743+671350.04
- Gaia DR4 1066171961320745728
- Gaia DR4 1066172034335789696
- DESI 2782233408569352
- TIC 841216224
- TIC 841216226
- WISEA J101901.50+671349.5
- ILTJ101901.50+671349.4
summary_rows:
- label: DESI redshift of A
  value: '2.78384'
- label: Predicted Hβ
  value: 1.840 μm
viewer_data: {}
reproduce:
  command: python3 findings/code/j1019-6713-lens-candidate/analyze.py
  files:
  - path: findings/code/j1019-6713-lens-candidate/19139.csv
    label: NISP DET14 fit pixels
  - path: findings/code/j1019-6713-lens-candidate/19181.csv
    label: NISP DET42 fit pixels
  - path: findings/code/j1019-6713-lens-candidate/analyze.py
    label: Offline fit, controls and figure
  - path: findings/code/j1019-6713-lens-candidate/geometry.json
    label: Trace positions, throughput and product IDs
  - path: findings/code/j1019-6713-lens-candidate/spectrum.csv
    label: Four-component extraction
  - path: findings/code/j1019-6713-lens-candidate/vis.csv
    label: Euclid VIS display samples
  data_inputs: Euclid DR1 MER tile 102159683 and SIR observations 4369 and 4380, Gaia DR4, DESI DR1. https://doi.org/10.5281/zenodo.25269897
credit:
  observed_by: ESA Euclid and the Euclid Consortium via NASA/IPAC IRSA, ESA Gaia and DPAC, DESI Collaboration
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Euclid VIS and NISP, Gaia and DESI
  release: Euclid DR1 MER tile 102159683 and SIR observations 4369 and 4380, Gaia DR4, DESI DR1
  usage_rules: Public archive data. Credit the survey teams and archives. Derived data CC BY 4.0 and code MIT
    on Skydex.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and open PRs
  - SIMBAD
  - NED
  - VizieR TIC v8.2
  - Gaia DR3 and DR4
  - AAVSO VSX
  - TNS bulk list
  - ExoFOP TOI and CTOI lists and TIC records
  - ADS
  - arXiv
  - OpenAlex
  - Zenodo
  - GraL X
  - Dawes et al. 2023
  - Wu et al. 2024
  result: Gaia GravLens already groups two sources. DESI identifies quasar A. NED lists a WISE source here.
    No matching lens proposal found in the checked records. The proposal concerns the interpretation of known
    sources. Search by catalogue identifiers and positions. SIMBAD, VSX, NED and TIC checked within 15 arcsec.
    ADS and OpenAlex broad results were sampled.
reported_to: No formal submission. Evidence shared privately with lens specialists on 7 December 2026.
---

## Evidence

A quasar and three compact neighbours surround extended light in the Euclid image. A is the bright source on the left, B is upper right, C is below centre, and D lies to the right of the extended source G. North is up. DESI gives a secure redshift only for A.

I used A's redshift to predict where hydrogen Hβ would fall in the Euclid slitless spectra. The fitted peak at C stays positive on both detectors. Could A alone have produced it? I injected a broader line at A, shifted it by 20 Å and tried three offsets across the trace. None of the three tests reached the observed C/A ratio. They omit realistic noise, crossing spectra and complex continua.

## Measured

The model fits five peaks at 1.840 μm. In common instrumental units the fitted peaks are A 34 ± 11, B 75 ± 10, C 112 ± 13, D 51 ± 10 and G −36 ± 10. The errors are formal. The C peaks in the two exposures are 87 and 147. C/A is 3.26, compared with a maximum of 0.34 from the A-only injections.

The negative coefficient at G in both frames is a failed control. It shows that the fitted errors miss some uncertainty. Both exposures use RGS180, so the repeated feature does not resolve the overlapping traces independently.

## Inferred

Multiple images of one quasar could account for the arrangement and the feature at C. A physical pair is also possible. Neither the number of images nor the redshift of G is established. An absorber in A's spectrum need not belong to G.

## Confidence

candidate (passes our checks; needs outside confirmation: spatially resolved spectra comparing the broad lines and absorption in A, B, C and D, and a redshift for the proposed deflector G). This is a judgment based on the tests above. No calibrated lens probability is available.

## Left out

The line test uses only the two exposures with useful coverage in this orientation. The other frames do not provide a clean independent view of C. I omitted lens-model masses and time delays because they depend on the unknown deflector redshift and the choice of images.

## Open questions

Compare resolved C IV and C III] profiles and absorption across the four components. A common redshift alone would still allow a pair of quasars. A stellar spectrum at D rules out the four-image interpretation. Stellar spectra or incompatible redshifts at every proposed counterimage would rule out this configuration.

## Prior work and checks

The Gaia DR4 GravLens table and DESI already catalogue constituents. The 16 December 2026 UTC screen found no corresponding claim on Skydex or in the exact-name literature and Zenodo searches. The GraL X, Dawes et al. and Wu et al. VizieR tables returned no position within 60″. The Gaia Focused Product Release table refresh was inconclusive and SLED access was limited. No claim of priority follows.

## Reproduce

Run `python3 findings/code/j1019-6713-lens-candidate/analyze.py` with NumPy, Matplotlib and Pillow. It writes figure.png and the cutouts in the working directory. The [version 1.0 data and report](https://doi.org/10.5281/zenodo.25269897) include the fixed inputs and checksums. The calculation begins with derived measurements. The source archives retain the full observations.

## AI disclosure

Anthropic Claude coordinated the analysis and reviewed the lens interpretation. Google Gemini and OpenAI Codex queried the archives, fitted the images and spectra and tested alternative explanations. Codex repeated the detector fits and prepared the reproducible files and text. Craig Vander Galien takes responsibility for the analysis and this report.

## Corrections

None at initial posting.
