---
id: euclid-gaia-wide-white-dwarf-pairs
name: 13 candidate wide white dwarf pairs
short_description: Faint stars move alongside nearby white dwarf candidates
claim: Thirteen Euclid sources have motions consistent with nearby Gaia white dwarf candidates. The data do
  not establish binding.
claim_type: link
status: candidate
kind: common-proper-motion-pairs
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/euclid-gaia-wide-white-dwarf-pairs/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/euclid-gaia-wide-white-dwarf-pairs/field.jpg
  cutout_label: Legacy Surveys DR10 · north up, east left
  crosshair: false
  fov_arcsec: 51.2
  scale_label: 51.2″ field
  figure_caption: Gaia primary motions compared with the motion of faint sources measured from Euclid and earlier
    ground images. The line marks equal motion. Field for context only. Legacy Surveys / D. Lang (Perimeter
    Institute) (CC BY 4.0).
coords:
  ra_deg: 66.13025
  dec_deg: -54.92783333333333
identifiers:
- J042431.26-545540.20
- Gaia DR4 4778990563864168448
- WDJ042432.05-545539.23
viewer_data:
  plot:
    mode: scatter
    x_label: Primary motion (mas/yr)
    y_label: Faint source motion (mas/yr)
    invert_y: false
    series:
    - label: East
      points:
      - - -154.167997
        - -153.053099
      - - 49.1012667
        - 48.9062097
      - - -39.4372017
        - -38.5874766
      - - -2.88587955
        - -2.0827726
      - - 8.08130059
        - 9.15379832
      - - 17.9805398
        - 21.1647863
      - - 22.2127702
        - 16.3992429
      - - 24.0678237
        - 24.5021498
      - - 81.3299315
        - 79.7561501
      - - 19.4192583
        - 16.6289526
      - - -1.90735308
        - -3.40344822
      - - 32.4960151
        - 33.6837649
      - - 405.001869
        - 410.868016
    - label: North
      points:
      - - -55.5223873
        - -53.1761403
      - - 47.4288647
        - 46.1234664
      - - -2.68445791
        - -6.64068797
      - - -45.8746184
        - -51.6536943
      - - -28.7440758
        - -29.7339295
      - - -91.3811801
        - -90.2984088
      - - 48.1402535
        - 47.1390728
      - - 31.3338873
        - 32.0910244
      - - 73.6219077
        - 72.500914
      - - 25.6420517
        - 25.7694915
      - - -237.373524
        - -238.658656
      - - 2.98067819
        - 4.51667408
      - - 57.3935615
        - 57.6989638
batch_count: 13
reproduce:
  command: python3 findings/code/euclid-gaia-wide-white-dwarf-pairs/rebuild.py
  files:
  - path: findings/code/euclid-gaia-wide-white-dwarf-pairs/catalog.csv
    label: catalog.csv
  - path: findings/code/euclid-gaia-wide-white-dwarf-pairs/rebuild.py
    label: Rebuild the measurements
  data_inputs: Euclid DR1 VIS and MER via IRSA, Gaia DR4, DELVE DR3, Legacy Surveys DR9 and DECam imaging from
    NOIRLab. The table identifies each source in Euclid, Gaia and NSC DR2.
credit:
  observed_by: ESA Euclid and the Euclid Consortium, ESA Gaia and DPAC, DELVE, DESI Legacy Surveys, DECam and
    NOIRLab
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Euclid, Gaia, DECam
  release: Euclid DR1 VIS and MER via IRSA, Gaia DR4, DELVE DR3, Legacy Surveys DR9 and DECam imaging from
    NOIRLab. The table identifies each source in Euclid, Gaia and NSC DR2.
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
  result: On 16 December UTC I compared both members by name, catalogue number and positions along their motions.
    NSC DR2 lists the faint sources. R. Simon’s Euclid Oddities Track M includes three as candidate white dwarfs.
    Anna and Alex Cao include WDJ034423.51−631711.00 in a Roman infrared study. I found no claim for these
    pairings in the Skydex screen. Some catalogue and OpenAlex requests failed or were limited. Unindexed pairs
    can remain.
reported_to: '[Data release, 16 December 2026](https://doi.org/10.5281/zenodo.25269728)'
---

## Evidence

I compared the motions of faint Euclid sources with those of 7,618 Gaia primaries selected using the white dwarf catalogue of Gentile Fusillo et al. (2021). Earlier ground images and later Euclid positions establish motion across 8.2 to 11.2 years. A second reduction checked the images, including a test that masked the radial strip beside bright stars.

At the original 15-pair cutoff, shifted positions gave 0.19 expected chance pairs per search, rotated motions 0.99 and local shuffles 1.03. These controls probe different errors. They give no individual probability for a given pair.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=66.13025&dec=-54.92783333333333&pixscale=0.1&size=512&layer=ls-dr10) · [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/b02aff1c0049b0c36706e445ac49d01a61a8d8ea/findings/assets/euclid-gaia-wide-white-dwarf-pairs/figure.png). Gaia primary motions compared with the motion of faint sources measured from Euclid and earlier ground images. The line marks equal motion.

The [data release](https://doi.org/10.5281/zenodo.25269728) contains the full sample and exclusions. The attached catalogue gives positions by source name, separations in arcseconds, Gaia parallaxes in milliarcseconds, east and north motions and per-axis errors in milliarcseconds per year. The graph shows both motion components for each primary and faint source.

## Inferred

At the primary distances, projected separations span 380 to 7,528 au. Colour and brightness support a white dwarf interpretation for the faint sources. Some nominal relative speeds exceed the escape speed for an assumed total mass of 1.2 solar masses, with substantial astrometric uncertainty.

## Confidence

Candidate (passes our checks; needs outside confirmation: parallaxes and spectra for the faint sources, then precise relative velocities).

## Left out

Two of the original 15 primaries failed the single-white-dwarf interpretation. Both remain flagged in the release.

## Open questions

Follow-up astrometry is welcome. Incompatible distances would rule out a pair. Relative motion securely above escape speed would rule out binding even at a common distance.

## Reproduce

Run `python3 findings/code/euclid-gaia-wide-white-dwarf-pairs/rebuild.py` from the repository root. Python 3 uses the tabulated motions and parallax to recompute the projected separation in au, motion difference in milliarcseconds per year and speed in km/s. The published control columns summarize the original search.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

2026-12-16 · Added images of the field and measurements. The reported data and conclusions are unchanged.
