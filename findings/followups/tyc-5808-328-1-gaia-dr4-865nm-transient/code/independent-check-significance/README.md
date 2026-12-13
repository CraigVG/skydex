# Independent check of TYC 5808-328-1: files and methods

## Quick rerun

```bash
python3 findings/followups/tyc-5808-328-1-gaia-dr4-865nm-transient/code/independent-check-significance/reproduce.py
```

Needs Python 3.10+ with NumPy and SciPy, and takes under a minute. It reads only the
tables in `data/` and the entry's own `results_summary.json`, recomputes every number
quoted in the follow-up, and compares each with the stored results in `results/`. It
exits non-zero if any comparison fails. The randomizations use the same seeds and
algorithm as `pipeline/chance.py`, so the chance rates match the receipts exactly.

Steps in `reproduce.py`:

1. **Target.** Subtract the median of the 32 clean epochs, then a centred 51-sample
   running median of each residual spectrum. Check the result against the 22 residuals and
   errors deposited with the entry. Score each epoch with an inverse-variance Gaussian matched
   filter (σ = 1.27 samples, ±5 samples), fit fixed-width and free-width Gaussians, and
   compute flux centroids for four window choices.
2. **Uniform band.** For the entry's 91 two-event stars and one three-event star over
   22.75 nm, compute the chance of a close pair and the chance that the second-smallest
   separation is at least 13.74 times the smallest (exact integral and Monte Carlo).
3. **Survey.** Sum the per-file counts, then randomize the outside-Ca II cohort: whole
   events (wavelength, score and shape together) are permuted among fixed star slots, and a
   trial succeeds if any same-star pair matches the measured separation (0.007411 nm),
   combined score (7.611) and shape box.
4. **Same-scan controls.** Summarize the stars observed in the same field of view within
   ±60 s of each event.

## Data tables

| File | Contents |
|---|---|
| `data/target_window.csv` | Target flux, error and contributing-CCD count for bins 728-838 of all 42 epochs, copied unrounded from ESA file `RvsEpochSpectrumGoldenSample_B313_001_005.parquet` (MD5 `1aefef876de5261a11628e08a0c96023`). |
| `data/epochs.csv` | Every epoch with quality flags, CCD status and scores at bins 783-784. |
| `data/pixels.csv` | Both event windows (bins 778-788): flux, error, template, baseline, residual. |
| `data/controls.csv` | Same-scan stars: time offset, CCD row, noise ratio and scores near the line. |
| `data/shards.csv` | The 880 survey files in seeded order (80 pilot, 800 main), with ESA MD5 checksums and per-file counts. |
| `data/offca_events.csv` | The 5,558 events of the tested cohort, in the order used by the randomization. `bin` is the integer maximum, `core` and `lsf` are centroid and fixed-profile positions in bins (wavelength = 846 + 0.025 × bin nm), `b0` is the score at the integer maximum, and `shape` is the shape-box flag computed at full precision (the shape parameters shown are rounded). |
| `data/offca_ids.csv` | Gaia DR4 source and transit IDs for the same events. |

## Selection used in the survey

- Golden Sample files drawn in a seed-975 shuffle of the sorted ESA file names, with the
  target's file removed. The first 80 are an unfiltered pilot. The next 800 use the
  running-median filter above, which was adopted after the pilot showed many outliers
  without it.
- Clean epochs: three CCDs combined, none deblended, not contaminated; duplicate times
  within 0.001 d dropped; at least 8 clean epochs per star; stars with GRVS < 7.25
  excluded. High-S/N stars have a median per-sample error of 1/8 or less.
- Search bins 25-935. A centre is usable only if every sample within ±25 has three
  contributing CCDs and a finite, positive error. One maximum of score ≥ 5 per epoch.
- Isolated event: valid raw maximum within two bins of the matched peak, no score ≤ −5
  and no second peak ≥ 5 more than ten bins away.
- Shape box: free-width σ 0.90-1.70 samples, fixed-profile reduced χ² ≤ 1.5, absolute
  weighted skew ≤ 0.60 on the core, at most one 3.5σ excursion at offsets 6-20.
- Outside Ca II: no event within 20 bins of bins 161, 338 or 818.

These are explicit approximations of cuts the entry does not fully specify. The entry's
72-event calibration set was not available, and the background events carry no particle
labels.

## Results files

- `results/target.json`: target fits, centroids, timing, same-scan summaries and the
  uniform-band probabilities.
- `results/chance.json`: survey totals and randomizations for every selection (all
  maxima, isolated, two-event stars, outside Ca II, SNR-stratified, and the entry's
  multiplicities).
- `results/projections.json`: expected chance pairs scaled to the entry's 67,450
  high-S/N stars, with delete-one-file jackknife errors.

## Repeating the archive reduction (`pipeline/`)

The full reduction downloads about 255 GB of ESA files (880 files of about 290 MB), so run it on a machine with fast
network access and several cores. From a working directory holding the `pipeline/`
scripts:

1. `python3 sources.py` downloads the entry's files at commit 332fdd1 (needs the `gh`
   CLI). `python3 metadata.py` queries the Gaia archive and JPL Horizons.
2. `bash bright.sh`, then `python3 neighbors.py` (target extraction and same-scan
   controls) and `python3 phot.py`. Move `phot.json` into `data/`, then run
   `python3 target.py`.
3. `python3 fetch.py 880` and `python3 survey.py 880`, run concurrently. Each file is
   checked against ESA's `_MD5SUM.txt` and discarded after its summary is written.
4. `python3 chance.py 880`, then `python3 project.py`. `chance.py` also writes a compact
   event file, `sample.json.gz` (2.2 MB, not attached because Skydex does not accept
   compressed files); `python3 chance.py replay` repeats the randomizations from it.
   `data/offca_events.csv` carries the tested cohort from that file.

The original run used Python 3.11, NumPy 2.4.6, SciPy 1.17.1, PyArrow 26.0.1 and
Bottleneck 1.6.1, with `OPENBLAS_NUM_THREADS=1`.
