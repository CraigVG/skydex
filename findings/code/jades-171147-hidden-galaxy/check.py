"""Recalculate the quoted contrasts, line redshift and flux comparison from measurements.csv."""
from pathlib import Path
from statistics import median
import csv
import math

with Path(__file__).with_name("measurements.csv").open() as f:
    rows = list(csv.DictReader(f))
measurements = {(r["sample"], r["quantity"]): r for r in rows}
assert len(measurements) == len(rows)


def value(sample, quantity, key="value"):
    return float(measurements[sample, quantity][key])


for row in rows:
    if row["rms"]:
        error = math.hypot(*(float(row[k]) for k in ("rms", "model", "shift", "scale")))
        assert math.isclose(error, float(row["error"]), rel_tol=1e-6)

g = "1286 g235m"
lines = ("Hb", "O4960", "O5008")
zs = [1e4 * value(g, line, "observed_um") / value(g, line, "rest_A") - 1
      for line in (*lines, "Ha")]
print(f"Median redshift {median(zs):.4f}")
slit = sum(value(g, line) for line in lines)
err = math.hypot(*(value(g, line, "error") for line in lines))
print(f"Slit sum {slit:.1f} ± {err:.1f} in 1e-18 erg/s/cm^2")
sample = "DR5 r=0.15"
for band in ("F182M", "F200W"):
    excess = value(sample, "F210M") - value(sample, band)
    key = "210-" + band[1:4]
    assert math.isclose(excess, value(sample, key), rel_tol=1e-6)
    # Each response gives nJy from one line of unit integrated flux.
    response = [value("SVO F210M", l) - value("SVO " + band, l) for l in lines]
    k = sum(v * value(g, l) for l, v in zip(lines, response)) / slit
    sky = excess / k
    assert math.isclose(sky, value(sample + " lines", band), rel_tol=1e-6)
    print(f"F210M minus {band} {excess:.0f} ± {value(sample, key, 'error'):.0f} nJy")
    print(f"Image sum {sky:.1f}, projected into slit {value('DR5 projection ' + band, '0'):.1f}")
