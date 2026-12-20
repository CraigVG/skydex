---
parent: spherex-euclid-j042312-wd-ultracool-dust
id: energy-budget-and-archival-audit
title: "Infrared energy requirements and Gaia DR4 variability of CWISE J042312"
kind: follow-up
author: "Craig Vander Galien (@CraigVG)"
date: "2026-12-20"
summary: "We reproduce @green-notes’ SPHEREx excess and Euclid contrasts, add GALEX NUV and VHS J, and audit energy budget, Gaia DR4, and alignment probabilities. A local 3-BB fit needs ~24% of binary light, Gaia DR4 shows no compelling periodic detection, and mid-IR origin is open."
evidence:
  - label: "Binary & archival bands"
    value: "Euclid DR1 (2025-02-10, 7.612 yr from Gaia; linear displacement (−29.1, −187.3) mas; MER (−26.6, −191.1) mas, deblended_flag=1, det_quality_flag=2) and parent SIR band contrasts (15.7σ, 29.4σ) reproduce. Added candidate GALEX NUV = 20.769 ± 0.265 AB and VHS DR5 point-source Jap3 = 19.028 ± 0.096 Vega (37.98 ± 3.37 μJy; no catalogued Ks)."
  - label: "Energy budget"
    value: "11-band 3-BB fit gives best T_WD = 13,445 K, T_IR = 598 K, L_IR/L_WD = 27.0%, L_IR/L_bin = 23.7% (MC flux-resampling medians 13,449 +1,363/−983 K, 26.9 +4.6/−4.0%, 23.5 +3.9/−3.3%) under isotropic emission—well above empirical WD debris-disk benchmarks (~3% GD 56, 5.8% WD J0846+5703), with 71.6% of 598 K model power beyond 5.1 μm."
  - label: "Gaia DR4 epochs"
    value: "73 G transits (61 BP, 55 RP; 5.28 yr) give σ = 0.0444 mag (40th pct of 60 field comparisons; 51st pct of 47 NON_VARIABLE), const-mag χ²/ν = 1.64 (62nd/79th pct), drift +0.52 ± 2.90 mmag/yr, and no compelling periodic detection (50k max 0.2963, FAP = 0.090; 4×-oversampled 200k max 0.3122, FAP = 0.107 under raw residual shuffling, 0.090 with transit-specific errors restored; blind 200k sinusoid recovery 47%–70% at 0.05 mag and 83%–96% at 0.06 mag across the two noise models [188/400–278/400 and 331/400–385/400]; 10%-duty eclipses at 0.15/0.25/0.40 mag under raw residual shuffling give 8/5/8 of 400 any peak above threshold and 0/4/5 correct peaks)."
  - label: "WISE & field audit"
    value: "Field-calibrated unWISE W1 (389 mas SE, fFW1 = 0.905) and AllWISE (359 mas SE, 2.26σ) are shifted SE while unWISE W2 sits 40 mas from Gaia (e_x2 ≈ 168 mas, fFW2 = 0.981); Euclid resolves red galaxies at 2.54″, 7.63″ SE, and 8.83″ NW of Euclid 2025-02-10. NEOWISE-R (71/121 rows with W2 errors; 21 visits, χ²/ν = 12.26/20) shows a +0.513 mag detection-conditioned offset and inconclusive PM (+23 ± 61, −51 ± 51 mas/yr)."
  - label: "Alignment sensitivity"
    value: "Across 13,369 Euclid WDs at r = 0.353″ (2×quad), Poisson positional-overlap probabilities are 0.72% for the parent's static bright-red cuts (0.36% at 0.251″), 5.06% for local Assef+18 R90 (5.80% SigPix), and 19.46% for a broader static red-source cut (W2 ≤ 16.5, W1 − W2 ≥ 0.80; 19.05% PM). Current mid-IR astrometry permits both a stationary background source and a local emitter."
images:
  cutout: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/assets/energy-budget-and-archival-audit/cutout.webp
  cutout_label: "22″ × 22″ real-data cutouts centered on Euclid 2025-02-10 (Euclid DR1 VIS & NIR-H, DECam LS-DR10 r, unWISE W2; north up, east left)"
  figure: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/assets/energy-budget-and-archival-audit/figure.webp
  figure_caption: "Four-panel archival audit of CWISE J042312: (A) extended UV-to-mid-IR SED with 3-BB fit and newly added GALEX NUV and VHS DR5 J (Jap3), (B) fitted isotropic fractional IR luminosity vs assumed T_WD against empirical WD debris-disk benchmarks, (C) Gaia DR4 73-transit G light curve and 60-star field comparison benchmark, and (D) Poisson chance-alignment sensitivity scenarios across 13,369 Euclid white dwarfs."
  fov_arcsec: 22
  scale_label: "5\""
  crosshair: false
