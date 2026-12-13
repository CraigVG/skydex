"""Run only on the spot VM. Download a bounded queue of MD5-verified ESA files."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from hashlib import md5
from time import sleep
import random, subprocess, sys

BASE = "https://cdn.gea.esac.esa.int/Gaia/gdr4/Golden_sample/RvsEpochSpectrumGoldenSample/"
TARGET = "B313_001_005"


def manifest():
    if not Path("sum").exists():
        subprocess.run(["curl", "-fsSL", "--retry", "2", BASE + "_MD5SUM.txt", "-o", "sum"], check=True)
    return {
        path.split("Sample_")[-1].split(".")[0]: (path[2:], h)
        for h, path in (line.split() for line in Path("sum").read_text().splitlines())
    }


def sample():
    names = sorted(n for n in manifest() if n != TARGET)
    random.Random(975).shuffle(names)
    return names


def fetch(name):
    dest = Path("files") / (name + ".parquet")
    done = Path("stats") / (name + ".json")
    if done.exists() or dest.exists():
        return
    while len(list(Path("files").glob("*.parquet"))) >= 36:
        if Path("stop").exists():
            return
        sleep(1)
    if Path("stop").exists():
        return
    url, h = lookup[name]
    tmp = dest.with_suffix(".part")
    for _ in range(3):
        rc = subprocess.run(
            ["curl", "--max-time", "160", "-fsSL", BASE + url, "-o", str(tmp)]
        ).returncode
        if not rc and md5(tmp.read_bytes()).hexdigest() == h:
            print(name, tmp.stat().st_size, flush=True)
            tmp.replace(dest)
            return
        sleep(3)
    raise RuntimeError(name)


if __name__ == "__main__":
    lookup = manifest()
    for folder in ("files", "stats", "controls"):
        Path(folder).mkdir(exist_ok=True)
    names = sample()[: int(sys.argv[1])] if sys.argv[1].isdigit() else sys.argv[1:]
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch, names))
