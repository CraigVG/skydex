---
id: euclid-nsc-cool-white-dwarf-candidate
name: NSC 141665_4335 and 141665_9027
short_description: Two catalogue tracks point to one cool white dwarf candidate
claim: Motion and optical to infrared colours favour a cool white dwarf interpretation for a known moving source.
claim_type: new discovery
status: candidate
kind: cool-white-dwarf-candidate
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-15'
viewer: data-plot
images:
  figure: https://raw.githubusercontent.com/CraigVG/skydex/52662b1c8a674d55003cc32c29127dc306e7a317/findings/assets/euclid-nsc-cool-white-dwarf-candidate/figure.png
  survey: auto
  cutout: https://raw.githubusercontent.com/CraigVG/skydex/52662b1c8a674d55003cc32c29127dc306e7a317/findings/assets/euclid-nsc-cool-white-dwarf-candidate/field.jpg
  cutout_label: Legacy Surveys DR10 · north up, east left
  crosshair: false
  fov_arcsec: 51.2
  scale_label: 51.2″ field
  figure_caption: DECam and Euclid DR1 magnitudes of the moving source. Adjacent points are different bands.
    Field for context only. Legacy Surveys / D. Lang (Perimeter Institute) (CC BY 4.0).
coords:
  ra_deg: 68.3857449
  dec_deg: -26.361868
identifiers:
- NSC DR2 141665_4335
- NSC DR2 141665_9027
- Euclid DR1 -683857448263618679
viewer_data:
  plot:
    mode: scatter
    x_label: Band index (g, r, i, z, Y, J, H)
    y_label: Magnitude (AB)
    invert_y: true
    series:
    - label: DECam and Euclid
      points:
      - - 1
        - 23.138292696494748
      - - 2
        - 21.94079220493395
      - - 3
        - 21.57623765973191
      - - 4
        - 21.394709414992413
      - - 5
        - 21.40267856441351
      - - 6
        - 21.448371835728757
      - - 7
        - 21.837548867418004
reproduce:
  command: python3 findings/code/euclid-nsc-cool-white-dwarf-candidate/rebuild.py
  files:
  - path: findings/code/euclid-nsc-cool-white-dwarf-candidate/motion.csv
    label: motion.csv
  - path: findings/code/euclid-nsc-cool-white-dwarf-candidate/photometry.csv
    label: photometry.csv
  - path: findings/code/euclid-nsc-cool-white-dwarf-candidate/rebuild.py
    label: Rebuild the measurements
  data_inputs: Euclid DR1 MER and VIS, NOIRLab DECam griz imaging and NSC DR2. The motion row uses mas/year
    for proper motions, arcseconds for the held-out positional error and MJD for times.
credit:
  observed_by: ESA Euclid and the Euclid Consortium, NOIRLab, DECam observers and NSC DR2 (Nidever et al.)
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Euclid, DECam and NSC
  release: Euclid DR1 MER and VIS, NOIRLab DECam griz imaging and NSC DR2. The motion row uses mas/year for
    proper motions, arcseconds for the held-out positional error and MJD for times.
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
  result: 16 December 2026 UTC. NSC DR2 already records the motion in two entries. The claim concerns colour
    and reduced proper motion. No matching classification found in Skydex, arXiv or Zenodo by ID and position.
    OpenAlex rate limited the search.
reported_to: '[Data and code, 16 December 2026](https://doi.org/10.5281/zenodo.25270663)'
---

## Evidence

A trajectory fitted on DECam alone predicts the held-out Euclid position to better than 0.06 arcsec. An independent reduction recovered the same track. Five Gaia controls agreed in both motion components. Removing the least reliable bands or restricting to frames with quality masks preserved the association.

[Sky field](https://www.legacysurvey.org/viewer/jpeg-cutout?ra=68.3857449&dec=-26.361868&pixscale=0.1&size=512&layer=ls-dr10) · [Legacy Surveys / D. Lang (Perimeter Institute)](https://www.legacysurvey.org/acknowledgment/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). North is up and east is left. The survey mosaic provides context only. The plotted data test the claim.

## Measured

[Open the full plot](https://raw.githubusercontent.com/CraigVG/skydex/52662b1c8a674d55003cc32c29127dc306e7a317/findings/assets/euclid-nsc-cool-white-dwarf-candidate/figure.png). DECam and Euclid DR1 magnitudes of the moving source. Adjacent points are different bands.

The source moves south by about 0.44 arcsec per year. DECam sampled 18 nights. The optical colour g − r is about 1.20 mag. The attached table includes the DECam-only fit and the joint fit with Euclid. Allow about 4 mas per year for field systematics in addition to fit errors.

## Inferred

A cool white dwarf can reproduce the colours at this reduced proper motion. The inference depends on atmosphere models. A high space velocity and halo membership have not been measured.

## Confidence

Vetted (checked by two independent AI reviews) for photometric selection only. The white dwarf classification remains a candidate.

## Left out

I omitted a distance and tangential speed because the parallax is weak. The graph uses band order g, r, i, z, Y, J, H.

## Open questions

An optical spectrum and an independent parallax could distinguish a compact star from a metal-poor dwarf. Follow-up is welcome.

## Reproduce

Run `python3 findings/code/euclid-nsc-cool-white-dwarf-candidate/rebuild.py` from the repository root. The standard-library script computes the total motion, g − r and reduced r magnitude from the two tables.

## AI disclosure

AI tools carried out the search, wrote code and checked the results under Craig Vander Galien’s direction. A different model reviewed the analysis. OpenAI Codex prepared this entry. These checks are internal and do not establish independent observational confirmation.

## Corrections

None at submission.