reproduce:
  command: "python3 findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/analyze.py"
  data_inputs: "Offline reproduction regenerates derived statistics from the committed archival summary tables below. Public archive queries (ESA Gaia DR4 bulk CDN77 Parquet, ESA Euclid DR1 TAP and public IRSA S3 tile 102026584, VizieR CfA GALEX AIS / VHS DR5 / AllWISE / CatWISE2020 / unWISE / Assef+2018 R90, IRSA Gator/TAP NEOWISE-R & CatWISE2020, and Legacy Surveys DR10) are documented in fetch_archive_data.py and README.md."
  files:
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/README.md
      label: "Run order, software requirements, supplied inputs, and service status notes"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/analyze.py
      label: "Offline script regenerating SED, Gaia DR4, WISE, and alignment statistics from supplied tables"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/make_figures.py
      label: "Rebuild the 4-panel diagnostic figure (offline) and real-data cutout mosaic (with --fits-dir)"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/fetch_archive_data.py
      label: "Unauthenticated public archive query and Euclid S3 range-cutout download script"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/results.json
      label: "Complete derived numerical output produced by analyze.py"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/multiband_sed_extended.csv
      label: "17-row UV-to-mid-IR SED including GALEX NUV, VHS DR5 point-source J (Jap3), and AllWISE W3 95% UL"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/spherex_l2_bins.csv
      label: "7 binned SPHEREx DR1 Level-2 fluxes summarized from the parent finding's 205-frame table"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/gaia_dr4_epphot.csv
      label: "73 Gaia DR4 G transits with 61 BP and 55 RP magnitudes for 4839381854199347328"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/gaia_dr4_controls.csv
      label: "Pre-extracted variability summary for 60 faint blue Gaia DR4 field comparisons"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/neowise_r_clean.csv
      label: "121 quality-filtered NEOWISE-R single exposures (2014.09–2024.05)"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/astrometry_and_neighbors.json
      label: "Gaia DR4 parameters, Euclid 2025-02-10 epoch/PSF fits, 15′ WISE field calibrations, and Euclid neighbor separations"
    - path: findings/followups/spherex-euclid-j042312-wd-ultracool-dust/code/energy-budget-and-archival-audit/chance_alignment_counts.json
      label: "IRSA CatWISE2020 (static & PM) and Assef+2018 R90 local source counts"
---

## Summary of audit

We reproduce `@green-notes`’ `SPHEREx` `3–5 μm` excess and `Euclid DR1 SIR` spectral contrasts for `CWISE J042312.71-430948.4` (`Gaia DR4 4839381854199347328`, `d = 357.1 pc`). We add archival `GALEX AIS` `NUV` and `VHS DR5` point-source `J` photometry, independent `Euclid` centroids with corrected observation epochs, a `Gaia DR4` epoch-photometry audit, and an evaluation of the infrared energy budget and background-alignment sensitivity. The origin of the mid-IR excess and the possibility of optical modulation remain open.

