"""Lightweight, archive-independent cross-checks of the committed receipts."""

from pathlib import Path
import csv, json, math


def read(name):
    return list(csv.DictReader(Path(name).read_text().splitlines()))


pixels = read("pixels.csv")
epochs = read("epochs.csv")
controls = read("controls.csv")
t = json.loads(Path("target.json").read_text())
for k, hit in enumerate(t["events"], 1):
    key = str(hit["tid"])
    window = [p for p in pixels if p["transit_id"] == key]
    assert [int(p["bin"]) for p in window] == list(range(778, 789))
    assert all(int(p["contributors"]) == 3 for p in window)
    assert all(p["pass25"] == "1" for p in window if int(p["bin"]) in (783, 784))
    for p in window:
        y = float(p["flux"]) - float(p["median"]) - float(p["baseline"])
        assert math.isclose(y, float(p["residual"]), abs_tol=1e-12)
    center, stored = 783, hit["b0"]
    g = [math.exp(-0.5 * ((int(p["bin"]) - center) / 1.27) ** 2) for p in window]
    a = sum(x * float(p["residual"]) / float(p["error"]) ** 2 for x, p in zip(g, window))
    b = sum((x / float(p["error"])) ** 2 for x, p in zip(g, window))
    assert math.isclose(a / math.sqrt(b), stored, abs_tol=1e-9)
    row = next(r for r in epochs if r["transit_id"] == key)
    assert row["clean"] == row["valid783"] == "1"
    assert int(row["row"]) == (int(key) >> 12) & 7
    neighbors = [r for r in controls if int(r["hit"]) == k]
    assert len({r["sid"] for r in neighbors}) == len(neighbors)
    assert all(abs(float(r["dt"])) <= 60 and r["tid"] != key for r in neighbors)
    assert all(((int(r["tid"]) >> 15) & 3) == int(row["fov"]) for r in neighbors)
    assert sum(r["same"] == r["ok"] == "1" for r in neighbors) == t["scans"][2 * k - 1]["usable"]
    print(key, "per-bin, filter and control checks OK")
if Path("chance.json").exists():
    c = json.loads(Path("chance.json").read_text())
    assert c["main"]["files"] == 800 and c["pilot"]["files"] == 80
    for mode in ["all", "isolated", "double", "offca", "stratified"]:
        r = c[mode]
        assert sum(int(k) * n for k, n in r["multiplicity"].items()) == r["events"]
        assert sum(math.comb(int(k), 2) * n for k, n in r["multiplicity"].items()) == r["pairs"]
        for metric, n in r["observed"].items():
            assert r["matched_stars"][metric] <= n <= r["pairs"]
    assert c["offca"]["observed"] == c["stratified"]["observed"]
    assert c["published"]["pairs"] == 94 and c["published"]["events"] == c["offca"]["events"]
    print("trial accounting OK")
