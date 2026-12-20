#!/usr/bin/env python3
"""Re-fetch public archival inputs for the independent audit of
CWISE J042312.71-430948.4 (Gaia DR4 4839381854199347328 / Euclid DR1 -658029685431635110).

Public archives queried (all unauthenticated, neutral User-Agent):
  - ESA Gaia DR4 bulk CDN77 Parquet (Photometry/EpochPhotometry)
  - ESA Euclid DR1 TAP (dr1.mer_catalogue_wide_survey, dr1.mosaic_product)
  - NASA/IPAC IRSA AWS S3 public bucket nasa-irsa-euclid-dr1 (HTTP Range FITS cutouts)
  - NASA/IPAC IRSA Gator & TAP (neowiser_p1bs_psd, catwise_2020 static & PM photometry)
  - CDS/Harvard VizieR CfA mirror (II/335/galex_ais, II/367/vhs_dr5, II/328/allwise,
    II/365/catwise, II/363/unwise, J/ApJS/234/23/r90cat, J/MNRAS/508/3877/maincat)
  - DESI Legacy Imaging Surveys cutout service (ls-dr10, unwise-neo7)

Optional usage:
  python3 fetch_archive_data.py --out-dir ./raw_downloads
  (analyze.py and default make_figures.py run offline from committed tables.)
"""
from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

HEADERS = {"User-Agent": "python-requests/2.31.0"}

TARGET = {
    "gaia_dr4_source_id": 4839381854199347328,
    "euclid_object_id": -658029685431635110,
    "euclid_tile": 102026584,
    "ra_deg": 65.80297863528469,
    "dec_deg": -43.16345799274541,
}


