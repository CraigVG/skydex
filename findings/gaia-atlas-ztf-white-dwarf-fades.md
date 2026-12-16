---
id: gaia-atlas-ztf-white-dwarf-fades
name: WDJ145540.89+175351.74
short_description: One star faded in 2016 and the other dimmed twice
claim: ATLAS localises the 2016 fading of WDJ1455+1753 and ZTF localises a second low state at WDJ0558−1449 after
  its earlier Gaia fade.
claim_type: archival characterization
status: candidate
kind: white-dwarf-variable-candidates
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-05'
viewer: data-plot
images:
  cutout: null
  survey: auto
  fov_arcsec: 40
coords:
  ra_deg: 223.920379
  dec_deg: 17.897761
identifiers:
- WDJ145540.89+175351.74
- SDSS J145540.88+175351.8
- Gaia DR4 1188363918331170048
- TIC 1100540607
- ZTF20aaghorl
- WDJ055851.55-144914.57
- Gaia DR4 2992629136205665152
- TIC 708894718
summary_rows:
- label: J1455 ATLAS cyan
  value: 0.308 ± 0.026 mag
- label: J0558 ZTF r
  value: 0.506 ± 0.055 mag
viewer_data:
  plot:
    mode: timeseries
    x_label: MJD (UTC)
    y_label: ATLAS cyan fading (mag)
    invert_y: false
    series:
    - label: J1455
      points:
      - - 57247.269353205
        - -0.06105460572753496
        - 0.04956198723454063
      - - 57248.26517276999
        - -0.03989887526243335
        - 0.026507917641525113
      - - 57250.29387901
        - 0.07517059703362297
        - 0.06655030199733851
      - - 57459.58792614
        - 0.16545653409900177
        - 0.023609692028263126
      - - 57479.512764186664
        - 0.2693021573462565
        - 0.038337317506233
      - - 57487.49770204333
        - 0.3080989625022743
        - 0.025908140116380145
      - - 57489.47662651
        - 0.2659528031376308
        - 0.03641920791724391
      - - 57537.427050135004
        - 0.10317933774880358
        - 0.029605133841530896
      - - 57543.424107927494
        - 0.05188449341379048
        - 0.028917598431431202
      - - 57547.4016074175
        - 0.06025170626501723
        - 0.025611903111813425
      - - 57582.267860365
        - -0.009768050971410678
        - 0.059259889187037916
      - - 57606.289982662
        - -0.043295161051825966
        - 0.020906439539217017
      - - 57626.251787358
        - -0.04855509421033657
        - 0.022969156668740734
      - - 57817.57949295
        - -0.03839522058510603
        - 0.024130578598057523
      - - 57833.58265481
        - 0.015331931796997326
        - 0.020852889402044276
      - - 57837.567401075
        - -0.06604056638222436
        - 0.02745544801379887
      - - 57841.55964221
        - -0.008037613158203555
        - 0.023631755831116957
      - - 57869.61499975
        - 0.011146899436972684
        - 0.03688007841766403
      - - 57893.45882469
        - 0.027935845836367636
        - 0.012344852211438022
      - - 57901.436651894444
        - 0.0020023950813547833
        - 0.008903530127721175
    - label: Neighbour
      points:
      - - 57247.269353205
        - 0.02201537512100167
        - 0.04051411382039898
      - - 57248.26517276999
        - -0.029586094782548814
        - 0.020619808247515563
      - - 57250.29387901
        - 0.04843146529340363
        - 0.04968705931590725
      - - 57459.58792614
        - 0.018563864673009602
        - 0.016268372471812412
      - - 57479.512764186664
        - 0.01660746891367172
        - 0.02393421291160174
      - - 57487.49770204333
        - -0.008718077046477498
        - 0.0155299355771118
      - - 57489.47662651
        - 0.0005568707012146817
        - 0.022735511158273363
      - - 57537.427050135004
        - 0.01600442865481777
        - 0.021317156629749097
      - - 57543.424107927494
        - 0.007786197510403402
        - 0.021611906504890914
      - - 57547.4016074175
        - 0.011885856419357492
        - 0.019176171088472634
      - - 57582.267860365
        - -0.023606408882192113
        - 0.04471537505870057
      - - 57606.289982662
        - 0.01575225011303546
        - 0.016950672387859148
      - - 57626.251787358
        - 0.03644002686803963
        - 0.01903026290459008
      - - 57817.57949295
        - -0.019682220305274424
        - 0.01918437639973602
      - - 57833.58265481
        - -0.027717272602223862
        - 0.015455393126545456
      - - 57837.567401075
        - 0.04483829797380827
        - 0.02303407672273971
      - - 57841.55964221
        - 0.020326459729080298
        - 0.01860973515987092
      - - 57869.61499975
        - -0.027086848041518154
        - 0.027774550213483143
      - - 57893.45882469
        - 0.02088081680151815
        - 0.009675818432694829
      - - 57901.436651894444
        - 0.0006026581979443041
        - 0.007106488152207082
