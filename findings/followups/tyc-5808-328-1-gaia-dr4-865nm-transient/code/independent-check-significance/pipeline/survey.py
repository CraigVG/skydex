"""Spot VM only. Exact-error positive and negative peak survey on random ESA shards."""

from pathlib import Path
import json, sys, time, warnings
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from spectra import B, table, groups, valid, score, detail
from fetch import sample, manifest


def detrend(r):
    import bottleneck as bn

    padded = np.pad(r, ((0, 0), (25, 25)), mode="symmetric")
    return r - bn.move_median(padded, 51, min_count=1)[:, 50:]


def reduce_one(name):
    out = Path("stats") / (name + ".json")
    if out.exists():
        return
    path = Path("files") / (name + ".parquet")
    if not path.exists():
        return
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    d = table(path)
    f, e, n = d["flux"], d["flux_error"], d["counts"]
    st = dict(
        name=name,
        pilot=name in pilot,
        md5=hashes[name][1],
        size=path.stat().st_size,
        n=0,
        epochs=0,
        high=0,
        bright=0,
        he=0,
        neg=0,
        tests=0,
        pos=[],
        ca=[],
        lo=int(d["source_id"][0]),
        hi=int(d["source_id"][-1]),
    )
    # Exact medians for every star. Mask non-finite samples, no smoothing of errors.
    mederr = np.nanmedian(e, axis=1)
    rows = []
    for sid, j in groups(d):
        if sid in bright:
            st["bright"] += 1
            continue
        st["n"] += 1
        st["epochs"] += len(j)
        sn = 1 / np.nanmedian(mederr[j])
        if not sn >= 8:
            continue
        st["high"] += 1
        st["he"] += len(j)
        med = np.nanmedian(f[j], axis=0)
        r = f[j] - med
        if name not in pilot:
            r = detrend(r)
        err = e[j]
        ok = valid(f[j], err, n[j])
        s = score(r, err)
        ok &= np.isfinite(s)
        st["tests"] += int(ok.sum())
        s[~ok] = 0
        st["neg"] += int((s.min(axis=1) <= -5).sum())
        for i in np.flatnonzero(s.max(axis=1) >= 5):
            b = int(np.argmax(s[i]))
            k = b - 2 + int(np.argmax(r[i, b - 2 : b + 3]))
            row = detail(r[i], err[i], k)
            row.update(
                sid=sid,
                tid=int(d["transit_id"][j[i]]),
                sn=float(sn),
                b=b,
                k=k,
                peak=float(s[i, b]),
                low=float(np.min(s[i])),
                other=float(np.max(np.where(abs(np.arange(961) - b) > 10, s[i], 0))),
                good=bool(ok[i, k]),
                raw=float(r[i, k] / err[i, k]),
            )
            st["pos"].append(row)
        # Use a data-derived Ca triplet minimum per star rather than ignoring its RV.
        ca = 803 + int(np.nanargmin(med[803:835]))
        rows.append(
            [
                [
                    int(ok[:, k].sum()),
                    int((s[:, k] >= 5).sum()),
                    int((s[:, k] <= -5).sum()),
                    float(s[:, k].sum()),
                    float((s[:, k] ** 2).sum()),
                ]
                for k in [B, ca - 35, ca + 35, ca]
            ]
        )
    if rows:
        st["ca"] = np.sum(rows, axis=0).tolist()
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps(st, default=float))
    tmp.replace(out)
    path.unlink()
    print(name, st["n"], st["high"], len(st["pos"]), st["neg"], flush=True)


if __name__ == "__main__":
    names = sample()[: int(sys.argv[1])]
    pilot = set(sample()[:80])
    hashes = manifest()
    bright = set(np.atleast_1d(np.loadtxt("bright.csv", dtype=np.int64, skiprows=1)))
    assert len(bright) > 1000
    with ProcessPoolExecutor(6) as pool:
        for _ in range(3600):
            left = [n for n in names if not (Path("stats") / (n + ".json")).exists()]
            if not left or Path("stop").exists():
                break
            ready = [n for n in left if (Path("files") / (n + ".parquet")).exists()]
            if ready:
                list(pool.map(reduce_one, ready))
            else:
                time.sleep(1)
    print("remaining", len(left))
