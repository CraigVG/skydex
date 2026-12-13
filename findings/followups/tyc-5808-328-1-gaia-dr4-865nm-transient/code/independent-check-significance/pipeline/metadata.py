"""Public metadata and Gaia-observer ephemerides. Small requests only."""

import requests
from sources import DATA

SID = 6840450861648293504
TAP = "https://gea.esac.esa.int/tap-server/tap/sync"
queries = {
    "ccd": f"SELECT * FROM gaiadr4.rvs_transit_description WHERE source_id={SID}",
    "source": f"SELECT source_id,ra,dec,grvs_mag,radial_velocity,parallax FROM gaiadr4.gaia_source WHERE source_id={SID}",
}
if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    for tag, q in queries.items():
        r = requests.get(
            TAP, params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q), timeout=90
        )
        r.raise_for_status()
        assert "source_id" in r.text.splitlines()[0]
        (DATA / (tag + ".csv")).write_bytes(r.content)
        print(r.text[:300])
    params = dict(
        format="json",
        COMMAND="'299'",
        CENTER="'500@-139479'",
        EPHEM_TYPE="'OBSERVER'",
        TLIST="'2457707.426574375,2457754.22659434'",
        QUANTITIES="'1,9'",
        ANG_FORMAT="'DEG'",
        EXTRA_PREC="'YES'",
        TIME_DIGITS="'FRACSEC'",
    )
    r = requests.get("https://ssd.jpl.nasa.gov/api/horizons.api", params=params, timeout=60)
    print(r.url)
    r.raise_for_status()
    result = r.json()["result"]
    print(result[:500], result.partition("$$SOE")[2][:220])
    (DATA / "venus.txt").write_text(result)
    vec = dict(
        format="json",
        COMMAND="'-139479'",
        CENTER="'500@0'",
        EPHEM_TYPE="'VECTORS'",
        TIME_TYPE="'UT'",
        TLIST=params["TLIST"],
        REF_PLANE="'FRAME'",
        VEC_TABLE="'2'",
        CSV_FORMAT="'YES'",
        OUT_UNITS="'KM-S'",
    )
    r = requests.get("https://ssd.jpl.nasa.gov/api/horizons.api", params=vec, timeout=60)
    r.raise_for_status()
    result = r.json()["result"]
    assert "$$SOE" in result, result[:300]
    (DATA / "gaia_vectors.txt").write_text(result)
    # obs_time_rv already includes the Roemer correction. Undo it to first order.
    import math, csv

    src = next(csv.DictReader(open(DATA / "source.csv")))
    a, b = [math.radians(float(src[k])) for k in ["ra", "dec"]]
    u = [math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)]
    times = []
    for line in result.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines():
        fields = line.split(",")
        delay = sum(float(x) * v for x, v in zip(fields[2:5], u)) / 299792.458
        times.append(str(float(fields[0]) - delay / 86400))
    for query, name in [(params, "venus_gaia"), (vec, "state")]:
        query["TLIST"] = "'" + ",".join(times) + "'"
        r = requests.get("https://ssd.jpl.nasa.gov/api/horizons.api", params=query, timeout=60)
        r.raise_for_status()
        result = r.json()["result"]
        assert "$$SOE" in result, result[:300]
        (DATA / (name + ".txt")).write_text(result)
