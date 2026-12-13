"""Conditional randomization on Gaia event tuples. Execute large runs on spot VM."""

from pathlib import Path
import numpy as np
from collections import defaultdict, Counter
from itertools import combinations
import json, sys, gzip
from fetch import sample
from spectra import SID


def clean(r):
    return r["good"] and r["other"] < 5 and r["low"] > -5


def off_ca(r):
    return min(abs(r["k"] - b) for b in (161, 338, 818)) > 20


def shape(r):
    return 0.90 <= r["sigma"] <= 1.70 and r["red"] <= 1.5 and abs(r["skew"]) <= 0.6 and r["out"] <= 1


def cohort(groups, mode):
    # 'double' keeps isolated singles for the background event pool.
    if mode == "all":
        return groups
    if mode == "isolated":
        return {
            sid: [r for r in rows if clean(r)] for sid, rows in groups.items() if any(map(clean, rows))
        }
    return {
        sid: rows
        for sid, rows in groups.items()
        if len(rows) <= 2 and all(map(clean, rows)) and (mode == "double" or all(map(off_ca, rows)))
    }


def metrics(x, y, core, lsf, q2, ok):
    dc = np.abs(core[x] - core[y]) * 0.025
    dl = np.abs(lsf[x] - lsf[y]) * 0.025
    q = (q2[x] + q2[y]) >= 7.661**2
    box = ok[x] & ok[y]
    return dict(
        core004=dc <= 0.004,
        core0074=dc <= 0.0074,
        core050=dc <= 0.05,
        lsf004=dl <= 0.004,
        lsf0074=dl <= 0.0074,
        lsf050=dl <= 0.05,
        core_q=(dc <= 0.004) & q,
        core_box=(dc <= 0.004) & q & box,
        lsf_box=(dl <= 0.0074) & q & box,
        # Sensitivity evaluated at the reproduced LSF separation and score
        observed_box=(dl <= target["differences"]["lsf"]) & (q2[x] + q2[y] >= target["q"] ** 2) & box,
    )


def interval(p, n):
    z = 1.95996398454
    center = (p + z * z / (2 * n)) / (1 + z * z / n)
    radius = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [max(0.0, center - radius), min(1.0, center + radius)]


