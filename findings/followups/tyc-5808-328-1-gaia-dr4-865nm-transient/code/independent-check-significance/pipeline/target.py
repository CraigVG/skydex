"""Evaluate the preregistered target and timing tests. Run from work/."""

import csv, json, math, warnings
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from spectra import SID, B, HITS, X, G, score, valid, detail, fit


def write_csv(name, rows):
    with open(name, "w") as fp:
        wr = csv.DictWriter(fp, fieldnames=rows[0].keys(), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def rolling(r):
    w = np.lib.stride_tricks.sliding_window_view(
        np.pad(r, ((0, 0), (25, 25)), mode="symmetric"), 51, axis=1
    )
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="All-NaN slice encountered")
        return r - np.nanmedian(w, axis=2)


def conditional(stats):
    # 91 independent two-event stars and one three-event star. The 3-star
    # minimum survival follows by subtracting the required two spacings.
    doubles = int(stats["multi_hit_stars"]) - 1
    ratio = stats["chasm_ratio"]

    def first_double(x):
        return (
            2
            * doubles
            * (1 - x)
            * (1 - ratio * x) ** (2 * (doubles - 1))
            * max(1 - 2 * ratio * x, 0) ** 3
        )

    def first_triple(x):
        return 6 * (1 - 2 * x) ** 2 * (1 - ratio * x) ** (2 * doubles)

    a = quad(first_double, 0, 0.5 / ratio)[0] + quad(first_triple, 0, 1 / ratio)[0]
    probs = {}
    for tol in [0.0039, 0.004, 0.0074, 0.05]:
        x = tol / 22.75
        probs[str(tol)] = 1 - (1 - x) ** (2 * doubles) * (1 - 2 * x) ** 3
    return dict(probability_by_nm=probs, ratio_tail=a, doubles=doubles, pairs=doubles + 3)


def event(i, ref):
    u = slice(B - 5, B + 6)
    y = r[i, u]
    err = e[i, u]
    assert np.allclose(err, ref["err_pm5"], atol=0.00005, rtol=0)
    assert np.allclose(y, ref["res_pm5"], atol=0.00005, rtol=0)
    assert np.all(n[i, u] == 3) and ok[i, B] and clean[i]
    fixed = fit(y, err)
    free = fit(y, err, True)
    peak = B - 2 + np.argmax(z[i, B - 2 : B + 3])
    assert peak == np.nanargmax(np.where(ok[i], z[i], np.nan))
    out = detail(r[i], e[i], B)
    quoted_core = ref["lambda_bary_core_nm"]
    out.update(
        tid=int(t[i]),
        peak=peak,
        peak_score=z[i, peak],
        quoted_b0=ref["snr_mf_b0"],
        maxerr=np.max(abs(err - ref["err_pm5"])),
        maxres=np.max(abs(y - ref["res_pm5"])),
        max_z=max(y / err),
        over2=int(np.sum(y / err > 2)),
        peak_bin_flux=f[i, B],
        single_chi2=np.sum((y / err) ** 2) - np.max((y / err) ** 2),
        fixed=fixed,
        free=free,
        fwhm=free["sigma"] * np.sqrt(8 * np.log(2)),
        quoted_core=quoted_core,
        centers={},
        mederr=mederr[i],
        noise=mederr[i] / np.median(mederr[clean]),
        ca_z=z[i, ca],
        companion_z=z[i, companion],
        nearest_bad=min(abs(np.flatnonzero(n[i] != 3) - B)),
        unfiltered=score(raw[i], e[i])[peak],
        leave_out=score(loo[i], e[i])[peak],
        loo_center=846 + 0.025 * (B + fit(loo[i, u], err)["mu"]),
    )
    for label, thr, width in [
        ("core", 0.15 * y[5], 2),
        ("abs", 0.15, 2),
        ("wide", 0.15 * y[5], 5),
        ("three", 0.15 * y[5], 3),
    ]:
        weights = np.where((y > thr) & (abs(X) <= width), y, 0)
        out["centers"][label] = 846 + 0.025 * (B + np.average(X, weights=weights))
    out["centers"]["lsf"] = 846 + 0.025 * out["lsf"]
    # Fixed, deposited 11-bin profiles alone, with worst rounding envelope.
    a = np.array(ref["res_pm5"])
    b = np.array(ref["err_pm5"])

    def mf(v, s):
        return np.sum(v * G / s**2) / np.linalg.norm(G / s)

    out["rounded_b0"] = mf(a, b)
    # Bound terms separately, respecting the sign of each residual.
    num = np.sum((a + 0.00005) * G / (b - np.sign(a + 0.00005) * 0.00005) ** 2)
    out["rounding_upper"] = num / np.linalg.norm(G / (b + 0.00005))
    return out


def scans():
    data = np.genfromtxt("controls.csv", delimiter=",", names=True, dtype=None, encoding="utf8")
    totals = []
    for h in [1, 2]:
        for same in [False, True]:
            sel = data[(data["hit"] == h) & ((data["same"] == 1) | (not same))]
            a = sel[sel["ok"] == 1]
            totals.append(
                dict(
                    hit=h,
                    same=same,
                    total=len(sel),
                    usable=len(a),
                    max783=max(a["z783"]),
                    maxnear=np.nanmax(sel["nearmax"]),
                    mean=np.mean(a["z783"]),
                    std=np.std(a["z783"]),
                    ratio=np.median(sel["ratio"]),
                    median_err=np.median(sel["mederr"]),
                    other=np.nanmedian(a["other_mean"]),
                )
            )
    return totals


