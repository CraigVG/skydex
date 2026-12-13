---
parent: tyc-5808-328-1-gaia-dr4-865nm-transient
id: independent-check-significance
title: "Independent check of TYC 5808-328-1 (Gaia DR4 6840450861648293504): spikes reproduce; significance does not"
kind: follow-up
author: Craig Vander Galien (@CraigVG), AI-assisted (see AI disclosure)
date: '2026-12-13'
summary: "Both RVS excesses reproduce from the public DR4 epoch spectra, but the quoted 0.0039 nm separation and score cut do not. A 74,000-star randomization gives a 3.11% chance rate against a 0.1% threshold. Unexplained but not significant."
evidence:
  - label: Status
    value: Unexplained but not significant
  - label: Spikes reproduce
    value: "Matched-filter scores 5.25 (14 Nov 2016, bin 784) and 5.98 (31 Dec 2016, bin 783); FWHM 2.6 and 3.0 samples against 2.99 for the nominal profile; 42 epochs, 32 clean"
  - label: Separation
    value: "Fixed-profile centres 865.5941 and 865.5867 nm barycentric: 0.0074 ± 0.0109 nm apart, consistent with a common wavelength. Flux centroids give 0.0010 to 0.0197 nm depending on the window; none gives 0.0039 nm"
  - label: Score cut
    value: "The first event scores 4.712 at the common bin 783 (entry: 4.793); the two events combine to 7.611, below the entry's 7.661 cut"
  - label: Survey chance rate
    value: "3.11% of 50,000 randomizations over 74,000 high-S/N stars (1.94 M epochs, events outside the Ca II bands) give a pair at the measured separation, score and shape; preregistered threshold 0.1%"
  - label: 13.74x gap
    value: "Arises by chance 7.3% of the time for 91 two-event stars and one three-event star spread uniformly over 22.75 nm"
  - label: Same-scan controls
    value: "134 and 137 usable stars in the same field of view within ±60 s; highest scores near the line 3.42 and 2.99; none reaches 5"
  - label: Decisive test
    value: "Per-CCD (RVS1/2/3) spectra for transits 61549020668122675 and 64137114522928796, available only from DPAC"
reproduce:
  command: python3 findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/reproduce.py
  data_inputs: "Gaia DR4 Golden Sample RVS epoch spectra (ESA CDN, MD5-verified) for the target and 880 randomly ordered files; Gaia DR4 RVS transit descriptions and EpochPhotometry; JPL Horizons. The small tables in data/ are extracts of these; pipeline/ repeats the archive reduction."
  files:
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/README.md
      label: Methods, file guide and how to repeat the archive reduction
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/reproduce.py
      label: Recompute every quoted number from the tables below (NumPy and SciPy, under a minute)
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/target_window.csv
      label: Target flux, errors and CCD counts, bins 728-838, all 42 epochs
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/epochs.csv
      label: Every target epoch with flags and scores at bins 783-784
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/pixels.csv
      label: Both event windows with template, baseline and residual
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/controls.csv
      label: Same-scan stars within ±60 s of each event
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/shards.csv
      label: The 880 survey files with MD5 checksums and per-file counts
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/offca_events.csv
      label: Isolated events outside the Ca II bands, used in the randomization
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/data/offca_ids.csv
      label: Gaia source and transit IDs for those events
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/results/target.json
      label: Target fits, centroids, controls and uniform-band probabilities
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/results/chance.json
      label: Survey counts and randomizations for every selection
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/results/projections.json
      label: Expected chance pairs scaled to the entry's 67,450 stars
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/spectra.py
      label: Shared reduction, matched filter and line fits
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/target.py
      label: Target tests (writes target.json, epochs.csv, pixels.csv)
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/fetch.py
      label: Seeded file order and MD5-checked downloads
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/survey.py
      label: Survey reduction, one summary per file
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/chance.py
      label: Randomizations (writes chance.json)
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/project.py
      label: Projections and jackknife errors (writes projections.json)
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/neighbors.py
      label: Target extraction and same-scan controls
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/metadata.py
      label: Transit metadata and JPL Horizons queries
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/phot.py
      label: Epoch photometry for the target
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/bright.sh
      label: Bright-star list for the magnitude cut
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/sources.py
      label: Download the entry's files pinned to commit 332fdd1
    - path: findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/pipeline/check.py
      label: Offline consistency checks on the receipts