- **Reproduced from parent bundle:** Running `@green-notes`’ `reproduce.py` reproduces the following parent-script outputs (`SPHEREx` `3.8–5.0 μm = 91.78 ± 9.63 μJy`, `9.53σ`; `Euclid SIR` band contrasts of `15.7σ` at `1.37 μm` and `29.4σ` at `1.80 μm`; 3-component `χ² = 35.5` vs `541.5`; `T_dust = 600 K`, `R_eff = 18.69 R_Jup`; Gate-6 `p_global = 0.003634` at `0.251″` and `0.007174` at `0.353″`). The unresolved optical/NIR source moves southward with Gaia DR4 and shows spectral features consistent with an ultracool companion (parent's proposed range `M8–L1`), accompanied by a persistent `3–5 μm` excess (`W2 ≈ 112–114 μJy`).
- **Energy requirements if local:** Under isotropic emission, our 11-band three-blackbody fit implies reradiation of **`23.7%`** of the combined stellar luminosity (**`27.0%`** of the white-dwarf luminosity). That fraction sits well above known white-dwarf debris disks (e.g., `~3%` for `GD 56` in Rocchetto et al. 2015; `5.82%` for `WD J0846+5703` in Gentile Fusillo et al. 2021) and is unusually demanding for a thin passive disk, though alternative geometries, non-passive emission, or an unrelated background source remain possible.
- **Gaia DR4 epoch photometry:** Optical variability is **not supported by Gaia DR4 epoch photometry** (`73` `G` transits over `5.28 yr`, `σ = 0.0444 mag`, oversampled Lomb-Scargle `FAP = 0.107`), though low-amplitude, intermittent, or narrow-eclipse modulation remains unconstrained.
- **Background-alignment sensitivity:** Fixed-radius Poisson positional-overlap probabilities across `13,369` Euclid white dwarfs depend strongly on the assumed background population (`0.72%` for the parent's static bright-red cuts at `0.353″`, `5.06%` for local `Assef+2018 R90`, `19.46%` for a broader static red-source cut). Current mid-IR astrometry permits both a stationary obscured red galaxy/AGN and a local emitter; a stationary mid-IR counterpart would defeat the local-dust interpretation.

## Euclid observation epoch, centroids, and archival UV/NIR bands

Querying ESA `dr1.mosaic_product` for tile `102026584` shows that all four bands (`VIS`, `NIR-Y`, `NIR-J`, `NIR-H`) were observed **`2025-02-09` to `2025-02-12`** with reference date **`2025-02-10`** (`epoch = 2025.112`, `7.612 yr` after `Gaia DR4 2017.5`; the `2025-08-11` timestamp in the mosaic filename is the SWarp processing date). Over `7.612 yr`, linear propagation of the `Gaia DR4` proper motion `(-3.829, -24.603) mas/yr` predicts a displacement of **`(-29.1, -187.3) mas`**, matching the `Euclid DR1 MER` catalog position for `-658029685431635110` at **`(-26.6, -191.1) mas`** (`point_like_prob = 0.9673`, `ellipticity = 0.0190`, `spurious_flag = 0`, with **`deblended_flag = 1`** and **`det_quality_flag = 2`** noted). Queries of `Gaia DR4` `nss_two_body_orbit`, `nss_acceleration_astro`, and `qso_candidates` return zero rows (`RUWE = 0.9861`, `ipd_frac_multi_peak = 0`).

Independent 2D elliptical Gaussian fits on the `0.1″/px` `Euclid DR1` S3 mosaics relative to `Gaia DR4 2017.5` yield:

- `VIS`: `(-28.9, -183.9) ± 1.4 mas` (`FWHM = 0.208″ × 0.200″`),
- `NIR-Y`: `(-22.9, -198.7) ± 2.8 mas`,
- `NIR-J`: `(-27.6, -193.4) ± 2.6 mas`,
- `NIR-H`: `(-18.1, -215.5) ± 3.6 mas`, giving `H − VIS = (+10.8, −31.6) mas` (`33.4 mas`).

These confirm the southward motion of the unresolved optical/NIR photocenter. Note, however, that our `H − VIS` vector has the **opposite RA sign** to the parent's `(-10.8, -23.6) mas` (`26.0 mas`), parallax and mosaic registration uncertainties enter at the mas level, and a same-epoch color centroid shift cannot by itself measure two separate proper motions. Likewise, the parent's `Euclid SIR` `15.7σ` and `29.4σ` figures measure band contrasts (`reproduce.py`) without a spectral template fit or channel-covariance model; the spectrum is consistent with an ultracool companion, and we retain `M8–L1` as the parent's provisional spectral range.

Two archival catalog entries add UV and earlier-epoch NIR photometry:

1. **Candidate `GALEX AIS` `NUV` counterpart (`II/335/galex_ais`, `objid 6385622915363111631`, `GALEX J042312.6-430949`):** The sole GALEX entry within `12″` has `NUV (0.231 μm) = 20.7687 ± 0.2646 AB` (`17.89 ± 4.36 μJy` observed), `Nerr = 0.90″`, zero artifact/extraction flags, and `104 s` exposure in `NUV` and `FUV` with no catalogued `FUV` magnitude (and no source-specific `FUV` limit in `GUVcat`). Its offset is `1.452″` from `Gaia DR4 2017.5` and `1.60–1.73″` when linearly propagated across the 2003–2009 dual-band AIS era (Bianchi et al. 2017), and GALEX's `~5″` PSF admits nearby faint sources including `G1`. It is therefore a **candidate NUV counterpart, consistent with a hot component** (a cool photosphere contributes negligibly at `0.231 μm`). We adopt `E(B − V) = 0.0166` from `0.86 × 0.0193` (Schlafly & Finkbeiner 2011 × SFD98); a single UV measurement cannot by itself establish an unobscured line of sight.
2. **`VISTA/VHS DR5` (`II/367/vhs_dr5`, `SrcID 472574997386`, `FrameID 472446403569`, `MJD 56667.232`, `2014-01-10`):** A credible unresolved match (`pStar = 0.90`, `0.160″` from propagated Gaia, `0.073″` at catalog coordinates; nearest other VHS row `17.87″` away) `11.09 yr` before Euclid. Using point-source photometry **`Jap3 = 19.0282 ± 0.0962 Vega`** gives **`37.98 ± 3.37 μJy`** (`ZP = 1552 Jy`; the uncorrected extended-source `Japc3 = 19.3433` is fainter). Because VISTA `J` (`1.254 μm`) and Euclid `NISP J` (`1.375 μm`, `28.39 ± 1.10 μJy`) sample different parts of this structured `H₂O`-band spectrum (where both stars contribute), synthetic photometry through the filter curves is needed before interpreting the flux difference. `Ks` is blank at the target, while 90 same-frame-set rows carry `Ks` epochs near `MJD 56667.222` (no catalogued `Ks` detection, with same-night field coverage; we do not assign a `5σ` depth without a point-source completeness model).

Comparing the parent's `SPHEREx L2` table (`spherex_l2_bins.csv`, summarized from the parent's 205-frame bundle) directly against **observed** (un-dereddened) Euclid fluxes shows `D2` (`1.375 μm`, `13.40 ± 5.78 μJy`, `34.3%` negative frames) and `D3` (`2.030 μm`, `4.52 ± 5.40 μJy`, `38.7%` negative frames) sit `−2.55σ` and `−3.98σ` (`−21.95 μJy`) below `Euclid J` (`28.39 ± 1.10 μJy`) and `Euclid H` (`26.47 ± 1.10 μJy`). Because `D3` (`1.64–2.42 μm`) and `Euclid H` (`1.772 μm`) cover different bandpasses across the `H₂O` absorption trough, bandpass-matched synthetic photometry is needed before attributing the difference to calibration systematics.

## Infrared energy budget if the excess is local

If the excess is local and thermal at `d = 357.1 pc`, its bolometric luminosity relative to the illuminating stars sets the fraction of starlight that must be intercepted under isotropic emission. Fitting the 11 dereddened broadband detections (`GALEX NUV`, `DES g/r/i/z`, `Euclid VIS/Y/J/H`, `CatWISE2020 W1/W2` at `E(B − V) = 0.0166`) with three blackbodies (`WD + cool companion + mid-IR component`) gives `χ² = 6.425`:

- **Best 11-band fit:** `T_WD = 13,445 K` (`R_WD = 0.00727 R☉`), `T_comp = 2,705 K` (`R_comp = 0.659 R_Jup`), `T_IR = 597.6 K` (`R_eff = 18.63 R_Jup = 1.914 R☉`), **`L_IR / L_WD = 27.0%`**, and **`L_IR / L_bin = 23.7%`** (isotropic equivalent).
- **Flux-resampling medians (300 Monte Carlo draws; excludes model systematics):** `T_WD = 13,449 (+1,363/−983) K`, `T_IR = 598 (+29/−31) K`, `L_IR / L_WD = 26.9 (+4.6/−4.0)%`, `L_IR / L_bin = 23.5 (+3.9/−3.3)%`.

The three-blackbody partition separates the stellar photospheres from the excess component explicitly (dereddened monochromatic fluxes, `μJy`):

| Wavelength / Band | WD (`13,445 K`) | Companion (`2,705 K`) | `598 K` Excess | Model Total |
|---|---:|---:|---:|---:|
| `0.231 μm` (`GALEX NUV`) | `20.99` | `0.00` | `0.00` | `20.99` |
| `1.254 μm` (`VHS J`) | `9.91` | `16.87` | `0.00` | `26.78` |
| `3.353 μm` (`CatWISE W1`) | `1.86` | `15.57` | `36.83` | `54.26` |
| `4.603 μm` (`CatWISE W2`) | `1.03` | `10.75` | `100.56` | `112.34` |
| `11.561 μm` (`AllWISE W3`) | `0.18` | `2.53` | `167.97` | `170.67` |

Only the `598 K` component enters `L_IR`. A single Planck curve with free radius (`0.659 R_Jup`) does not model molecular absorption or filter passbands, so white-dwarf atmosphere and empirical ultracool templates integrated through the filters are needed for a precise dust luminosity, though the large `W2` residual (`~101 μJy`) survives this approximation.

**Comparison with passive-disk benchmarks and sensitivity:** Under zero-albedo isotropic reradiation, `L_IR / L_bin = 23.7%` requires intercepting about `24%` of the binary's luminosity (illustratively equivalent to an opaque equatorial band of half-angle `arcsin(0.237) ≈ 13.7°`, which still leaves polar lines of sight clear; note also that for blackbody equilibrium radius `r_eq = 1.967 R☉` around the binary—`1.841 R☉` for the WD alone—the identity `(R_eff / (2 r_eq))² = L_IR / L_bin` restates the fitted fraction rather than adding a separate constraint). Known white-dwarf debris disks sit much lower in empirical samples—for example `GD 56` near `~3%` (Rocchetto et al. 2015, where flat-disk maxima depend on stellar parameters, sublimation temperature, and outer radius) and `WD J0846+5703` at `5.82%` (Gentile Fusillo et al. 2021, where standard thin opaque disk models already fail). In `WD + substellar` binaries, standard circumstellar disk geometries can also be dynamically restricted (Farihi, Parsons & Gänsicke 2017). None of these studies establishes a hard `3%` physical ceiling for warped, flared, circumbinary, or anisotropically emitting structures, so passive heating in general remains possible; rather, if local and thermal, this excess is **unusually demanding for a thin passive disk**, while alternative dust geometries, non-passive mechanisms, and an unrelated background source all remain open.

| Fixed `T_WD` (K) | Best `T_IR` (K) | `χ²` (11-band) | `R_WD` (`R☉`) | `L_IR / L_WD` | `L_IR / L_bin` | Pred. `W3` dust / total (`μJy`) |
|---:|---:|---:|---:|---:|---:|---:|
| 7,900 | 564 | 64.6 | 0.0149 | `55.6%` | `46.4%` | `188.5 / 193.0` |
| 10,000 | 581 | 21.0 | 0.0106 | `41.8%` | `35.5%` | `178.0 / 181.5` |
| 12,500 | 594 | 7.2 | 0.0080 | `30.3%` | `26.3%` | `170.2 / 173.1` |
| **13,445 (best)** | **598** | **6.4** | **0.0073** | **`27.0%`** | **`23.7%`** | **`168.0 / 170.7`** |
| 16,000 | 606 | 10.7 | 0.0059 | `20.2%` | `18.1%` | `162.9 / 165.3` |
| 20,000 | 616 | 26.9 | 0.0046 | `13.5%` | `12.4%` | `156.7 / 158.8` |

Model sensitivities and caveats:

1. **Extrapolation dominates over extinction and `NUV`:** In the `597.6 K` blackbody fit, **`71.6%`** of the inferred bolometric IR power lies **longward of `5.1 μm`** (unobserved). Subtracting both fitted photospheres at the five observed mid-IR band centers (`3.353–4.720 μm`) yields an illustrative in-band excess of **`4.46%`** of fitted `L_WD` (`3.90%` of `L_bin`), which is not a strict model-independent bound because it depends on the fitted continua, linear interpolation, and overlapping filters. By comparison, varying `E(B − V) = 0`, `0.0166`, and `0.0193` moves `L_IR / L_WD` only across `29.76%`, `27.03%`, and `26.59%`; omitting `GALEX NUV` gives `25.71%`; adding `VHS Jap3` as a 12th monochromatic point gives `26.65%` (`χ² = 17.8`, sensitivity test only); and adding the 7 uncorrected `SPHEREx` bins (`18` points, nominally `12` dof, mixing dereddened broadband with uncorrected SPHEREx) gives `χ² = 35.542` and `27.6%`.
2. **Distance scaling and atmosphere models:** Doubling the assumed distance doubles all fitted radii and leaves `L_IR / L_WD` and `L_IR / L_bin` unchanged **only if all components lie at the same distance** (a background source's flux ratio has no host-luminosity meaning). The blackbody grid spans `55.6%` (`7,900 K`) to `13.5%` (`20,000 K`), where the extreme rows fit poorly within this model, but synthetic DA/DB white-dwarf atmospheres (including the Balmer jump) are needed for an atmosphere-independent `T_WD` bound.
3. **`AllWISE W3` (`11.56 μm`) nominal upper limit:** `AllWISE J042312.73-430948.5` has `W3 = 12.636 Vega`, `snr3 = 0.7`, `qph = AAUU`, a 95% flux upper limit of **`≈279 μJy`** (`279.45 μJy` for `ZP = 31.674 Jy`). The best-fit `598 K` model predicts `168.0 μJy` dust-only (`170.7 μJy` total) at `11.56 μm`, while the fixed single-temperature `500 K` and `450 K` fits predict `311.6` (`314.8` total) and `459.9` (`463.7` total) `μJy` and exceed this nominal limit. A formal confidence limit would require bandpass integration and a censored likelihood, and weaker cold components remain consistent with `W3`.

## Gaia DR4 epoch photometry and field comparisons

The parent finding left optical variability as an open question given `Gaia DR4` `phot_variable_flag = "POSSIBLE"` and `G_rms_proxy = 0.0963 mag`. We extracted all **`73` `G` transits** (`61 BP` and `55 RP` magnitudes; `5.28 yr` baseline) for `4839381854199347328` from the ESA `Gaia DR4` bulk CDN archive alongside **60 field comparisons** selected with `20.05 < G < 20.45`, `BP − RP < 1.0`, `RUWE < 1.2`, and `phot_g_n_obs ≥ 400`.

Across the 60 field comparisons, `G` spans `20.050–20.445` (median `20.247`, target `20.262`), `BP − RP` spans `−0.275` to `1.000` (median `0.763`, redder than target `0.433`; two stars lie within `0.1 mag` in color and one also within `0.1 mag` in `G`), transit counts span `49–84`, and a median of `17/73` target epochs have a comparison transit within `10 min` (range `8–45`; scan angles were not matched). Their `Gaia DR4` variability flags are **`47 NON_VARIABLE`**, **`12 VARIABLE`**, and **`1 POSSIBLE`**.

| Metric (`Gaia DR4 G`) | Target (`73` transits) | All 60 Comparisons: Med (IQR) | Pct (60) | 47 `NON_VARIABLE`: Med (IQR) | Pct (47) |
|---|---:|---:|---:|---:|---:|
| Transit `σ` (mag) | `0.0444` | `0.0468` (`0.0394–0.0582`) | `40.0%` | `0.0436` (`0.0375–0.0496`) | `51.1%` |
| `1.4826 × MAD` (mag) | `0.0403` | `0.0409` (`0.0345–0.0454`) | `48.3%` | `0.0361` (`0.0336–0.0424`) | `61.7%` |
| Constant-mag `χ²/ν` | `1.637` (`117.9 / 72`) | `1.471` (`1.271–1.841`) | `61.7%` | `1.385` (`1.240–1.555`) | `78.7%` |
| Max LS (`50k`, `0.05–25 d⁻¹`) | `0.2963` (`FAP = 0.090`) | `0.2725` (`0.2392–0.3175`) | `65.0%` | `0.2664` (`0.2316–0.2935`) | `76.6%` |
| Catalog `G_rms_proxy` (mag) | `0.0963` | `0.1030` (`0.0922–0.1119`) | `38.3%` | `0.0980` (`0.0905–0.1069`) | `48.9%` |

Under ideal independent Gaussian errors, the constant-magnitude `χ² = 117.89 / 72` gives `p = 5.3 × 10⁻⁴`, but even the `47 NON_VARIABLE` field comparisons show inflated reduced `χ²` (median `1.385`), and the target's `G_rms_proxy` (`0.0963 mag`) and `σ` (`0.0444 mag`) sit near the `NON_VARIABLE` median (`49th` and `51st` percentiles), whereas its `χ²/ν` (`79th` pct) and `50k` max Lomb-Scargle power (`77th` pct) sit just above the `NON_VARIABLE` interquartile range. The linear trend is `+0.52 ± 2.90 mmag/yr`.

**Blind periodogram search and waveform sensitivity:** On the `50,000`-point frequency grid (`df = 0.000499 d⁻¹ ≈ 0.96 / baseline`, matched to the comparison table), `Gaia DR4` gives no compelling periodic detection (`max power = 0.2963`, `500`-permutation `FAP = 0.090`). Because that grid is un-oversampled, passing `200` uniform-frequency `0.06 mag` injected sinusoids through the exact same `50k` blind search recovers only `67.0%` at the true frequency (`68.0%` anywhere above the 99% threshold `0.3369`). Shuffling magnitude residuals preserves the 73 Gaia times but loses transit-specific errors and correlations. Repeating the search on a **`4.15×`-oversampled `200,000`-point grid** (`0.05–25 d⁻¹`, `df = 0.000125 d⁻¹`) identically for real data, `1,000` permutation nulls, and `400`-trial injections per amplitude yields:

- **Real data (`200k` blind):** `max power = 0.3122` at `24.6059 d⁻¹`, `1,000`-permutation **`FAP = 0.107`** (recalibrated 99% threshold `0.3523`) under raw residual shuffling; under a sensitivity check shuffling centered standardized residuals and restoring transit-specific errors (`0.0196–0.1064 mag`), `FAP = 0.090` (99% threshold `0.3565`).
- **Blind sinusoid recovery (log-uniform period `1–24 hr`, strongest peak above threshold within `±0.005 d⁻¹`):** Under raw residual shuffling, recovery is `95/400 (23.75%)` at `0.04 mag`, `278/400 (69.5%)` at `0.05 mag` (`65%` in `1–4 h`, `74%` in `4–12 h`, `72%` in `12–24 h`), `385/400 (96.25%)` at `0.06 mag`, `398/400 (99.5%)` at `0.07 mag`, and `100%` at `0.08` and `0.10 mag` semi-amplitude. In the sensitivity check with transit-specific errors restored (where expected noise RMS rises from `0.0444` to `0.0495 mag`), recovery is `188/400 (47.0%)` at `0.05 mag` and `331/400 (82.75%)` at `0.06 mag` (`274/400` and `371/400` when rescaled back to `0.0444 mag` RMS). Across the two noise models, blind `200k` sinusoid recovery spans **`47%–70%` at `0.05 mag`** and **`83%–96%` at `0.06 mag`**.
- **Narrow eclipses (`10%` duty-cycle boxcar, `1–24 hr`, under raw residual shuffling):** **`8/400` (`2.0%`), `5/400` (`1.25%`), and `8/400` (`2.0%`)** give **any peak above threshold** (`> 0.3523`) at `0.15`, `0.25`, and `0.40 mag` depth, with **`0/400`, `4/400`, and `5/400` correct peaks** within `±0.005 d⁻¹`, respectively.

Mean recovery completeness is not a formal confidence bound for a single system, and non-sinusoidal eclipses or intermittent variability are poorly constrained by 73 sparse transits. Thus, **optical variability is not supported by Gaia DR4 epoch photometry**, while the parent's open question of low-amplitude, intermittent, or narrow-eclipse modulation remains open.

## Multi-epoch WISE astrometry, Euclid neighbors, and NEOWISE-R

We compared `AllWISE`, `CatWISE2020`, and `unWISE` positions against the epoch-propagated `Gaia DR4` trajectory after subtracting `15′` field-star median offsets (`AllWISE`, `n = 24`, `(-7.5, -28.3) mas`; `CatWISE2020`, `n = 13`, `(+4.8, -28.0) mas`; `unWISE 0665m440`, `n = 12`, `(+13.4, -64.6) mas`, `W2 − W1 = (+31.6 N, +30.2 W) mas`):

- **Measured WISE centroid shifts:** `CatWISE2020` (`2015.46`) lies `(+23.3, -16.5) mas` (`28.5 mas`; raw `52.6 mas`) from propagated Gaia, whereas `AllWISE` (`2010.5`, `nb = 1`) sits `(+227.4, -277.1) mas` (`358.5 mas` SE, `2.26σ` 2D Mahalanobis) and `unWISE 0665m440` `W1` (`2015.0`) sits `(+183.6, -343.3) mas` (`389.3 mas` SE, `fFW1 = 0.905`). In `unWISE W2`, the calibrated position shifts `393.3 mas` NW to `(-36.5, -17.4) mas` (`40.4 mas`, `fFW2 = 0.981`), smaller than the catalog `≈168 mas` single-coordinate uncertainty (`e_x2 = 167.8 mas`). The overlapping tile `0667m425` shares exposures with `0665m440` and has zero field calibrators in our `15′` cone (`raw W1 residual = 393.1 mas` SE; `W2 − W1 = +313.5 mas N, +206.3 mas W`).
- **Nearby Euclid red galaxies:** Relative to the **`Euclid 2025-02-10` target position** (and `Gaia 2017.5` in parentheses), `Euclid DR1 MER` lists a `spurious_flag = 1` knot at `1.02″` (`1.19″`) SE and three faint red galaxies: `G1` at **`2.54″`** (`2.40″`, outside the `2.5″` search radius at Euclid's epoch; `H = 1.58 μJy`), `G2` at **`7.63″`** (`7.78″`) SE (`H = 8.25 μJy`, `VIS = 0.17 μJy`), and `G3` at **`8.83″`** (`8.67″`) NW (`H = 4.57 μJy`, `VIS = 0.12 μJy`). Nearby `unWISE` entries near `G2` and `G3` have `W1` detections with `nmW2 = 0` (absence of catalog `W2` detections does not establish zero `W2` flux). A directional `W1` pull from `G2` and outward aperture growth in `SPHEREx D1` (`28.4 → 36.2 → 50.8 μJy` at `r = 8.3″, 10.1″, 12.9″`) are plausible blending signatures, though confirming the exact `W1`/`W2` neighbor contributions would require a constrained multi-source PSF fit with uncertainties.
- **`NEOWISE-R` (`2014.09–2024.05`):** Across `121` quality-filtered single exposures (`21` visits), `71/121` (`59%`) have reported `W2` errors (`w2sigmpro`). Across those detections, the visit-averaged `W2` light curve has `weighted mean = 14.873` (`χ² = 12.26` for `20` dof), while the single-exposure detection mean (`14.952`) sits **`+0.513 mag` brighter** than the `CatWISE2020` coadd (`15.465`)—a detection-conditioned offset consistent with selection bias at the single-frame threshold. A linear proper-motion fit to the 71 `W2`-detected catalog positions gives `pmRA = +23.3 ± 61.4 mas/yr`, `pmDec = −51.2 ± 50.9 mas/yr` (`0.44σ`, `−0.52σ` from Gaia; `0.38σ`, `−1.01σ` from stationary), matching `CatWISE2020`'s inconclusive motion (`−66.9 ± 42.1, +48.3 ± 41.5 mas/yr`). Motion is inconclusive and mid-IR variability remains possible.

## Chance-alignment sensitivity and the background-source alternative

The parent Gate-6 calculation reported both `r = 0.251″` (`0.3634%`) and `r = 0.353″` (`0.7174%`, twice the quadrature sum of `CatWISE` coordinate errors; we avoid assigning a 95% 2D coverage probability to `0.353″`). To test how the uniform-density Poisson overlap estimate `1 − exp(−N ρ π r²)` across `N = 13,369` clean Euclid white dwarfs varies with background population and photometry convention, we queried IRSA `CatWISE2020` (`ab_flags = '00'`) for both static (`w1mpro/w2mpro`) and motion-fit (`w1mpro_pm/w2mpro_pm`) magnitudes alongside `Assef et al. (2018) R90` (`1°` empirical count and local `SigPix` density):

| Sensitivity Scenario (`N = 13,369`) | Field / Count | `ρ` (`deg⁻²`) | `p_global` (`0.251″`) | `p_global` (`0.353″`) | `p_global` (`0.403″`) |
|---|---:|---:|---:|---:|---:|
| Parent bright-red (`W2 ≤ 15.55`, `W1 − W2 ≥ 1.30`, static) | `1°` (`56`) | `17.8` | `0.36%` | `0.72%` | `0.93%` |
| Same bright-red cuts (PM photometry) | `1°` (`52`) | `16.6` | `0.34%` | `0.67%` | `0.87%` |
| `Assef+2018 R90` local density (`1°` cone) | `1°` (`404`) | `128.6` | `2.59%` | `5.06%` | `6.54%` |
| `Assef+2018 R90` catalog `SigPix` (kept separate) | — | `148.0` | `2.98%` | `5.80%` | `7.49%` |
| Broad red (`W2 ≤ 16.5`, `W1 − W2 ≥ 0.80`, static) | `0.5°` (`421`) | `536.0` | `10.37%` | `19.46%` | `24.58%` |
| Same broad red cuts (PM photometry) | `0.5°` (`411`) | `523.3` | `10.13%` | `19.05%` | `24.08%` |
| Wide color (`W2 ≤ 16.5`, `W1 − W2 ≥ 0.25`, static) | `0.5°` (`2,399`) | `3,054.5` | `46.40%` | `70.87%` | `79.96%` |
| Same wide color cuts (PM photometry) | `0.5°` (`2,339`) | `2,978.1` | `45.56%` | `69.96%` | `79.14%` |

At `r = 0.353″`, the parent's bright-red selection gives `0.72%` (`0.36%` at `0.251″`), local `Assef+2018 R90` density gives `5.06%` (`5.80%` using catalog `SigPix`), and a broader red-source selection (`W2 ≤ 16.5`, `W1 − W2 ≥ 0.80`) gives `19.46%` with static CatWISE photometry (`19.05%` with PM photometry). Three caveats govern interpretation:

1. **Selection and reliability limits:** The Poisson model assumes uniform density across all `13,369` sight lines and counts positional overlaps only; the parent also applied `G − W2 ≥ 1.5`, morphology vetoes, and follow-up cuts, and not every `R90` or faint red source reproduces this object's brightness and blended colors. Conversely, the `W1 − W2 ≥ 0.80` AGN color cut loses reliability fainter than `W2 = 15.05` (Assef et al. 2013), and `WISEA J042312.73-430948.5`'s presence in `R90` (already noted by the parent) identifies it as an AGN **candidate** based on the same blended colors.
2. **Background red galaxy / AGN remains a credible alternative:** Because a local thermal origin requires intercepting `~24%` of the binary's luminosity under isotropic emission—far above typical thin white-dwarf debris disks—an optically faint, dust-obscured background red galaxy or AGN superposed within `~0.1″` is a serious physical alternative. Conversely, the chance-alignment scenarios alone cannot rank a background source above all non-standard local dust or non-passive models.
3. **Decisive tests:** The unresolved excess is persistent, and available mid-IR astrometry permits both a stationary blend and a local source. **A stationary mid-IR counterpart would defeat the local-dust interpretation.** Registered mid-IR positions at separated epochs (for example, adaptive-optics `K/L′` or `JWST/MIRI` astrometry testing the binary's `24.9 mas/yr` motion) can separate a comoving source from a stationary background blend, and mid-IR spectroscopy can independently identify the emitter (e.g., redshifted galaxy/AGN/PAH features versus local silicate dust or cyclotron emission).

## Limits, reproducibility, and archive status

- **Supplied summary inputs vs regenerated statistics:** Running `analyze.py` regenerates all derived fits, sensitivities, periodograms, astrometric residuals, and Poisson overlap tables in `results.json` from the committed CSV/JSON tables. The 60-star `gaia_dr4_controls.csv` summary table, `Euclid` 2D Gaussian PSF fit coordinates, `15′` WISE field zero-point offsets, quality-filtered `NEOWISE-R` subset, and IRSA/VizieR local source counts are supplied pre-extracted inputs (documented in `README.md` and `fetch_archive_data.py`), and `spherex_l2_bins.csv` summarizes the parent finding's bundled 205-frame table.
- **Atmosphere and filter modeling:** The energy budget uses blackbody components evaluated at effective wavelengths rather than synthetic DA/DB white-dwarf and empirical ultracool templates integrated through filter transmission curves.
- **Archives checked and service outages (2026-12-20):** Our direct archival queries succeeded on `ESA Gaia DR4` bulk CDN Parquet (`EpochPhotometry`), `ESA Gaia DR4 TAP` (`nss_two_body_orbit`, `nss_acceleration_astro`, `qso_candidates`, and comparison catalog verification; `ESA/AIP Gaia TAP` returned HTTP 503 during initial drafting on `2026-12-20`), `ESA Euclid DR1 TAP` and `IRSA S3` mosaics, `VizieR CfA` (`GALEX AIS`, `VHS DR5`, `AllWISE`, `CatWISE2020`, `unWISE`, `Assef+2018 R90`, `Gentile Fusillo+2021`), `IRSA Gator/TAP` (`NEOWISE-R`, `CatWISE2020`), and `Legacy Surveys DR10`. On `2026-12-20`, `SIMBAD CDS` returned HTTP 404 and `SIMBAD CfA`, `MAST CAOM`, and `ESO ObsCore TAP` timed out, so unpublished `HST`/`JWST`/`ESO` observing logs were not independently re-checked (see the parent finding's `2026-12-12` `known_check` for its prior-art sweep). We did not locate an optical spectrum or high-resolution `> 2 μm` imaging of the target in the archives successfully checked.

## Credits and AI disclosure

Credit to `@green-notes` for identifying `CWISE J042312.71-430948.4` as an uncatalogued comoving binary with a persistent `3–5 μm` excess and for bundling reproducible `Euclid SIR` and `SPHEREx DR1` Level-2 tables (`reproduce.py`, `spherex_l2_spectrum.csv`). This follow-up builds on public data from ESA `Gaia DR4`, ESA `Euclid DR1`, NASA `SPHEREx DR1`, `GALEX AIS`, `VISTA/VHS DR5`, `WISE`/`AllWISE`/`CatWISE2020`/`NEOWISE-R`/`unWISE`, `DES`/`Legacy Surveys DR10`, and prior work by Schlafly & Finkbeiner (2011), Bianchi et al. (2017), Assef et al. (2013, 2018), Jura (2003), Rocchetto et al. (2015), Farihi (2016), Farihi, Parsons & Gänsicke (2017), and Gentile Fusillo et al. (2021).

**AI disclosure:** Google Gemini performed the archival queries, statistical analysis, code, figure generation, and drafting for this follow-up (with an internal independent review pass by OpenAI Codex); Craig Vander Galien takes responsibility for the entry.
