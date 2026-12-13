#!/usr/bin/env python3
"""Rerun the independent check of TYC 5808-328-1 from the small tables in data/.

Needs Python 3.10+ with NumPy and SciPy. Runs in under a minute on a laptop.
Every number quoted in the follow-up is recomputed and compared with the
stored receipts in results/. No network access, no third-party code.

    python3 reproduce.py
"""

import csv, json, math, sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import curve_fit

HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[3] / "code" / "tyc-5808-328-1-gaia-dr4-865nm-transient" / "results_summary.json"
HITS = [61549020668122675, 64137114522928796]
B = 783  # common grid bin, 846 + 0.025 * 783 = 865.575 nm (barycentric)
X = np.arange(-5, 6)
G = np.exp(-0.5 * (X / 1.27) ** 2)  # nominal RVS line profile, sigma 1.27 samples
NM = lambda k: 846 + 0.025 * k
failures = []


def check(label, got, want, tol):
    ok = abs(got - want) <= tol
    print(f"  {'ok ' if ok else 'BAD'} {label}: {got:.6g} (receipt {want:.6g})")
    if not ok:
        failures.append(label)


def read(name):
    with open(HERE / "data" / name) as fp:
        return list(csv.DictReader(fp))


# --- 1. Target spectra -------------------------------------------------------
print("1. Target spectra (Gaia DR4 6840450861648293504, bins 728-838 of the public epoch spectra)")
rows = read("target_window.csv")
tids = list(dict.fromkeys(int(r["transit_id"]) for r in rows))
lo = int(rows[0]["bin"])
nb = len(rows) // len(tids)
grid = lambda key, dt: np.array([dt(r[key]) for r in rows]).reshape(len(tids), nb)
f = grid("flux", np.float32).astype(float)
e = grid("flux_error", np.float32).astype(float)
n = grid("contributors", int)
meta = {int(r["transit_id"]): r for r in rows}
clean = np.array([meta[t]["combined_ccds"] == "3" and meta[t]["deblended_ccds"] == "0" and meta[t]["is_contaminated"] == "0" for t in tids])
t = np.array(tids)
others = ~np.isin(t, HITS)
print(f"  epochs {len(t)}, clean {clean.sum()} (three CCDs, none deblended, uncontaminated)")


def residuals(template):
    raw = f - template
    r = np.full_like(raw, np.nan)
    for k in range(25, nb - 25):  # centred 51-sample running median of each residual
        r[:, k] = raw[:, k] - np.nanmedian(raw[:, k - 25 : k + 26], axis=1)
    return r


def score(r, i, k):
    # inverse-variance matched filter: sum(r g / e^2) / sqrt(sum(g^2 / e^2)) over +/-5 samples
    y, s = r[i, k - lo - 5 : k - lo + 6], e[i, k - lo - 5 : k - lo + 6]
    return np.sum(y * G / s**2) / np.sqrt(np.sum(G**2 / s**2))


def fit(y, s, free=False):
    model = lambda x, a, mu, sig=1.27: a * np.exp(-0.5 * ((x - mu) / sig) ** 2)
    p, c = curve_fit(model, X, y, p0=[max(y), 0, 1.27] if free else [max(y), 0], sigma=s, absolute_sigma=True, maxfev=300)
    return p, np.sqrt(np.diag(c))