def venus():
    rows = (
        Path("data/venus_gaia.txt").read_text().split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    )
    src = next(csv.DictReader(open("data/source.csv")))
    a, b = np.deg2rad([float(src["ra"]), float(src["dec"])])
    out = []
    states = Path("data/state.txt").read_text().split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    u = [np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]
    for row, state, event_data in zip(rows, states, events, strict=True):
        v = float(np.array(state.split(",")[5:8], float) @ u)
        date, utc, ra, dec, mag, _ = row.split()
        x, y = np.deg2rad([float(ra), float(dec)])
        sep = np.rad2deg(np.arccos(np.sin(b) * np.sin(y) + np.cos(b) * np.cos(y) * np.cos(x - a)))
        out.append(
            dict(
                date=date,
                utc=utc,
                sep_deg=sep,
                mag=float(mag),
                v=v,
                spacecraft_lsf=event_data["centers"]["lsf"] / (1 + v / 299792.458),
            )
        )
    return out


if __name__ == "__main__":
    pub = json.loads(Path("data/results_summary.json").read_text())
    d = np.load("data/target.npz")
    t = d["transit_id"]
    assert np.all(d["source_id"] == SID) and len(set(t)) == len(t)
    meta = {int(x["transit_id"]): x for x in csv.DictReader(open("data/ccd.csv"))}
    times = d["obs_time_rv"]
    f = d["flux"].astype(float)
    e = d["flux_error"].astype(float)
    n = d["counts"]
    clean = d["clean"]
    others = ~np.isin(t, HITS)
    indices = [np.flatnonzero(t == h)[0] for h in HITS]
    template = np.nanmedian(f[clean], axis=0)
    raw = f - template
    r = rolling(raw)
    loo = rolling(f - np.nanmedian(f[clean & others], axis=0))
    mederr = np.nanmedian(e, axis=1)
    z = score(r, e)
    ok = valid(f, e, n)
    ca = 803 + np.argmin(template[803:835])
    companion = round((865.585 * 854.444 / 866.452 - 846) / 0.025)
    rows = []
    for i in np.argsort(times):
        tid = int(t[i])
        flags = meta[tid]
        rows.append(
            dict(
                transit_id=tid,
                tcb_days=times[i],
                fov=(tid >> 15) & 3,
                row=(tid >> 12) & 7,
                clean=int(clean[i]),
                valid783=int(ok[i, B]),
                nccd=d["combined_ccds"][i],
                deblended=d["deblended_ccds"][i],
                contaminated=int(d["is_contaminated"][i]),
                normalization=d["normalisation_method"][i],
                n783=n[i, B],
                mederr=mederr[i],
                z783=z[i, B],
                z784=z[i, B + 1],
                **{
                    k: flags[k]
                    for k in ["is_ccd_valid", "ccd_invalid_reason", "ccd_status", "ccd_used_in_combine"]
                },
            )
        )
    write_csv("epochs.csv", rows)
    pixels = []
    for i in indices:
        for b in B + X:
            pixels.append(
                dict(
                    transit_id=t[i],
                    bin=b,
                    nm=round(846 + 0.025 * b, 3),
                    flux=f[i, b],
                    error=e[i, b],
                    median=template[b],
                    baseline=raw[i, b] - r[i, b],
                    residual=r[i, b],
                    snr=r[i, b] / e[i, b],
                    contributors=n[i, b],
                    pass25=int(ok[i, b]),
                )
            )
    write_csv("pixels.csv", pixels)
    events = [event(i, pub["hits"]["hit" + str(k)]) for k, i in enumerate(indices, 1)]
    dt = abs(np.diff(times[indices])[0])
    timing = []
    for m in [np.ones_like(clean), clean, clean & ok[:, B]]:
        x = times[m]
        gap = np.abs(x[:, None] - x)[np.triu_indices(len(x), 1)]
        timing.append(dict(n=len(x), pairs=len(gap), close=int((gap <= dt).sum()), p=np.mean(gap <= dt)))
    diffs = {k: abs(events[0]["centers"][k] - events[1]["centers"][k]) for k in events[0]["centers"]}
    non = clean & others
    stack = np.sum(r[non, B - 5 : B + 6] * G / e[non, B - 5 : B + 6] ** 2) / np.linalg.norm(
        G / e[non, B - 5 : B + 6]
    )
    norm = (r / e)[non]
    m = ok[non, :-1] & ok[non, 1:]
    stats = dict(
        events=events,
        differences=diffs,
        dt=dt,
        timing=timing,
        q=math.hypot(*[v["b0"] for v in events]),
        uq=math.hypot(*[v["rounding_upper"] for v in events]),
        e_nm=0.025 * math.hypot(*[v["fiterr"] for v in events]),
        control=z[t == pub["hits"]["control_same_pa"]["transit_id"], B][0],
        stack=stack,
        othermax=np.nanmax(z[others, B : B + 2]),
        other_clean_max=np.nanmax(z[non, B : B + 2]),
        corr=np.corrcoef(norm[:, :-1][m], norm[:, 1:][m])[0, 1],
        mf_sd=np.std(z[non][ok[non]]),
        ca_bin=ca,
        ca_nm=846 + 0.025 * ca,
        companion=companion,
        comp_nm=846 + 0.025 * companion,
        conditional=conditional(pub["statistics"]),
        scans=scans(),
        venus=venus(),
    )
    ph = json.loads(Path("data/phot.json").read_text())
    stats["phot"] = dict(
        file=ph["path"],
        sha256=ph["sha256"],
        count=len(ph["rows"]),
        missing=sum(v["rp_mag"] is None or not np.isfinite(v["rp_mag"]) for v in ph["rows"]),
        hits=[
            {k: (v if v is not None and np.isfinite(v) else None) for k, v in row.items()}
            for row in ph["rows"]
            if row["transit_id"] in HITS
        ],
    )
    Path("target.json").write_text(
        json.dumps(stats, indent=2, default=lambda v: v.item(), allow_nan=False) + "\n"
    )
