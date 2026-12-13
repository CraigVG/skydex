"""Spot VM. Use every shard in the target's B313 sector, not the random controls."""

from pathlib import Path
import subprocess, warnings, csv
from hashlib import md5
import numpy as np
from spectra import HITS, SID, B, table, groups, valid, score
from survey import detrend
from fetch import manifest, BASE, TARGET


def inspect(name):
    url, h = manifest()[name]
    path = Path("target.parquet" if name == TARGET else "sector.parquet")
    if not path.exists() or md5(path.read_bytes()).hexdigest() != h:
        subprocess.run(
            ["curl", "-fsSL", "--retry", "3", "--max-time", "180", BASE + url, "-o", str(path)],
            check=True,
        )
    assert md5(path.read_bytes()).hexdigest() == h
    d = table(path)
    if name == TARGET:
        m = d["source_id"] == SID
        Path("data").mkdir(exist_ok=True)
        np.savez_compressed("data/target.npz", **{k: v[m] for k, v in d.items()})
    for sid, j in groups(d):
        t = d["transit_id"][j]
        for hit, hid in enumerate(HITS, 1):
            dt = ((t >> 17) - (hid >> 17)) * 0.0002048
            sel = (abs(dt) <= 60) & (((t >> 15) & 3) == ((hid >> 15) & 3))
            if not sel.any():
                continue
            f, e, n = [d[k][j] for k in ["flux", "flux_error", "counts"]]
            mask = valid(f, e, n)
            r = detrend(f - np.nanmedian(f, axis=0))
            z = score(r, e)
            med = np.nanmedian(e, axis=1)
            for i in np.flatnonzero(sel):
                row = (int(t[i]) >> 12) & 7

                def at(k):
                    return float(z[i, k]) if mask[i, k] else np.nan

                other = mask[:, B] & ~sel
                neighbors = z[i, B - 4 : B + 6][mask[i, B - 4 : B + 6]]
                yield dict(
                    shard=name,
                    sid=sid,
                    tid=t[i],
                    hit=hit,
                    dt=round(float(dt[i]), 6),
                    row=row,
                    same=int(row == ((hid >> 12) & 7)),
                    ac=int(t[i]) & 4095,
                    ne=len(j),
                    mederr=med[i],
                    ratio=med[i] / np.nanmedian(med[~sel]),
                    ok=int(mask[i, B]),
                    z783=at(B),
                    z784=at(B + 1),
                    nearmax=np.max(neighbors, initial=-np.inf) if len(neighbors) else np.nan,
                    other_n=other.sum(),
                    other_mean=np.nanmean(z[other, B]),
                    other_std=np.nanstd(z[other, B]),
                    ca=at(818),
                )


if __name__ == "__main__":
    warnings.filterwarnings("ignore", category=RuntimeWarning)
    records = []
    for name in sorted(manifest()):
        if name.startswith("B313_001_"):
            records.extend(inspect(name))
            print(name, len(records), flush=True)
    with open("controls.csv", "w") as fp:
        wr = csv.DictWriter(fp, fieldnames=records[0].keys(), lineterminator="\n")
        wr.writeheader()
        wr.writerows(records)