tmpl = np.nanmedian(f[clean], axis=0)
r = residuals(tmpl)
loo = residuals(np.nanmedian(f[clean & others], axis=0))
bad = (n != 3) | ~np.isfinite(f + e) | (e <= 0)
centres = range(lo + 30, lo + nb - 30)  # every centre whose +/-25 mask lies inside the window
store = json.loads((HERE / "results" / "target.json").read_text())
pub = json.loads(PARENT.read_text()) if PARENT.exists() else None
ev = []
for k, h in enumerate(HITS):
    i = int(np.flatnonzero(t == h)[0])
    w = slice(B - lo - 5, B - lo + 6)
    y, s = r[i, w], e[i, w]
    if pub:
        ref = pub["hits"][f"hit{k + 1}"]
        dev = max(np.max(abs(y - ref["res_pm5"])), np.max(abs(s - ref["err_pm5"])))
        print(f"  transit {h}: max |difference| from the entry's deposited residuals and errors {dev:.1e}")
        assert dev < 5e-5, "residual reconstruction does not match the deposited values"
    valid = [c for c in centres if not bad[i, c - lo - 25 : c - lo + 26].any()]
    sc = {c: score(r, i, c) for c in valid}
    peak = max(sc, key=sc.get)
    (a, mu), (ea, emu) = fit(y, s)
    (af, muf, sf), (eaf, emuf, esf) = fit(y, s, True)
    sf = abs(sf)
    yy = y
    cent = {}
    for label, thr, width in [("core", 0.15 * yy[5], 2), ("abs", 0.15, 2), ("three", 0.15 * yy[5], 3), ("wide", 0.15 * yy[5], 5)]:
        wt = np.where((yy > thr) & (abs(X) <= width), yy, 0)
        cent[label] = NM(B + np.average(X, weights=wt))
    d = dict(i=i, peak=peak, peak_score=sc[peak], b0=score(r, i, B), lsf=NM(B + mu), fiterr=emu, sigma=sf, sigma_err=esf,
             fwhm=sf * math.sqrt(8 * math.log(2)), loo=score(loo, i, peak), cent=cent)
    ev.append(d)
    s0 = store["events"][k]
    print(f"  transit {h}: best score {d['peak_score']:.3f} at bin {peak}; score at bin 783 {d['b0']:.3f}"
          f"{' (entry quotes ' + str(ref['snr_mf_b0']) + ')' if pub else ''}")
    print(f"    free-width sigma {sf:.2f} +/- {esf:.2f} samples, FWHM {d['fwhm']:.2f} (nominal profile FWHM {1.27 * math.sqrt(8 * math.log(2)):.2f});"
          f" fixed-profile centre {d['lsf']:.6f} +/- {0.025 * emu:.6f} nm; with both events left out of the template {d['loo']:.3f}")
    check("peak score", d["peak_score"], s0["peak_score"], 1e-9)
    check("score at 783", d["b0"], s0["b0"], 1e-9)
    check("fixed-profile centre (nm)", d["lsf"], s0["centers"]["lsf"], 1e-9)
    check("free-width sigma", d["sigma"], s0["sigma"], 1e-6)
    assert peak == s0["peak"]
sep = abs(ev[0]["lsf"] - ev[1]["lsf"])
sep_err = 0.025 * math.hypot(ev[0]["fiterr"], ev[1]["fiterr"])
q = math.hypot(ev[0]["b0"], ev[1]["b0"])
print(f"  fixed-profile separation {sep:.6f} +/- {sep_err:.6f} nm ({sep / sep_err:.2f} sigma from zero)")
print(f"  quadrature score at the common bin {q:.3f} (entry's cut: >= 7.661)")
for label in ev[0]["cent"]:
    print(f"  flux-centroid separation, {label} window: {abs(ev[0]['cent'][label] - ev[1]['cent'][label]):.6f} nm (entry quotes 0.0039)")
check("separation (nm)", sep, store["differences"]["lsf"], 1e-9)
check("separation error (nm)", sep_err, store["e_nm"], 1e-9)
check("quadrature score", q, store["q"], 1e-9)
z_other = [score(r, j, c) for j in np.flatnonzero(others) for c in (B, B + 1)]
print(f"  highest score of any other epoch (all 40, masks ignored) at bins 783-784: {np.nanmax(z_other):.2f}")
check("other-epoch maximum", np.nanmax(z_other), store["othermax"], 1e-9)

# --- 2. The entry's own pair statistics under uniform wavelengths -----------
print("2. Uniform-band check of the entry's 92 multi-hit stars (91 doubles, 1 triple, L = 22.75 nm)")
doubles, ratio, L = 91, 13.74, 22.75
for tol in [0.004, 0.0074, 0.05]:
    x = tol / L
    print(f"  P(any within-star pair closer than {tol} nm) = {1 - (1 - x) ** (2 * doubles) * (1 - 2 * x) ** 3:.4f}")
first_double = lambda x: 2 * doubles * (1 - x) * (1 - ratio * x) ** (2 * (doubles - 1)) * max(1 - 2 * ratio * x, 0) ** 3
first_triple = lambda x: 6 * (1 - 2 * x) ** 2 * (1 - ratio * x) ** (2 * doubles)
tail = quad(first_double, 0, 0.5 / ratio)[0] + quad(first_triple, 0, 1 / ratio)[0]
rng = np.random.default_rng(2026)
mc = []
for _ in range(10):
    dd = np.abs(rng.random((50000, doubles)) - rng.random((50000, doubles)))
    tri = np.sort(rng.random((50000, 3)), axis=1)
    m = np.sort(np.c_[dd, np.minimum(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 1])], axis=1)
    mc.append(np.mean(m[:, 1] >= ratio * m[:, 0]))
print(f"  P(second-smallest star separation >= 13.74 x smallest) = {tail:.4f} exact, {np.mean(mc):.4f} Monte Carlo (500k)")
check("13.74x gap probability", tail, store["conditional"]["ratio_tail"], 1e-9)