def http_get(url: str, timeout: int = 45, extra_headers: dict[str, str] | None = None) -> bytes:
    hdrs = dict(HEADERS)
    if extra_headers:
        hdrs.update(extra_headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_vizier(out_dir: Path) -> None:
    ra, dec = TARGET["ra_deg"], TARGET["dec_deg"]
    queries = {
        "galex_ais.tsv": ("II/335/galex_ais", 12, {"-out.all": "1"}),
        "vhs_dr5_target.tsv": ("II/367/vhs_dr5", 15, {"-out.all": "1"}),
        "vhs_dr5_field3arcmin.tsv": ("II/367/vhs_dr5", 180, {"-out": "SrcID,FrameID,RAJ2000,DEJ2000,JMJD,KsMJD,Jap3,e_Jap3,Ksap3,e_Ksap3,pStar"}),
        "allwise_target.tsv": ("II/328/allwise", 12, {"-out.all": "1"}),
        "catwise_target.tsv": ("II/365/catwise", 12, {"-out.all": "1"}),
        "unwise_target.tsv": ("II/363/unwise", 12, {"-out.all": "1"}),
        "gf21_wd.tsv": ("J/MNRAS/508/3877/maincat", 10, {"-out.all": "1"}),
        "assef18_r90_1deg.tsv": ("J/ApJS/234/23/r90cat", 3600, {"-out": "RAJ2000,DEJ2000,W1mag,W2mag,SigPix", "-out.max": "unlimited"}),
    }
    for fname, (src, rs, extra) in queries.items():
        params = {"-source": src, "-c": f"{ra} {dec}", "-c.rs": str(rs), "-out.max": "500"}
        params.update(extra)
        url = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?" + urllib.parse.urlencode(params)
        data = http_get(url, timeout=60)
        (out_dir / fname).write_bytes(data)
        print(f"Saved {fname} ({len(data)} bytes)")


def fetch_irsa(out_dir: Path) -> None:
    ra, dec = TARGET["ra_deg"], TARGET["dec_deg"]
    u_neo = "https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?" + urllib.parse.urlencode({
        "catalog": "neowiser_p1bs_psd",
        "spatial": "cone",
        "objstr": f"{ra} {dec}",
        "radius": "4",
        "radunits": "arcsec",
        "outfmt": "1",
        "selcols": "ra,dec,sigra,sigdec,mjd,w1mpro,w1sigmpro,w1snr,w2mpro,w2sigmpro,w2snr,qual_frame,qi_fact,saa_sep,moon_masked,cc_flags",
    })
    data = http_get(u_neo, timeout=45)
    (out_dir / "neowise_r.tbl").write_bytes(data)
    print(f"Saved neowise_r.tbl ({len(data)} bytes)")

    # CatWISE2020 static and motion-fit photometry counts (ab_flags='00')
    for fname, radius, w2lim in [
        ("catwise_1deg_w2le15p55.csv", 1.0, 15.55),
        ("catwise_0p5deg_w2le16p5.csv", 0.5, 16.5),
    ]:
        q = (
            f"SELECT ra, dec, w1mpro, w2mpro, w1mpro_pm, w2mpro_pm FROM catwise_2020 WHERE "
            f"1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {radius})) "
            f"AND ab_flags='00' AND (w2mpro <= {w2lim} OR w2mpro_pm <= {w2lim})"
        )
        u_tap = "https://irsa.ipac.caltech.edu/TAP/sync?" + urllib.parse.urlencode({
            "REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q, "MAXREC": "20000",
        })
        raw = http_get(u_tap, timeout=120)
        (out_dir / fname).write_bytes(raw)
        print(f"Saved {fname} ({len(raw)} bytes)")


def fetch_euclid_and_cutouts(out_dir: Path, half_px: int = 150) -> None:
    ra, dec = TARGET["ra_deg"], TARGET["dec_deg"]
    q_mer = (
        "SELECT object_id, right_ascension, declination, point_like_prob, ellipticity, "
        "flux_vis_psf, flux_y_templfit, flux_j_templfit, flux_h_templfit, "
        "spurious_flag, det_quality_flag, deblended_flag "
        "FROM dr1.mer_catalogue_wide_survey "
        f"WHERE 1=CONTAINS(POINT('ICRS', right_ascension, declination), CIRCLE('ICRS', {ra}, {dec}, 0.00417))"
    )
    u_mer = "https://eas.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q_mer}
    )
    data = http_get(u_mer, timeout=45)
    (out_dir / "euclid_mer_15arcsec.json").write_bytes(data)
    print(f"Saved euclid_mer_15arcsec.json ({len(data)} bytes)")

    q_mos = (
        "SELECT filter_name, file_name, first_observation_date_time, reference_observation_date_time, "
        "last_observation_date_time FROM dr1.mosaic_product WHERE tile_index=102026584"
    )
    u_mos = "https://eas.esac.esa.int/tap-server/tap/sync?" + urllib.parse.urlencode(
        {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": q_mos}
    )
    mos_raw = http_get(u_mos, timeout=45)
    (out_dir / "euclid_mosaic_product.json").write_bytes(mos_raw)
    print(f"Saved euclid_mosaic_product.json ({len(mos_raw)} bytes)")

    # Download Legacy Survey DECam r-band and unWISE neo7 cutouts
    for fname, layer, scale, size in [
        ("ls_dr10_griz.fits", "ls-dr10", 0.262, 140),
        ("unwise_neo7.fits", "unwise-neo7", 2.75, 32),
    ]:
        cu = f"https://www.legacysurvey.org/viewer/cutout.fits?ra={ra}&dec={dec}&layer={layer}&pixscale={scale}&size={size}"
        raw = http_get(cu, timeout=45)
        (out_dir / fname).write_bytes(raw)
        print(f"Saved {fname} ({len(raw)} bytes)")

    # HTTP Range extraction of small Euclid VIS & NIR-H FITS cutouts from public IRSA S3 bucket
    try:
        import numpy as np
        from astropy.io import fits
        from astropy.wcs import WCS
    except ImportError:
        print("Skipping Euclid S3 range FITS cutouts (requires numpy and astropy).")
        return

    mos_json = json.loads(mos_raw.decode("utf-8"))
    cols = [c["name"] for c in mos_json["metadata"]]
    mos_rows = [dict(zip(cols, r)) for r in mos_json["data"]]
    for band, out_name in [("VIS", "euclid_vis.fits"), ("NIR_H", "euclid_nir-h.fits")]:
        row = next(r for r in mos_rows if r["filter_name"] == band)
        sub = "VIS" if band == "VIS" else "NISP"
        url = f"https://nasa-irsa-euclid-dr1.s3.amazonaws.com/dr1/MER/102026584/{sub}/{row['file_name']}"
        hdr_bytes = http_get(url, timeout=45, extra_headers={"Range": "bytes=0-5759"})
        hdr = fits.Header.fromstring(hdr_bytes.decode("ascii"))
        assert hdr["BITPIX"] == -32 and len(hdr.tostring()) == len(hdr_bytes)
        w = WCS(hdr)
        cx, cy = w.all_world2pix([[ra, dec]], 0)[0]
        ix, iy = int(round(cx)), int(round(cy))
        naxis1 = int(hdr["NAXIS1"])
        y0, y1 = iy - half_px, iy + half_px + 1
        x0, x1 = ix - half_px, ix + half_px + 1
        start_byte = len(hdr_bytes) + y0 * naxis1 * 4
        n_bytes = (y1 - y0) * naxis1 * 4
        block = http_get(url, timeout=90, extra_headers={"Range": f"bytes={start_byte}-{start_byte + n_bytes - 1}"})
        sub_img = np.frombuffer(block, dtype=">f4").reshape(y1 - y0, naxis1)[:, x0:x1].astype(np.float32)
        sub_hdr = hdr.copy()
        sub_hdr["NAXIS1"] = sub_img.shape[1]
        sub_hdr["NAXIS2"] = sub_img.shape[0]
        sub_hdr["CRPIX1"] = float(hdr["CRPIX1"]) - x0
        sub_hdr["CRPIX2"] = float(hdr["CRPIX2"]) - y0
        fits.PrimaryHDU(data=sub_img, header=sub_hdr).writeto(out_dir / out_name, overwrite=True)
        print(f"Saved {out_name} ({sub_img.shape[1]}x{sub_img.shape[0]} px, obs={row['reference_observation_date_time']})")


def fetch_gaia_dr4(out_dir: Path) -> None:
    try:
        import duckdb  # type: ignore[import-not-found]
    except ImportError:
        print("Skipping Gaia DR4 CDN77 Parquet query (duckdb not installed).")
        return
    base = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
    sid = TARGET["gaia_dr4_source_id"]
    hp12 = sid >> 35
    hpx = f"{hp12 >> 24:X}" + "".join(str(((hp12 & ((1 << 24) - 1)) >> (2 * k)) & 3) for k in range(11, -1, -1))
    sizes = http_get(base + "Photometry/EpochPhotometry/_data_file_sizes.txt").decode().splitlines()
    files = [
        base + "Photometry/EpochPhotometry/" + line.split("\t")[0].lstrip("./")
        for line in sizes
        if "region=" in line and hpx.startswith(line.split("/")[2].split("=")[1])
    ]
    con = duckdb.connect(config={"custom_user_agent": "python-requests/2.31.0"})
    con.execute("INSTALL httpfs; LOAD httpfs;")
    flist = "[" + ",".join(f"'{u}'" for u in files) + "]"
    rows = con.execute(f"SELECT * FROM read_parquet({flist}) WHERE source_id = {sid} ORDER BY g_obs_time").fetchall()
    cols = [d[0] for d in con.description]
    (out_dir / "gaia_dr4_epphot.json").write_text(
        json.dumps([dict(zip(cols, r)) for r in rows], default=str, indent=2), encoding="utf-8"
    )
    print(f"Saved gaia_dr4_epphot.json ({len(rows)} transits)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("raw_downloads"))
    parser.add_argument("--skip-gaia", action="store_true")
    parser.add_argument("--cutouts-only", action="store_true", help="Only fetch Euclid/DECam/unWISE cutouts for make_figures.py")
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.cutouts_only:
        fetch_euclid_and_cutouts(args.out_dir)
        return
    fetch_vizier(args.out_dir)
    fetch_irsa(args.out_dir)
    fetch_euclid_and_cutouts(args.out_dir)
    if not args.skip_gaia:
        fetch_gaia_dr4(args.out_dir)


if __name__ == "__main__":
    main()
