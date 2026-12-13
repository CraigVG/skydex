"""Common reduction of Gaia DR4 epoch spectra, retaining sparse CCD masks."""

import numpy as np
from scipy.ndimage import correlate1d, maximum_filter1d
from scipy.optimize import curve_fit

SID = 6840450861648293504
HITS = [61549020668122675, 64137114522928796]
X = np.arange(-5, 6)
G = np.exp(-0.5 * (X / 1.27) ** 2)
B = 783


def score(r, e):
    inv = 1 / e**2
    return correlate1d(r * inv, G, axis=-1) / np.sqrt(correlate1d(inv, G * G, axis=-1))


def valid(f, e, n):
    bad = (n != 3) | (~np.isfinite(f + e)) | (e <= 0)
    m = ~maximum_filter1d(bad, 51, axis=-1)
    m[..., :25] = False
    m[..., 936:] = False
    return m


def fit(y, e, free=False):
    def model(x, a, mu, s=1.27):
        return a * np.exp(-0.5 * ((x - mu) / s) ** 2)

    p0 = [max(y), 0, 1.27] if free else [max(y), 0]
    try:
        p, c = curve_fit(model, X, y, p0=p0, sigma=e, absolute_sigma=True, maxfev=300)
        err = np.sqrt(np.diag(c))
        return dict(
            a=p[0],
            mu=p[1],
            mu_err=err[1],
            sigma=abs(p[2]) if free else 1.27,
            sigma_err=err[2] if free else 0.0,
            chi2=np.sum(((y - model(X, *p)) / e) ** 2),
        )
    except (ValueError, RuntimeError):
        return dict(a=0.0, mu=0.0, mu_err=999.0, sigma=0.0, sigma_err=999.0, chi2=999.0)


def detail(r, e, k):
    y = r[k - 5 : k + 6].astype(float)
    err = e[k - 5 : k + 6].astype(float)
    p = fit(y, err)
    free = fit(y, err, True)
    # Positive core within +/- 2 of the local raw maximum, above 15% of peak.
    w = np.where((abs(X) <= 2) & (y > 0.15 * y[5]), y, 0)
    mu = np.average(X, weights=w)
    sd = np.sqrt(np.average((X - mu) ** 2, weights=w))
    skew = np.average((X - mu) ** 3, weights=w) / sd**3 if sd else 99.0
    z = (r / e)[k - 20 : k + 21]
    out = ((abs(z) > 3.5) & (abs(np.arange(-20, 21)) > 5)).sum()
    return dict(
        core=k + mu,
        lsf=k + p["mu"],
        sigma=free["sigma"],
        red=p["chi2"] / 9,
        skew=skew,
        out=int(out),
        b0=float(np.sum(y * G / err**2) / np.linalg.norm(G / err)),
        amp=p["a"],
        fiterr=p["mu_err"],
    )


def table(path):
    import pyarrow.parquet as pq

    p = pq.ParquetFile(path).read(use_threads=False)

    def col(k):
        return p[k].combine_chunks().to_numpy(zero_copy_only=False)

    d = {
        k: col(k)
        for k in [
            "source_id",
            "transit_id",
            "obs_time_rv",
            "combined_ccds",
            "deblended_ccds",
            "is_contaminated",
            "normalisation_method",
        ]
    }
    for k in ["flux", "flux_error"]:
        d[k] = p[k].combine_chunks().values.to_numpy().reshape(-1, 961)
    n = np.broadcast_to(d["combined_ccds"][:, None], d["flux"].shape).astype("i1")
    ix = p["index"].combine_chunks()
    counts = p["combined_ccd_in_index"].combine_chunks()
    assert np.array_equal(ix.offsets.to_numpy(), counts.offsets.to_numpy())
    n[np.repeat(np.arange(len(n)), np.diff(ix.offsets.to_numpy())), ix.values.to_numpy()] = (
        counts.values.to_numpy()
    )
    d["counts"] = n
    d["clean"] = (d["combined_ccds"] == 3) & (d["deblended_ccds"] == 0) & ~d["is_contaminated"]
    return d


def groups(d):
    ids = d["source_id"]
    assert np.all(np.diff(ids) >= 0)
    z = np.r_[0, np.flatnonzero(np.diff(ids)) + 1, len(ids)]
    for a, b in zip(z, z[1:]):
        j = np.arange(a, b)
        j = j[d["clean"][j]]
        j = j[np.argsort(d["obs_time_rv"][j])]
        j = j[np.diff(d["obs_time_rv"][j], prepend=-np.inf) > 0.001]
        if len(j) >= 8 and ids[a] != SID:
            yield int(ids[a]), j
