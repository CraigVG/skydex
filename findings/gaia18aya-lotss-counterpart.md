---
id: gaia18aya-lotss-counterpart
name: Gaia18aya and ILTJ220450.71+400839.0
short_description: A faint radio source lies close to a magnetic binary
claim: A 144 MHz LoTSS source lies 0.73 arcsec from the known polar Gaia18aya. The association is a candidate.
claim_type: link
status: candidate
kind: candidate-radio-counterpart
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-14'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/35fc15c50fdb39adf19031ad623f669ea047071b/findings/assets/gaia18aya-lotss-counterpart/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/35fc15c50fdb39adf19031ad623f669ea047071b/findings/assets/gaia18aya-lotss-counterpart/field.jpg
  cutout_label: unWISE · north up, east left
  crosshair: false
  fov_arcsec: 204.8
  scale_label: 204.8″ field
  figure_caption: Gaia DR4 position and LoTSS DR3 radio offsets. The radio fits share the same image. The offsets
    alone cannot establish a counterpart. Field for context only. unWISE / NASA/JPL-Caltech / D. Lang (Perimeter
    Institute) (CC BY 4.0).
coords:
  ra_deg: 331.21112647
  dec_deg: 40.1440458
identifiers:
- Gaia18aya
- Gaia DR4 1956566510538468224
- ILTJ220450.71+400839.0
viewer_data:
  plot:
    mode: scatter
    x_label: East offset (arcsec)
    y_label: North offset (arcsec)
    invert_y: false
    series:
    - label: Gaia at radio epoch
      points:
      - - 0.0
        - 0.0
    - label: LoTSS catalogue
      points:
      - - 0.5025581196318873
        - 0.5299200000024484
    - label: LoTSS image fit
      points:
      - - 0.5705583996300858
        - 0.6743160000041826
reproduce:
  command: python3 findings/code/gaia18aya-lotss-counterpart/rebuild.py
  files:
  - path: findings/code/gaia18aya-lotss-counterpart/positions.csv
    label: positions.csv
  - path: findings/code/gaia18aya-lotss-counterpart/rebuild.py
    label: Rebuild the measurements
  data_inputs: Gaia DR4 position propagated to 4 September 2023, LoTSS DR3 catalogue and P330+41 field, VLASS
    image checks. Positions are in degrees, offsets in arcseconds.
credit:
  observed_by: ESA Gaia and DPAC, LOFAR Two-metre Sky Survey, ASTRON and NRAO VLASS
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: LoTSS DR3, Gaia DR4 and VLASS
  release: Gaia DR4 position propagated to 4 September 2023, LoTSS DR3 catalogue and P330+41 field, VLASS image
    checks. Positions are in degrees, offsets in arcseconds.
  usage_rules: Public archival measurements. Credit the named surveys, archives and original observers.
known_check:
  date: '2026-12-16'
  sources:
  - Skydex main, follow-ups and open PRs
  - arXiv
  - ADS
  - Zenodo
  - OpenAlex
  - SIMBAD
  - NED
  - VSX
  - VizieR TIC
  - ExoFOP
  result: 16 December 2026 UTC. Gaia18aya is a known polar, discussed in arXiv:2006.08078. LoTSS catalogued
    the radio source. I checked aliases, optical and radio positions, PolarCat, literature and Skydex. No matching
    Skydex association found. OpenAlex was rate limited.
reported_to: not yet
---

## Evidence

The 144 MHz catalogue peak is 0.909 ± 0.122 mJy per beam. A Gaussian fit to the same mosaic gives 0.924 mJy per beam against a local RMS of 0.114. These are two reductions of the same data. Three VLASS epochs show no significant counterpart.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=331.21112647&dec=40.1440458&pixscale=0.4&size=512&layer=unwise-neo7) · [unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/35fc15c50fdb39adf19031ad623f669ea047071b/findings/assets/gaia18aya-lotss-counterpart/figure.png). Gaia DR4 position and LoTSS DR3 radio offsets. The radio fits share the same image. The offsets alone cannot establish a counterpart.

The optical position propagated to the nearest pointing date differs from the radio catalogue by 0.50 arcsec east and 0.53 arcsec north. The fitted radio source is roughly seven arcseconds across at survey resolution.

## Inferred

Only one of 265 PolarCat positions matched within four arcseconds. A local density estimate gives about 0.6% for a compact match this close across that list. The polar comparison was made after the larger search. Many equally close coincidences are expected across that search. A background object remains plausible.

## Confidence

Candidate (passes our checks; needs outside confirmation: a subarcsecond radio position tied to the optical star).

## Left out

No radio pulsation, spectral slope or physical association is established. The figure compares fitted coordinates without implying that the offsets are significant.

## Open questions

Please test the counterpart with higher-resolution radio imaging. A resolved offset from Gaia18aya would reject the association. Radio variability repeating at the binary period would support it.

## Reproduce

Run `python3 findings/code/gaia18aya-lotss-counterpart/rebuild.py` from the repository root. The script projects the catalogue and image-fit positions onto the tangent plane centred on the propagated Gaia position.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
