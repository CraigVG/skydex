---
id: sn-2023rve-pre-explosion-source
name: Source at the position of SN 2023rve in NGC 1097
short_description: A red point of light sat where a star later exploded, in Hubble images from 2004 and 2019
claim: Hubble F814W images of 2004 and 2019 show a compact source (24.2 AB in 2019) 7.6 mas from the Type II supernova SN 2023rve in NGC 1097, within a 14 mas position scale. Candidate progenitor; its disappearance has not been shown.
claim_type: candidate
status: candidate
kind: supernova-progenitor-candidate
uat:
- Core-collapse supernovae
- Type II supernovae
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutouts:
  - src: findings/assets/sn-2023rve-pre-explosion-source/f814w-2019.webp
    label: HST ACS F814W · 28 May 2019, before the explosion
  - src: findings/assets/sn-2023rve-pre-explosion-source/f555w-2020.webp
    label: HST WFC3 F555W · 14 Aug 2020, before the explosion
  - src: findings/assets/sn-2023rve-pre-explosion-source/f555w-2024.webp
    label: HST WFC3 F555W · 23 Jun 2024, the supernova
  cutout_label: HST, separate stretches, display smoothing (N up, E left)
  crosshair: false
  fov_arcsec: 0.39
  scale_label: 0.39″ field
  figure: findings/assets/sn-2023rve-pre-explosion-source/figure.webp
  figure_caption: 'The site before and after the explosion, and the same fit beside similar clumps. Data: NASA/ESA Hubble (MAST).'
coords:
  ra_deg: 41.575575
  dec_deg: -30.2395
identifiers:
- SN 2023rve
- Gaia23cmp
- ATLAS23skh
- PS23isu
- NGC 1097
summary_rows:
- label: offset
  value: 7.6 mas
  dim: from the supernova; cautious scale 14 mas
- label: F814W in 2019
  value: 24.21 AB
  dim: 24.21 to 24.33 in three measurements
- label: F555W in 2020
  value: 26.4 to 27.0 AB
  dim: 'fragile: a bright clump is 0.14″ away'
- label: deciding image
  value: public 12 May 2027
  dim: HST programme 18438, F814W, taken 12 Nov 2026
reproduce:
  files:
  - path: findings/code/sn-2023rve-pre-explosion-source/photometry.csv
    label: Photometry by three methods
  data_inputs: HST programmes 9788, 15645, 15654 and 17506 (MAST)
credit:
  observed_by: NASA/ESA Hubble programmes 9788 (PI Ho), 15645 (PI Sand), 15654 (PI Lee, PHANGS-HST) and 17506 (PI Jacobson-Galán)
  measured_by: Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG); HST programme 18438 (Fremling, Das and Qin) inspected the site earlier
data:
  survey: HST ACS and WFC3
  release: Public archive images, MAST
  usage_rules: Public archival data. Credit the observing programmes.
known_check:
  date: '2026-12-24'
  sources:
  - Skydex main and open PRs
  - arXiv
  - OpenAlex
  - DataCite
  - SIMBAD
  - HST and JWST public proposal texts
  result: No earlier report of this source found. HST programme 18438 already inspected the site and lists a pre-supernova limit, so no first inspection is claimed. ATel and full TNS coverage could not be checked.
reported_to: not yet
---

## Plain-language summary

Hubble photographed a red point of light in the galaxy NGC 1097 years before a supernova appeared at the same place in 2023. It may be the star that exploded, but only a new image showing that the point is gone can confirm that.

## Measurement

Archival Hubble Space Telescope images of NGC 1097 show a compact far-red (F814W) source at the position of the Type II supernova SN 2023rve (02h46m18.138s, -30°14′22.20″, J2000, measured on 23 June 2024). Registering the 2019 exposures to the 2024 supernova image places the source 7.6 milliarcseconds (mas) from the explosion. An independent registration with the photometry package DOLPHOT gives 4.0 to 4.3 mas. Adding in quadrature the largest differences between registrations, single frames, models of the surrounding light, and the late optical and ultraviolet positions gives a scale of 14 mas. This is a cautious systematic scale, not a calibrated error.

