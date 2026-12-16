---
id: catwise-j014857-cold-dwarf-candidate
name: CWISE J014857.62−505203.1
short_description: A faint infrared source moves four arcseconds between CatWISE and Euclid
claim: Eastward motion and a blue Euclid J − H colour make CWISE J014857.62−505203.1 a cold dwarf candidate.
claim_type: new discovery
status: candidate
kind: brown-dwarf-candidate
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-05'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/88bc8736683b8cb9fdc98c494057944393b96ad1/findings/assets/catwise-j014857-cold-dwarf-candidate/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/88bc8736683b8cb9fdc98c494057944393b96ad1/findings/assets/catwise-j014857-cold-dwarf-candidate/field.jpg
  cutout_label: Legacy Surveys DR10 · north up, east left
  crosshair: false
  fov_arcsec: 51.2
  scale_label: 51.2″ field
  figure_caption: Euclid VIS and infrared aperture flux densities for the candidate. The VIS point is consistent
    with zero. Field for context only. Legacy Surveys / D. Lang (Perimeter Institute) (CC BY 4.0).
coords:
  ra_deg: 27.24178338
  dec_deg: -50.86758579
identifiers:
- J014857.62-505203.1
- '-272417833508675857'
- Euclid DR1 J014858.028-505203.31
viewer_data:
  plot:
    mode: scatter
    x_label: Band (VIS, Y, J, H)
    y_label: Flux density (µJy)
    invert_y: false
    series:
    - label: Euclid DR1
      points:
      - - 1
        - -0.001666123746
        - 0.050995077938
      - - 2
        - 1.0792980194
        - 0.21710756421
      - - 3
        - 2.1696853638
        - 0.17971123755
      - - 4
        - 1.2057782412
        - 0.17173539102
reproduce:
  command: python3 findings/code/catwise-j014857-cold-dwarf-candidate/rebuild.py
  files:
  - path: findings/code/catwise-j014857-cold-dwarf-candidate/astrometry.csv
    label: astrometry.csv
  - path: findings/code/catwise-j014857-cold-dwarf-candidate/flux.csv
    label: flux.csv
  - path: findings/code/catwise-j014857-cold-dwarf-candidate/rebuild.py
    label: Rebuild the measurements
  data_inputs: CatWISE2020 motion-fit positions at MJD 57170 and WISE Vega magnitudes. Euclid DR1 MER tile
    102018627, two-FWHM aperture fluxes in microjanskys.
credit:
  observed_by: ESA Euclid and the Euclid Consortium via NASA/IPAC IRSA, WISE and NEOWISE teams, CatWISE team
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: CatWISE2020, Euclid DR1
  release: CatWISE2020 motion-fit positions at MJD 57170 and WISE Vega magnitudes. Euclid DR1 MER tile 102018627,
    two-FWHM aperture fluxes in microjanskys.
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
  result: 16 December 2026 UTC. I checked the moving position and aliases in Skydex, the listed catalogues
    and the literature. I found no matching spectral type. OpenAlex was rate limited and the TIC query was
    inconclusive. On 5 December I also checked the UltracoolSheet, Backyard Worlds and the published tables
    of Domínguez-Tagle et al. and Zheng & Gu. The larger appendix catalogue was unavailable at CDS then.
reported_to: '[Three-source note and data](https://doi.org/10.5281/zenodo.24885084).'
---

## Evidence

The Euclid Y, J and H detections coincide. VIS is consistent with the background. The CatWISE position differs from Euclid in the same general direction as the catalogue motion predicts. Independent W2 epoch fits have large errors.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=27.24178338&dec=-50.86758579&pixscale=0.1&size=512&layer=ls-dr10) · [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/88bc8736683b8cb9fdc98c494057944393b96ad1/findings/assets/catwise-j014857-cold-dwarf-candidate/figure.png). Euclid VIS and infrared aperture flux densities for the candidate. The VIS point is consistent with zero.

The offset is 4.01 arcsec in 9.57 years. The motion components are about +418 east and −30 north in mas per year. J − H is −0.64 AB. W1 − W2 is 1.80 on the Vega scale.

## Inferred

A cold atmosphere could explain these colours. This object has no assigned Euclid NISP spectrum. The two late-T spectra in the linked note belong to other sources.

## Confidence

Vetted (checked by two independent AI reviews) for motion and photometry. Candidate (passes our checks; needs outside confirmation: an infrared spectrum to test the cold dwarf interpretation).

## Left out

Photometry alone cannot identify a subtype, metallicity or distance. The survey image shows the field at a different epoch.

## Open questions

Please check for methane absorption in a near-infrared spectrum. A stellar spectrum incompatible with a cool atmosphere would rule out this interpretation. Another epoch could also test the association.

## Reproduce

Run `python3 findings/code/catwise-j014857-cold-dwarf-candidate/rebuild.py` from the repository root. The script uses the catalogue positions, dates and fluxes to calculate the two motion components and colours. The input tables preserve the signed Euclid identifier as text.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
