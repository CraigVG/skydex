---
id: jades-171147-hidden-galaxy
name: A galaxy hidden in the glare of JADES 171147
short_description: Oxygen and hydrogen lines in the sky beside a Webb target point to a more distant galaxy in the same image.
claim: A compact source 0.44 arcsec north-northwest of JADES 171147 matches emission at redshift 3.0785 in the slit.
claim_type: measurement
status: candidate
kind: galaxy
batch_count: 2
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-25'
viewer: figure
images:
  cutout: null
  fov_arcsec: 2
  survey: jwst
  figure: findings/assets/jades-171147-hidden-galaxy/jades.webp
  figure_caption: The arrows mark the same spot in the Webb F210M image before and after subtraction. The cross marks the centre of the nearer galaxy. Below are two stretches of the spectrum beside it.
coords:
  ra_deg: 53.0555744
  dec_deg: -27.873946
identifiers:
- JADES GOODS-S 171147
- EXCELS 106260
- RUBIES-UDS-137836
- MoM 137836
reproduce:
  command: python3 -I findings/code/jades-171147-hidden-galaxy/check.py
  files:
  - path: findings/code/jades-171147-hidden-galaxy/measurements.csv
    label: Image brightnesses, comparison apertures, line fluxes and search checks
  - path: findings/code/jades-171147-hidden-galaxy/check.py
    label: Recalculate the redshift, colours and line flux comparison
  data_inputs: DAWN JWST Archive NIRSpec spectra, JADES DR5 GOODS-S mosaics and SVO filter curves.
credit:
  observed_by: NASA/ESA/CSA JWST, JADES, program 5997, EXCELS, MoM and RUBIES
  measured_by: Craig Vander Galien with AI assistance
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: JADES, EXCELS, MoM, RUBIES
  release: DJA v4.6, JADES DR4 spectroscopy and DR5 imaging
  usage_rules: Public archival observations. The image uses JADES DR5 and the spectrum uses DJA. Credits below.
known_check:
  date: '2026-12-25'
  sources: [Skydex, JADES DR4, JADES DR5, DJA, SIMBAD, NED, VizieR, arXiv, OpenAlex, DataCite]
  result: >-
    The foreground galaxies are known. Neither alignment was found in the catalogue and literature searches listed here.
    JADES DR5 lists 171147 at the foreground centre and no separate object at the arrow.
    Batch entries, unindexed papers and unpublished work could be missed.
reported_to: No submission.
---

## Evidence

Webb opened a slit on **JADES 171147** in the southern GOODS field. The part of the slit meant to measure the surrounding sky caught light from a more distant galaxy. Its oxygen and hydrogen lines appear together about four detector rows from the target.

The first image check missed it. During review, subtracting the nearer galaxy revealed a compact source **0.44 arcsec north-northwest** of its centre. It stands out in F210M, the filter that catches both oxygen lines.

![The same patch before and after subtraction, with four spectral lines below](assets/jades-171147-hidden-galaxy/jades.webp)

North is up and east is left. The image panels use different brightness scales. The spectrum shows the sum of rows 10–13 after subtracting the local baseline. The target is on row 15.

## Measured

The nearer galaxy has redshift **2.564**. The four lines beside it give about **3.0785**. Redshift measures how much the expansion of the universe has stretched the light.

| Line | Observed wavelength (µm) |
|---|---:|
| Hydrogen Hβ | 1.9832 |
| Oxygen [O III] | 2.0230 |
| Oxygen [O III] | 2.0427 |
| Hydrogen Hα | 2.6775 |

In a circle of radius 0.15″ the source measures **508 ± 78 nJy** in F210M after correcting for light spread by the telescope. The brightest of 49 overlapping comparison circles at the same distance from the centre measures 60 nJy. F210M exceeds F182M by 391 ± 30 nJy and F200W by 233 ± 32 nJy. The errors include changes in the foreground model and its centre. Measuring the colours together cancels much of that uncertainty.

## Inferred

The slit clips the source. The two oxygen lines and Hβ together give **(18.0 ± 1.1) × 10⁻¹⁸ erg s⁻¹ cm⁻²** through the slit. In the same units, the F210M excess over F182M suggests 65 across the source and 18 inside the measured strip. Using F200W instead predicts 29 inside. Shifting the strip by just 0.03″ changes the first prediction to 10–29. The agreement is approximate.

No second image is visible and none is expected for the usual mass estimates. The alignment does not establish strong gravitational lensing.

## A weaker case in EXCELS

Beside **EXCELS 106260** at redshift about 3.98, oxygen and Hα appear at redshift 5.44 in EXCELS and MoM. RUBIES gives weaker hints at the same position. Hβ depends on the background estimate. No separate source is visible in the images.

## Confidence

Both alignments are candidates. Spectra taken with different settings repeat the main lines. Sulfur and helium support the JADES redshift. A seventh proposed line, hydrogen Paβ, is tentative. [Baker et al., Appendix E](https://arxiv.org/abs/2410.14773) discuss a mismatch between the brightness and spectrum of 171147. They do not identify this background galaxy.

## Left out

The search read **99,277 public Webb spectra**. Of these, 13,096 had no usable area 0.30″ to 1.00″ from the target along the slit. The search for alignments focused on 1,200 sightlines with a massive foreground galaxy.

The search missed 2 of 3 known test pairs because they lay too close to the centre. Of 164 artificial lines planted at ten times the noise, 149 triggered the search and 41 passed the stricter screen. Another 5 sightlines remain unresolved. The total number of missed pairs is unknown.

## Open questions

Can a joint fit to the original exposures separate the two galaxies and measure how much light the shutter blocked?

## Reproduce

The [calculator](code/jades-171147-hidden-galaxy/check.py) uses the [measurements](code/jades-171147-hidden-galaxy/measurements.csv). Compare the [JADES spectrum](https://s3.amazonaws.com/msaexp-nirspec/extractions/jades-gds06-v4/jades-gds06-v4_g235m-f170lp_1286_171147.spec.fits) with the [DR5 images](https://jades-survey.github.io/scientists/data.html) at the arrow. At each radius, fit a constant and a sine and cosine of twice the angle, leaving out 50° on either side of the source. The same excess appears in the DAWN images and after matching the image resolution across filters.

NASA/ESA/CSA JWST observations via MAST at STScI. JADES 1286, F210M imaging 5997, EXCELS 3543, MoM 5224 and RUBIES 4233. [DAWN JWST Archive](https://doi.org/10.5281/zenodo.15472354), [JADES imaging](https://arxiv.org/abs/2601.15954), [photometry](https://arxiv.org/abs/2601.15956) and [SVO filter profiles](https://svo2.cab.inta-csic.es/theory/fps/).

## AI disclosure

OpenAI Codex found the line systems and measured the candidates. Google Gemini found the image counterpart during review. Codex checked it with separate code. Claude organised the work. Craig Vander Galien is responsible.