If sources were spread evenly around the site, an unrelated one brighter than 24.5 AB would fall within 34 mas (2.45 times the 14 mas scale) in 0.02% of cases, and any detected peak in 0.24%. The true chance is higher, because stars cluster in this spiral arm and because several supernovae were searched.

| Observation (UT) | Our fit | DOLPHOT | Empirical PSF |
|---|---:|---:|---:|
| 5 June 2004, F814W, 120 s | 24.00 ± 0.08 (aperture) | 23.88 ± 0.08 | 24.08 ± 0.21 |
| 28 May 2019, F814W, 4 × 538 s | 24.21 (single frames 24.08 to 24.64) | 24.21 ± 0.02 | 24.33 ± 0.03 |
| 14 August 2020, F555W, 3 × 760 to 774 s | 26.46 or 26.97 (two models) | 26.53 ± 0.10 | 26.38 ± 0.09 |

Magnitudes are AB with formal errors. All three columns use the same exposures. DOLPHOT makes 2004 brighter than 2019 by about 0.33 mag, but 2004 is one short frame and its value depends on the treatment of neighbours. Matched two-pixel apertures give 24.00 in 2004 and 24.14 in 2019, and 265 nearby stars scatter by 0.17 mag in the same comparison. Variability is unproven.

**About the figure.** Cutouts are 0.39″ wide, north up, east left, with separate stretches and display smoothing. Crosshairs mark the 2024 optical position. The residual panel shows the 2020 F555W image (red positive, ±2.5σ) after fitting the neighbours with the constrained model and no central source. The histogram uses the same fit at 75 comparison sites beside similar clumps.

## What it means and what is uncertain

**The F555W measurement is fragile.** A bright clump lies 0.14″ away. All three exposures show excess light at the position. In the constrained fit (26.46), 1 of 75 comparison sites with no planted source gave a signal at least as strong, but that fit adds light on average; correcting for this gives 26.77. Allowing modelled neighbours closer to the position (20 mas instead of 80) lowers its formal significance from 11.3 to between 1.9 and 4.6. In a more flexible fit (26.97), 5 of 76 such sites were at least as strong. A compact optical counterpart is plausible, but its brightness is uncertain.

**What it could be.** The source is unresolved in F814W and undetected in the ultraviolet (F275W) in 2020, fainter than 26.9. It is red, with F555W − F814W of about 2.3 to 2.8, unless it faded in the 14.5 months between the two images. If one red supergiant gave all the F814W light, published central distances of 13.6 to 19.7 Mpc and modest dust give an initial mass of 10 to 16 solar masses. Including the errors of the two main distances (13.6 ± 2.0 and 15.4 ± 3.2 Mpc), of the conversion to total luminosity and of the photometry, the range is about 7 to 18.5 solar masses, and more with extra dust around the star. This uses the relation of [Davies & Beasor (2018)](https://arxiv.org/abs/1709.06116), calibrated above 8 solar masses, and distances from Anand et al. (2021, in [Lee et al. 2022](https://doi.org/10.3847/1538-4365/ac1fe5)) and [Rosowsky et al. (2026)](https://arxiv.org/abs/2606.30979). A small cluster dominated by a cool star would also fit. **The source has not been shown to be gone.**

**Earlier work and the deciding image.** Hubble programme [18438](https://www.stsci.edu/hst/phase2-public/18438.pro) (Fremling, Das and Qin) already inspected this site. Its public plan of 29 October 2026 lists "F814W > 25.11 ABMAG (pre-SN local 50% recovery; site source not yet confirmed)", at the SIMBAD ground coordinate, 0.11″ from ours. We therefore claim no first inspection. That programme took a 1440 s F814W image on 12 November 2026, public on 12 May 2027. Comparing it with 2019 can test whether the source has disappeared.

## Data

NASA/ESA Hubble Space Telescope, from MAST. Programmes 9788 (PI Ho) and 15645 (PI Sand) with ACS; 15654 (PI Lee, PHANGS-HST) and 17506 (PI Jacobson-Galán) with WFC3.

The photometry is in the attached table.

## AI disclosure

OpenAI Codex found and measured the source, Google Gemini reviewed it with separate code, and Claude organised the work and edited the text. Craig Vander Galien is responsible for the analysis and interpretation.
