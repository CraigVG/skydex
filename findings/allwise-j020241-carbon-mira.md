---
id: allwise-j020241-carbon-mira
name: AllWISE J020241.48−763527.2
short_description: A suspected young star shows the spectrum and pulsation of a carbon Mira
claim: SPHEREx absorption and a 326 ± 2 day pulsation identify this catalogued variable as a dusty carbon Mira candidate.
claim_type: candidate reclassification
status: candidate
kind: carbon-mira-variable
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: figure
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/625221116ab685c2910205f521b251e2829a5c5b/findings/assets/allwise-j020241-carbon-mira/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/625221116ab685c2910205f521b251e2829a5c5b/findings/assets/allwise-j020241-carbon-mira/field.jpg
  cutout_label: unWISE · north up, east left
  crosshair: false
  fov_arcsec: 204.8
  scale_label: 204.8″ field
  figure_caption: NEOWISE W1 and W2 visits folded on a 325.75-day cycle. Smaller magnitudes indicate brighter
    light. Field for context only. unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute) (CC BY 4.0).
coords:
  ra_deg: 30.6728637
  dec_deg: -76.5908996
identifiers:
- AllWISE J020241.48-763527.2
- Gaia DR3 4637022786420930688
- Gaia DR4 4637022786420930688
- 2MASS J02024149-7635273
- TIC 50310513
- VSX OID 2772916
summary_rows:
- label: Cycle
  value: 326 ± 2 d
- label: Spectral range tested
  value: 2.4–5.0 µm
viewer_data:
  plot:
    mode: phase
    x_label: Phase at 325.75 days from MJD 58000
    y_label: Vega magnitude
    invert_y: true
    series:
    - label: NEOWISE W1
      points:
      - - 0.007773330069069551
        - 10.1375
        - 0.002389444082417725
      - - 0.08075270778204668
        - 9.975
        - 0.003159646964943111
      - - 0.1144900589102119
        - 10.09
        - 0.003449658212017579
      - - 0.20729699200307827
        - 10.1405
        - 0.002281967252458723
      - - 0.22131100899463685
        - 10.274
        - 0.0030028713699907983
      - - 0.24394562968534217
        - 10.22
        - 0.003575141083009842
      - - 0.32572311387568575
        - 10.3465
        - 0.002984111022446358
      - - 0.342386042486579
        - 10.42
        - 0.002638105301951406
      - - 0.3549169127244882
        - 10.556
        - 0.003343856039999466
      - - 0.44385032535686353
        - 10.641
        - 0.003940772135325849
      - - 0.4663030693322887
        - 10.6035
        - 0.004104970974298258
      - - 0.4730756452494236
        - 10.815
        - 0.004484555675622914
      - - 0.5843683491788072
        - 10.6685
        - 0.0042395957920319275
      - - 0.5997546718342206
        - 10.784
        - 0.002972316480000332
      - - 0.7115514568534174
        - 10.459
        - 0.004396115359075248
      - - 0.7175769694551096
        - 10.569
        - 0.005257098782119687
      - - 0.7944758266768912
        - 10.379
        - 0.002587069427984743
      - - 0.8293714188948602
        - 10.2035
        - 0.00382540738430257
      - - 0.838123267198764
        - 10.127
        - 0.003381686400927417
      - - 0.9001319475978509
        - 10.1095
        - 0.002595206421807748
      - - 0.9625089170376118
        - 9.947
        - 0.004070011960350734
    - label: NEOWISE W2
      points:
      - - 0.007773330069069551
        - 9.082
        - 0.0027080366267398996
      - - 0.08075270778204668
        - 8.969
        - 0.0024575031949557874
      - - 0.1144900589102119
        - 9.072
        - 0.0024147607484128566
      - - 0.20729699200307827
        - 9.1065
        - 0.002281967252458723
      - - 0.22131100899463685
        - 9.234
        - 0.0036701761188779715
      - - 0.24394562968534217
        - 9.153
        - 0.004290169299611429
      - - 0.32572311387568575
        - 9.288499999999999
        - 0.004212862619924876
      - - 0.342386042486579
        - 9.3705
        - 0.0034775024434816316
      - - 0.3549169127244882
        - 9.453
        - 0.00371539559999992
      - - 0.44385032535686353
        - 9.54
        - 0.0029555791014946055
      - - 0.4663030693322887
        - 9.5145
        - 0.002955579101494314
      - - 0.4730756452494236
        - 9.685
        - 0.004829521496824488
      - - 0.5843683491788072
        - 9.563
        - 0.0030525089702632766
      - - 0.5997546718342206
        - 9.666
        - 0.004086935160000374
      - - 0.7115514568534174
        - 9.377
        - 0.004396115359075248
      - - 0.7175769694551096
        - 9.51
        - 0.0032220928019444698
      - - 0.7944758266768912
        - 9.274
        - 0.004527371498973157
      - - 0.8293714188948602
        - 9.158
        - 0.003643245127906994
      - - 0.838123267198764
        - 9.116
        - 0.003381686400927417
      - - 0.9001319475978509
        - 9.0465
        - 0.0029490982065995134
      - - 0.9624084539370674
        - 8.953
        - 0.0027597265696144304