def randomize(data, kind, trials, seed):
    events = [r for rows in data.values() for r in rows]
    b = np.array([r["b0"] for r in events])
    core = np.array([r["core"] for r in events])
    lsf = np.array([r["lsf"] for r in events])
    ok = np.array([shape(r) for r in events])
    strata = np.digitize([r["sn"] for r in events], [12, 20, 40])
    pair_ix = []
    start = 0
    for rows in data.values():
        pair_ix.extend(combinations(range(start, start + len(rows)), 2))
        start += len(rows)
    published = kind == "published"
    if published:
        pair_ix = [(2 * i, 2 * i + 1) for i in range(91)] + list(combinations(range(182, 185), 2))
    i, j = np.array(pair_ix).T
    assert len(events) > max(j)
    result = dict(
        events=len(events),
        sources=len(data),
        pairs=len(i),
        trials=trials,
        shape_pass=int(ok.sum()),
        multiplicity=dict(Counter(map(len, data.values()))),
        integer_score_percentiles=np.percentile(b, [10, 50, 90]).tolist(),
    )
    if not published:
        obs = metrics(i, j, core, lsf, b * b, ok)
        result["observed"] = {k: int(mask.sum()) for k, mask in obs.items()}
        result["matched_stars"] = {
            k: len({events[idx]["sid"] for idx in i[mask]}) for k, mask in obs.items()
        }
        result["closest"] = [
            dict(
                sid=events[i[ix]]["sid"],
                tid1=events[i[ix]]["tid"],
                tid2=events[j[ix]]["tid"],
                dl_nm=abs(lsf[i[ix]] - lsf[j[ix]]) * 0.025,
                q=np.hypot(b[i[ix]], b[j[ix]]),
                both=bool(ok[i[ix]] & ok[j[ix]]),
            )
            for ix in np.argsort(abs(lsf[i] - lsf[j]))[:3]
        ]
        result["ca_pairs"] = int(sum(not off_ca(events[x]) or not off_ca(events[y]) for x, y in pair_ix))
        result["ca_locks"] = int(
            sum(
                not off_ca(events[x]) or not off_ca(events[y])
                for x, y in zip(i[obs["lsf004"]], j[obs["lsf004"]])
            )
        )
    rng = np.random.default_rng(seed)
    successes = Counter()
    counts = Counter()
    # Random bijection on complete event records, including singles. Stars retain
    # their multiplicities. A separate sensitivity run permutes within SNR bands.
    parts = [np.where(strata == k)[0] for k in range(4)] if kind == "stratified" else [np.arange(len(b))]
    batch = max(4, min(128, 300000 // len(i)))
    for first in range(0, trials, batch):
        size = min(batch, trials - first)
        draws = np.empty((size, len(b)), dtype="i4")
        for ix in parts:
            draws[:, ix] = rng.permuted(np.broadcast_to(ix.astype("i4"), (size, len(ix))), axis=1)
        vals = metrics(draws[:, i], draws[:, j], core, lsf, b * b, ok)
        for k, mask in vals.items():
            successes[k] += int(mask.any(axis=1).sum())
            counts[k] += int(mask.sum())
    result["null"] = {}
    for k, a in successes.items():
        p = a / trials
        result["null"][k] = dict(any=p, expected=counts[k] / trials, mc95=interval(p, trials))
    return result


def summarize(shards):
    return dict(
        files=len(shards),
        positive=sum(len(s["pos"]) for s in shards),
        **{
            key: sum(s[key] for s in shards)
            for key in ["n", "epochs", "he", "high", "tests", "neg", "size", "bright"]
        },
    )


def analyze(shards, trials):
    pilot, main = shards[:80], shards[80:]
    assert all(not s["pilot"] for s in main)
    assert len(set(s["name"] for s in shards)) == len(shards)
    bounds = sorted((s["lo"], s["hi"]) for s in main)
    assert all(x[1] < y[0] for x, y in zip(bounds, bounds[1:]))
    results = dict(pilot=summarize(pilot), main=summarize(main))
    groups = defaultdict(list)
    for s in main:
        for row in s["pos"]:
            assert row["sid"] != SID
            groups[row["sid"]].append(row)
    assert all(len({v["tid"] for v in g}) == len(g) for g in groups.values())
    results["ca"] = np.sum([s["ca"] for s in main if s["ca"]], axis=0).tolist()
    for idx, (kind, limit) in enumerate(
        [
            ("all", 2000),
            ("isolated", 12000),
            ("double", 30000),
            ("offca", 50000),
            ("stratified", 50000),
            ("published", 50000),
        ]
    ):
        data = cohort(groups, kind)
        r = randomize(data, kind, min(trials, limit), 975 + idx)
        print(kind, r["events"], r["pairs"], r.get("observed"), r["null"]["core004"]["any"], flush=True)
        results[kind] = r
    return results


if __name__ == "__main__":
    target = json.loads(Path("target.json").read_text())
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 50000
    if sys.argv[1] == "replay":
        with gzip.open("sample.json.gz", "rt") as fp:
            shards = json.load(fp)
    else:
        names = sample()[: int(sys.argv[1])]
        shards = [json.loads((Path("stats") / (name + ".json")).read_text()) for name in names]
        assert [s["name"] for s in shards] == names
        # Discard unused values and ill-constrained fit covariance metadata.
        for s in shards:
            for r in s["pos"]:
                for k in ["fiterr", "amp", "peak", "raw", "b"]:
                    r.pop(k, None)
        with open("sample.json.gz", "wb") as fp:
            fp.write(
                gzip.compress(
                    json.dumps(shards, separators=(",", ":"), allow_nan=False).encode(), mtime=0
                )
            )
    results = analyze(shards, limit)
    Path("chance.json").write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")
