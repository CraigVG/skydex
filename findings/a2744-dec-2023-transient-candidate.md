---
id: a2744-dec-2023-transient-candidate
name: Brief point of light in the Abell 2744 field, December 2023
short_description: A point of light appeared within four days in Webb images of the galaxy cluster Abell 2744 and was gone the next autumn
claim: NIRCam recorded a stationary point source at RA 3.578471, Dec -30.358514 on 10 December 2023 (F090W 98 ± 3 nJy) that was undetected on 5 and 6 December. Candidate transient; its nature and distance are unknown.
claim_type: candidate
status: candidate
kind: transient-candidate
uat:
- Transient sources
- Galaxy clusters
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutouts:
  - src: findings/assets/a2744-dec-2023-transient-candidate/before.webp
    label: JWST NIRCam F090W · 5 Dec 2023
  - src: findings/assets/a2744-dec-2023-transient-candidate/during.webp
    label: JWST NIRCam F090W · 10 Dec 2023
  cutout_label: JWST NIRCam F090W, same stretch (N up, E left)
  crosshair: true
  fov_arcsec: 3.2
  scale_label: 3.2″ field
  figure: findings/assets/a2744-dec-2023-transient-candidate/figure.webp
  figure_caption: F090W before, during and ten months after (each panel 1.8″ wide), and the core flux at the same position. NASA/ESA/CSA/STScI.
coords:
  ra_deg: 3.578471
  dec_deg: -30.358514
identifiers:
- Abell 2744 field, 3.578471 -30.358514
summary_rows:
- label: F070W
  value: 73 ± 6 nJy
  dim: 10 minus 5 December 2023, corrected aperture
- label: F090W
  value: 98 ± 3 nJy
  dim: 10 minus 5 December 2023, corrected aperture
- label: F356W
  value: 35 ± 9 nJy
  dim: second detector, taken at the same time
- label: 6 December, F090W
  value: -2.7 ± 3.3 nJy
  dim: core fit, 3.96 days before the first F090W detection
- label: motion
  value: < 16.3 mas
  dim: in 4.55 hours, about 99.7%, separate filter offsets allowed
reproduce:
  files:
  - path: findings/code/a2744-dec-2023-transient-candidate/photometry.csv
    label: Flux in every JWST and HST visit covering the position
  data_inputs: JWST programmes 3516 and 6434 and the other programmes listed in the table (MAST)
credit:
  observed_by: 'NASA, ESA and CSA via STScI/MAST: ALT programme 3516 (Rohan P. Naidu, Jorryt Matthee), SAPPHIRES programme 6434 (Eiichi Egami) and the other programmes in the table'
  measured_by: Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: JWST NIRCam
  release: Public calibrated detector exposures, MAST
  usage_rules: Public archival data. Credit the observing programmes.
known_check:
  date: '2026-12-24'
  sources:
  - Transient Name Server
  - Skydex
  - arXiv
  - DataCite
  - Zenodo
  result: The Transient Name Server listed nothing within 10 arcsec on 25 December 2026 UTC. PLATE (arXiv 2608.20781) searched this field in F444W, found a different supernova candidate and announced further work, so its team may know of this one. Candidate N1 (Zenodo 25613441, November 2026) is at another position.
reported_to: not yet
---

## Plain-language summary

In December 2023 the Webb telescope photographed the galaxy cluster Abell 2744 several times in one week. A point of light that was missing on 5 and 6 December shone on 10 December, and it had gone, or nearly so, when Webb looked again in October 2024. It may be a star far behind the cluster, briefly magnified by the cluster's gravity, or a faint explosion. The data cannot tell these apart.

## Measurement

The point is at RA 3.578471°, Dec -30.358514° (ICRS). It is present in all 30 exposures taken there on 10 December 2023, over 4.7 hours, on two NIRCam detectors. Changes from 5 to 10 December, in nanojanskys with 1σ statistical errors:

| Filter | Corrected aperture | Core fit |
|---|---:|---:|
| F070W | 73 ± 6 | 62 ± 2 |
| F090W | 98 ± 3 | 89 ± 2 |
| F356W | 35 ± 9 | 31 ± 6 |

The core fit uses the central pixels alone and runs lower. On 6 December F090W gave -2.7 ± 3.3 nJy, and the first F090W detection followed 3.96 days later. On 21 October 2024 only an uncertain 3.8 ± 1.4 nJy remained above the 5 December level. There are no F090W images in between, so the duration is unknown.

Against 27 field sources the point did not move measurably in 4.55 hours. The approximate 99.7% limit is 7.6 milliarcseconds, or 16.3 if each filter may have its own offset.

## What it means and what is uncertain

The fast rise and the steady position favour a distant transient over a moving object. The cluster strongly magnifies light close to its critical curves. Within 0.5 arcsecond of the point, [Bergamini et al.](https://www.fe.infn.it/astro/lensing/A2744_Bergamini23/) predict such a curve for source redshifts 0.751 to 0.922, and [UNCOVER v2](https://jwst-uncover.github.io/DR4.html#LensingMaps) for 0.992 to 1.219. The two ranges do not overlap. A young supernova behind the cluster or a faint explosion inside it could also explain the light. There is no secure host galaxy, redshift or second image.

[PLATE](https://arxiv.org/abs/2608.20781) searched this field in F444W and announced more work, including possible lensed stars. [Candidate N1](https://doi.org/10.5281/zenodo.25613441), seen in November 2026, is at another position. No claim to be first is made.

A new deep image would show whether the point returns, as a magnified star might, and whether something faint lies underneath.

## Data

NASA, ESA and CSA via STScI/MAST: [ALT programme 3516](https://arxiv.org/abs/2410.01874), led by Rohan P. Naidu and Jorryt Matthee, and SAPPHIRES programme 6434, led by Eiichi Egami. The attached table lists every other Webb and Hubble visit used, with programme numbers. Its "context" columns are local aperture measurements, "core" columns are central-pixel fits, "ap3" columns are aperture changes, and depths are three times the noise.

## AI disclosure

OpenAI Codex found and measured the candidate. Google Gemini reviewed it with separate code. Claude organised the work. Craig Vander Galien is responsible.