reproduce:
  command: python3 findings/code/gaia-atlas-ztf-white-dwarf-fades/rebuild.py
  files:
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/atlas1455.csv
    label: atlas1455
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/catalog.csv
    label: catalog
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/gaia0558.csv
    label: gaia0558
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/gaia1455.csv
    label: gaia1455
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/rebuild.py
    label: Rebuild the measurements
  - path: findings/code/gaia-atlas-ztf-white-dwarf-fades/ztf0558.csv
    label: ztf0558
  data_inputs: Gaia transits for the two IDs above, calibrated ATLAS nights for J1455 and ZTF field 306 r nights
    for J0558 from the linked archive.
credit:
  observed_by: ESA Gaia/DPAC, ATLAS at Haleakalā and the Zwicky Transient Facility at Palomar via NASA/IPAC IRSA
  measured_by: Survey teams and Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: Gaia, ATLAS and ZTF
  release: Gaia DR4, ATLAS Haleakalā survey images, ZTF DR24 light curves and difference images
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
    searches. No matching Skydex claim found. Guidry et al. listed J1455 as variable. VSX lists it as WD. My December
    5 archive reports both events. Devine independently describes the J1455 Gaia dips in a December 6 release.
reported_to: Craig Vander Galien, Research Notes of the AAS, submitted 2026-12-05, AAS84584. Public data release
  10.5281/zenodo.24878053. No published article located in the journal index check.
batch_count: 2
---

## Evidence

A search of Gaia DR4 epoch photometry for asymmetric fading among [Gentile Fusillo et al. (2021)](https://doi.org/10.1093/mnras/stab2672) white dwarf candidates led to two ground-based tests. I compared each Gaia transit with stars in the same field of view and examined difference images at the predicted positions.

**WDJ145540.89+175351.74** (Gaia DR4 1188363918331170048). ATLAS difference imaging on 2016 April 9 places the fading 0.54 arcsec from the white dwarf. The bright neighbour 10.57 arcsec away changed by −0.009 ± 0.016 mag. A second reference stack with matched seeing gives the same sign and a depth of 0.333 ± 0.029 mag. The plot shows the star and neighbour against the sharper reference.

**WDJ055851.55−144914.57** (Gaia DR4 2992629136205665152). During the later low state two ZTF difference images locate the loss 0.36 arcsec from the target. Direct r imaging shows a 37% deficit in autumn 2025. The nearby star 7.84 arcsec away has a residual below 1σ.

## Measured

| Source | Sampled Gaia fading | Ground measurement |
|---|---|---|
| J1455 | 2015 Dec 31 to 2016 Jun 6, deepest visit mean 0.190 mag in G | ATLAS cyan 0.308 ± 0.026 mag on 2016 Apr 9 |
| J0558 | 2016 Jul to 2017 Jan, deepest transit 0.463 mag in G | ZTF r 0.506 ± 0.055 mag in 2025 Sep–Oct relative to 2018–2023 |

[Guidry et al. (2021), Table 5](https://doi.org/10.3847/1538-4357/abee68) listed J1455 as an unclassified variable. My [December 5 data release](https://doi.org/10.5281/zenodo.24878053) includes these measurements and the underlying analysis. [Devine (December 6)](https://doi.org/10.5281/zenodo.24904920) also identified the May–June 2016 Gaia dips in J1455. The ground images distinguish which star lost light.

## Inferred

The measurements support recurrent fading at J0558 and a separate fading episode at J1455. A gap between low states does not establish a recurrence period.

## Confidence

The stars faded at the measured positions. J0558 remains a photometric white dwarf candidate. The physical causes are unknown.

## Left out

ATLAS cyan measurements during the first J0558 episode depend on the reference season. I use Gaia for that depth. The two entries here are a selected subset of the six-source release. [Carson Olafson](https://skydex.org/gaia-dr4-5266565932888683904) reports two of the other sources, J0646 and J0954.

## Open questions

Spectroscopy during a low state and simultaneous colours could distinguish obscuration, accretion and variability of an unresolved companion. Sparse sampling leaves the duration of each episode uncertain.

## Reproduce

Run `python3 findings/code/gaia-atlas-ztf-white-dwarf-fades/rebuild.py` with NumPy. Positive magnitude changes mean fading. The script compares Gaia transits and visits, reads the ATLAS target and comparison photometry, and recomputes the ZTF r change with weights capped at three times the median per interval. It takes the larger of the propagated and night-bootstrap errors. The full image reductions are in the linked release.

## AI disclosure

Anthropic Claude Opus 5.5 planned the analysis. Google Gemini (Gemini 4 Neon) and OpenAI Codex (GPT-6.2-astra) wrote search and image-reduction code and checked each other’s measurements. OpenAI Codex (GPT-6.3-astra) refreshed the literature search and prepared the entry and reproduction code. Craig Vander Galien takes responsibility for the analysis and text.

## Corrections

None at posting.
