"""Verify same-transit RP photometry on VM. Use ESA's source-sorted shard index."""

from pathlib import Path
from hashlib import sha256
from spectra import SID, HITS
import pyarrow.parquet as pq
import numpy as np, subprocess, json

base = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/"
manifest = subprocess.check_output(["curl", "-fsSL", base + "_data_file_sizes.txt"]).decode()
paths = [line.split() for line in manifest.splitlines() if "/region=B313/sector_001/" in line]
lo, hi = 0, len(paths)
while lo < hi:
    i = (lo + hi) // 2
    path, size = paths[i]
    tmp = Path("ep.parquet")
    subprocess.run(
        ["curl", "--max-time", "180", "-fsSL", "--retry", "2", base + path[2:], "-o", str(tmp)],
        check=True,
    )
    assert tmp.stat().st_size == int(size)
    p = pq.ParquetFile(tmp)
    ids = p.read(columns=["source_id"])["source_id"].to_numpy()
    print(path, ids.min(), ids.max(), flush=True)
    if SID < ids.min():
        hi = i
    elif SID > ids.max():
        lo = i + 1
    else:
        cols = ["source_id", "transit_id", "g_mag", "rp_mag", "bp_mag"]
        assert set(cols) <= set(p.schema.names), p.schema.names
        t = p.read(columns=cols)
        rows = t.take(np.flatnonzero(ids == SID)).to_pylist()
        assert all(any(r["transit_id"] == h for r in rows) for h in HITS)
        with open("phot.json", "w") as fp:
            json.dump(dict(path=path, sha256=sha256(tmp.read_bytes()).hexdigest(), rows=rows), fp)
        print([r for r in rows if r["transit_id"] in HITS])
        break
else:
    raise ValueError("No photometry for target")