plot:
  mode: spectrum
  x_label: Barycentric vacuum wavelength (nm, Gaia DR4 RVS 0.025 nm bins)
  y_label: Residual flux after template and running-median subtraction
  y_ref: 0.0
  legend_pos: top-right
  series:
  - label: "14 Nov 2016 (score 5.25)"
    color: '#f59e0b'
    style: points
    points:
    - [865.450, 0.0538, 0.0637]
    - [865.475, -0.0450, 0.0614]
    - [865.500, -0.0969, 0.0602]
    - [865.525, 0.0159, 0.0633]
    - [865.550, 0.0418, 0.0638]
    - [865.575, 0.2516, 0.0680]
    - [865.600, 0.2012, 0.0664]
    - [865.625, 0.1838, 0.0670]
    - [865.650, -0.0033, 0.0623]
    - [865.675, -0.0021, 0.0630]
    - [865.700, 0.0124, 0.0630]
  - label: "31 Dec 2016 (score 5.98)"
    color: '#06b6d4'
    style: points
    points:
    - [865.450, 0.0246, 0.0830]
    - [865.475, -0.0412, 0.0820]
    - [865.500, -0.0709, 0.0815]
    - [865.525, 0.0000, 0.0830]
    - [865.550, 0.2075, 0.0862]
    - [865.575, 0.3678, 0.0884]
    - [865.600, 0.2981, 0.0870]
    - [865.625, 0.1451, 0.0851]
    - [865.650, 0.1632, 0.0851]
    - [865.675, -0.0273, 0.0823]
    - [865.700, -0.0508, 0.0817]
  - label: "Fixed-profile fit, centre 865.5941 nm"
    color: '#f59e0b'
    style: dashed
    points:
    - [865.450, 0.0000]
    - [865.455, 0.0000]
    - [865.460, 0.0000]
    - [865.465, 0.0001]
    - [865.470, 0.0001]
    - [865.475, 0.0002]
    - [865.480, 0.0004]
    - [865.485, 0.0006]
    - [865.490, 0.0011]
    - [865.495, 0.0018]
    - [865.500, 0.0029]
    - [865.505, 0.0046]
    - [865.510, 0.0071]
    - [865.515, 0.0106]
    - [865.520, 0.0155]
    - [865.525, 0.0221]
    - [865.530, 0.0308]
    - [865.535, 0.0418]
    - [865.540, 0.0553]
    - [865.545, 0.0715]
    - [865.550, 0.0900]
    - [865.555, 0.1107]
    - [865.560, 0.1327]
    - [865.565, 0.1552]
    - [865.570, 0.1771]
    - [865.575, 0.1971]
    - [865.580, 0.2140]
    - [865.585, 0.2267]
    - [865.590, 0.2342]
    - [865.595, 0.2361]
    - [865.600, 0.2322]
    - [865.605, 0.2227]
    - [865.610, 0.2084]
    - [865.615, 0.1902]
    - [865.620, 0.1693]
    - [865.625, 0.1471]
    - [865.630, 0.1246]
    - [865.635, 0.1030]
    - [865.640, 0.0831]
    - [865.645, 0.0653]
    - [865.650, 0.0501]
    - [865.655, 0.0375]
    - [865.660, 0.0274]
    - [865.665, 0.0195]
    - [865.670, 0.0136]
    - [865.675, 0.0092]
    - [865.680, 0.0061]
    - [865.685, 0.0039]
    - [865.690, 0.0025]
    - [865.695, 0.0015]
    - [865.700, 0.0009]
  - label: "Fixed-profile fit, centre 865.5867 nm"
    color: '#06b6d4'
    style: dashed
    points:
    - [865.450, 0.0000]
    - [865.455, 0.0001]
    - [865.460, 0.0001]
    - [865.465, 0.0002]
    - [865.470, 0.0004]
    - [865.475, 0.0007]
    - [865.480, 0.0013]
    - [865.485, 0.0021]
    - [865.490, 0.0035]
    - [865.495, 0.0056]
    - [865.500, 0.0087]
    - [865.505, 0.0132]
    - [865.510, 0.0195]
    - [865.515, 0.0282]
    - [865.520, 0.0397]
    - [865.525, 0.0546]
    - [865.530, 0.0732]
    - [865.535, 0.0958]
    - [865.540, 0.1223]
    - [865.545, 0.1522]
    - [865.550, 0.1849]
    - [865.555, 0.2191]
    - [865.560, 0.2532]
    - [865.565, 0.2854]
    - [865.570, 0.3139]
    - [865.575, 0.3368]
    - [865.580, 0.3525]
    - [865.585, 0.3599]
    - [865.590, 0.3585]
    - [865.595, 0.3483]
    - [865.600, 0.3301]
    - [865.605, 0.3052]
    - [865.610, 0.2752]
    - [865.615, 0.2422]
    - [865.620, 0.2078]
    - [865.625, 0.1740]
    - [865.630, 0.1421]
    - [865.635, 0.1132]
    - [865.640, 0.0880]
    - [865.645, 0.0667]
    - [865.650, 0.0493]
    - [865.655, 0.0356]
    - [865.660, 0.0251]
    - [865.665, 0.0172]
    - [865.670, 0.0115]
    - [865.675, 0.0075]
    - [865.680, 0.0048]
    - [865.685, 0.0030]
    - [865.690, 0.0018]
    - [865.695, 0.0011]
    - [865.700, 0.0006]