reproduce:
  command: python3 findings/code/allwise-j020241-carbon-mira/rebuild.py
  files:
  - path: findings/code/allwise-j020241-carbon-mira/rebuild.py
    label: Rebuild the measurements
  - path: findings/code/allwise-j020241-carbon-mira/spherex.csv
    label: spherex
  - path: findings/code/allwise-j020241-carbon-mira/sws_fits.csv
    label: sws fits
  - path: findings/code/allwise-j020241-carbon-mira/visits.csv
    label: visits
  data_inputs: IRSA photometry at the listed AllWISE position, detector visits by obs ID and median NEOWISE epochs.
    Gaia source ID above.
credit:
  observed_by: NASA/JPL, Caltech and IPAC teams of SPHEREx and WISE/NEOWISE, ESA Gaia/DPAC and ISO
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: SPHEREx, WISE, Gaia, ISO
  release: SPHEREx DR1 Level 2, NEOWISE-R single exposures, Gaia DR3 and DR4, ISO SWS atlas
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
    searches. No matching Skydex claim found. Marton et al. listed a YSO candidate. VSX lists type L without a period.
    No earlier carbon classification located. Gaia publishes classifier frequencies.
reported_to: not yet
---

## Evidence

[Marton et al. (2016)](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/458/3479) selected this infrared source as a possible young stellar object. Gaia DR3 flags long-period variability. [VSX 2772916](https://www.aavso.org/vsx/index.php?view=detail.top&oid=2772916) lists an irregular variable of type L.

The sharp onset of absorption near 3 µm and the trough near 3.8 µm recur in two SPHEREx visits. I tested 445 ISO SWS templates with the same continuum freedom and an optional water-ice term for every class. The best carbon spectra fit better than the best alternatives by 94 and 145 in χ². The distinction weakens greatly if the 2.40–2.88 µm continuum is removed. These differences compare models with correlated errors and are not detection significances.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=30.6728637&dec=-76.5908996&pixscale=0.4&size=512&layer=unwise-neo7) · [unWISE / NASA/JPL-Caltech / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

Twenty-one visits per band in NEOWISE W1 and W2 give a best sinusoidal period of 325.75 days. The half-year sampling also admits a 413-day peak. The two periods predict opposite directions of brightness change within each SPHEREx visit. Detector 4 repeat measurements less than 0.004 µm apart and more than three days apart faded in 16 of 16 pairs in the first visit and brightened in 15 of 15 in the second. Only the shorter period gets both signs right. Some pairs share exposures.

## Inferred

The spectral features are consistent with HCN and acetylene in a carbon-rich atmosphere. The large, regular pulsation supports a dusty Mira classification. The adopted 326 ± 2 days allows for differences between surveys. Gaia DR4 classifier frequencies independently correspond to 324–328 days.

## Confidence

I consider this a strong candidate reclassification. The classification follows the infrared template comparison and the variability together. The ISO atlas and classes are from Sloan et al. (2003) and Kraemer et al. (2002), with ice profiles from LIDA (Rocha et al. 2022). [Huang et al.](https://arxiv.org/abs/2609.30551) used SPHEREx spectra and variability to study AGB chemistry in the Large Magellanic Cloud.

## Left out

The fit uses the two well-sampled visits over 2.4–5.0 µm. I omit the sparse early visit from the trend test and assign no independent weight to tentative shorter-wavelength molecular features. The star lies in OGLE-IV field MBR163. Unpublished light curves could change the period history.

## Open questions

An independent near-infrared spectrum could distinguish carbon absorption from an oxygen-rich star behind ice. Membership in the Small Magellanic Cloud or the Bridge remains uncertain.

## Reproduce

Run `python3 findings/code/allwise-j020241-carbon-mira/rebuild.py` with NumPy. It fits separate band offsets, sine and cosine terms at a common trial period from 150 to 1,000 days, then checks the slope signs against the aperture photometry. The graph folds the visit medians at the fitted period. The supplied fit table records the best models from each family. The script compares these minima and does not reconstruct the ISO library.

## AI disclosure

Google Gemini selected the source and tested the carbon interpretation. OpenAI Codex independently extracted SPHEREx photometry. Anthropic Claude Opus 5.5 refit the spectra and checked the period ambiguity. OpenAI Codex (GPT-6.3-astra) checked the literature and prepared this entry and reproduction code. Craig Vander Galien takes responsibility for the analysis and text.

## Corrections

2026-12-16 · Added images of the field and measurements. The reported data and conclusions are unchanged.
