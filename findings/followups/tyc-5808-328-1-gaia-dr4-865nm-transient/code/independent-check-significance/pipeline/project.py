"""Exact shuffle means, projections and delete-one-shard sampling errors (VM)."""

from scipy.spatial import cKDTree
import numpy as np
import json, gzip
from collections import defaultdict
from chance import cohort, shape
from pathlib import Path


def estimates(sample, kind):
    grouped = defaultdict(list)
    for idx, s in enumerate(sample):
        for r in s["pos"]:
            r["shard"] = idx
            grouped[r["sid"]].append(r)
    cohort_rows = cohort(grouped, kind)
    rows = [r for group in cohort_rows.values() for r in group]
    shard = np.array([r["shard"] for r in rows])
    assert len(rows) == len({(r["sid"], r["tid"]) for r in rows})
    n = len(sample)

    def omitting(x):
        return np.r_[x.sum(), x.sum() - x]

    stars = omitting(np.array([s["high"] for s in sample]))
    total = omitting(np.array([s["n"] for s in sample]))
    slots = omitting(np.bincount(shard, minlength=n))
    pairs = omitting(
        np.bincount(
            [v[0]["shard"] for v in cohort_rows.values()],
            [len(v) * (len(v) - 1) // 2 for v in cohort_rows.values()],
            minlength=n,
        )
    )
    prof = np.array([shape(r) for r in rows])
    b0 = np.array([r["b0"] for r in rows])
    out = {}
    for metric, sep in [("core", 0.004), ("lsf", 0.0074)]:
        w = np.array([r[metric] for r in rows])
        i, j = cKDTree(w[:, None]).query_pairs(sep / 0.025, output_type="ndarray").T
        for box in [False, True]:
            sel = (prof[i] & prof[j] & (np.hypot(b0[i], b0[j]) >= 7.661)) if box else (i >= 0)
            left, right = shard[i[sel]], shard[j[sel]]
            # Count each distinct event pair once. If both arose in the
            # same shard that pair disappears only once when deleting it.
            losses = np.bincount(np.r_[left, right[right != left]], minlength=n)
            close = np.r_[len(left), len(left) - losses]
            mu = pairs * close * 2 / slots / (slots - 1)
            name = metric + ("_box" if box else "")
            estimates = {}
            for basis, m in [
                ("sample", mu),
                ("eligible", mu * 67450 / stars),
                ("parent", mu * 628969 / total),
                ("all_high", mu * 628969 / stars),
            ]:
                se = np.sqrt((n - 1) / n * np.sum((m[1:] - m[1:].mean()) ** 2))
                estimates[basis] = dict(mu=m[0], se=se, poisson_any=-np.expm1(-m[0]))
            out[name] = estimates
    return out


if __name__ == "__main__":
    with gzip.open("sample.json.gz", "rt") as f:
        main = json.load(f)[80:]
    res = {k: estimates(main, k) for k in ["all", "isolated", "double", "offca"]}
    Path("projections.json").write_text(json.dumps(res, indent=2, allow_nan=False) + "\n")