---

## Result

**Status: unexplained but not significant.**

- Both RVS excesses reproduce from public epoch spectra (42 epochs, 32 clean), at matched-filter scores 5.25 (14 Nov 2016, bin 784) and 5.98 (31 Dec 2016, bin 783). Widths (FWHM about 2.6-3.0 samples) are consistent with the instrumental profile. The data cannot separate starlight from a particle track spread over a few pixels.
- Not reproduced:
  - the quoted 0.0039 nm separation together with the joint score cutoff behind the 0.38% test. Our fixed-profile separation is 0.0074 ± 0.0109 nm, consistent with a common wavelength. The first event scores 4.712 at bin 783, not 4.793, so the pair combines to 7.611 against the 7.661 cut;
  - an independent rerun over 74,000 high-S/N stars (1.94 M epochs) outside the Ca II bands gives a 3.11% chance rate against our pre-registered 0.1% threshold;
  - the 13.74x gap arises by chance about 7% of the time (7.3%).
- No same-scan control shows a shared spike.
- The laser interpretation was not evaluated because the signal failed the significance gate.
- Decisive test: per-CCD (RVS1/2/3) spectra for both transits, available only from DPAC. Excess confined to one CCD would argue against light from the star.

## Method in brief

- **Scores.** From each epoch we subtract the star's median clean spectrum, then a centred 51-sample running median. This reproduces all 22 residuals and their errors deposited with the entry, to the last printed digit. The score is an inverse-variance matched filter with the nominal Gaussian profile (σ = 1.27 samples) over ±5 samples.
- **Survey.** We drew 800 ESA Golden Sample RVS files in a seeded random order (after a separate 80-file pilot), with the target's file excluded. Stars needed at least 8 clean epochs and a typical per-sample error of 1/8 or less. Each event's wavelength, score and shape stay together when events are reassigned among the same star slots. The tested selection keeps stars with at most two events, all isolated and more than 20 bins from the three Ca II lines, where most raw coincidences fall; single-event stars supply the background. With the entry's own cuts (0.004 nm core separation, combined score 7.661, shape) the same randomization gives 1.63%. Holding the entry's 91 doubles and one triple fixed gives 1.17%. Every variant is above 0.1%.
- **Limits.** Our selection approximates cuts the entry does not fully specify, and the original 72-event calibration was not available. The events in the background pool have no particle labels. These rates measure chance coincidences across a search. They are not odds for this star.

To rerun: `python3 findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/reproduce.py`. It recomputes every number above from the attached tables and checks each against the stored results. The `pipeline/` folder repeats the full archive reduction.

This note complements the earlier follow-ups by Varun Mathur and Joshua Wolk, which reached the same conclusions on same-scan controls and the per-CCD test by other methods. The new parts here are the survey-wide randomization and the reproduction of the entry's own statistics.

## AI disclosure

The analysis was run by an AI agent (OpenAI Codex) and reviewed by Anthropic Claude, which reran the replay and recomputed the key numbers with independent code. Craig Vander Galien directed the work and is responsible for this note.

This analysis uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and JPL Horizons ephemerides.