# --- 3. Independent survey ---------------------------------------------------
print("3. Independent survey: 800 random ESA golden-sample RVS files (after an 80-file pilot), target file excluded")
sh = read("shards.csv")
main = [s for s in sh if s["part"] == "main"]
tot = {k: sum(int(s[k]) for s in main) for k in ["sources", "clean_epochs", "high_snr_stars", "high_snr_epochs", "positive_events", "negative_crossings"]}
print(f"  files {len(main)}; {tot['sources']:,} eligible sources, {tot['clean_epochs']:,} clean epochs;"
      f" high-S/N subset {tot['high_snr_stars']:,} stars, {tot['high_snr_epochs']:,} epochs;"
      f" {tot['positive_events']:,} positive and {tot['negative_crossings']:,} negative score >= 5 crossings")
chance = json.loads((HERE / "results" / "chance.json").read_text())
assert tot["high_snr_stars"] == chance["main"]["high"] and tot["high_snr_epochs"] == chance["main"]["he"]
evs = read("offca_events.csv")
star = np.array([int(v["star"]) for v in evs])
lsf = np.array([float(v["lsf"]) for v in evs])
core = np.array([float(v["core"]) for v in evs])
b0 = np.array([float(v["b0"]) for v in evs])
ok = np.array([v["shape"] == "1" for v in evs])
# The shape flag was set at full precision; the printed parameters are rounded to 4 decimals,
# so a disagreement is allowed only for events within rounding of a cut.
for v, flag in zip(evs, ok):
    sg, rc, sk = float(v["sigma"]), float(v["red_chi2"]), abs(float(v["skew"]))
    if flag != (0.90 <= sg <= 1.70 and rc <= 1.5 and sk <= 0.6 and int(v["out"]) <= 1):
        assert min(abs(sg - 0.9), abs(sg - 1.7), abs(rc - 1.5), abs(sk - 0.6)) <= 5e-5, v
pairs = [(a, a + 1) for a in range(len(star) - 1) if star[a] == star[a + 1]]
print(f"  outside-Ca II, isolated cohort: {len(evs):,} events from {star.max() + 1:,} stars, {len(pairs)} same-star pairs,"
      f" {ok.sum():,} events pass the shape box")


def shuffle(pair_ix, seed, trials=50000):
    # Same algorithm and seeds as pipeline/chance.py: whole events are permuted among fixed star slots.
    i, j = np.array(pair_ix).T
    rng = np.random.default_rng(seed)
    hits = Counter()
    batch = max(4, min(128, 300000 // len(i)))
    for first in range(0, trials, batch):
        size = min(batch, trials - first)
        p = rng.permuted(np.broadcast_to(np.arange(len(b0), dtype="i4"), (size, len(b0))), axis=1)
        x, y = p[:, i], p[:, j]
        dl, dc = np.abs(lsf[x] - lsf[y]) * 0.025, np.abs(core[x] - core[y]) * 0.025
        box = ok[x] & ok[y]
        hits["measured"] += int(((dl <= sep) & (b0[x] ** 2 + b0[y] ** 2 >= q**2) & box).any(axis=1).sum())
        hits["entry_cuts"] += int(((dc <= 0.004) & (b0[x] ** 2 + b0[y] ** 2 >= 7.661**2) & box).any(axis=1).sum())
    return {k: v / trials for k, v in hits.items()}


res = shuffle(pairs, 975 + 3)
print(f"  P(>= 1 pair matching the measured separation {sep:.4f} nm, score {q:.3f} and shape) = {res['measured']:.4f}"
      f"  [entry's 0.004 nm core + q >= 7.661 + shape: {res['entry_cuts']:.4f}]   preregistered threshold 0.001")
check("survey chance rate", res["measured"], chance["offca"]["null"]["observed_box"]["any"], 0.0)
pub_pairs = [(2 * a, 2 * a + 1) for a in range(91)] + list(combinations(range(182, 185), 2))
res_pub = shuffle(pub_pairs, 975 + 5)
print(f"  same pool with the entry's multiplicities (91 doubles, 1 triple): {res_pub['measured']:.4f}")
check("published-multiplicity rate", res_pub["measured"], chance["published"]["null"]["observed_box"]["any"], 0.0)

# --- 4. Same-scan controls ---------------------------------------------------
print("4. Same-scan controls: other stars in the target's sector, same field of view, within +/-60 s")
ctl = read("controls.csv")
for h in ["1", "2"]:
    a = [c for c in ctl if c["hit"] == h]
    u = [c for c in a if c["ok"] == "1"]
    near = [float(c["nearmax"]) for c in a if c["nearmax"] not in ("", "nan")]
    print(f"  event {h}: {len(u)} usable stars ({sum(c['same'] == '1' for c in u)} on the same CCD row);"
          f" max score at 783 {max(float(c['z783']) for c in u):.2f}; max over bins 779-788 {max(near):.2f};"
          f" stars >= 5: {sum(x >= 5 for x in near)}")
    assert max(near) < 5

print("\nAll checks passed." if not failures else f"\nFAILED: {failures}")
sys.exit(1 if failures else 0)
