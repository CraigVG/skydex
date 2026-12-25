"""Refit the oxygen lines, measure radial contrasts, and draw both figures.
Run with Python 3.10+, NumPy, SciPy, Matplotlib and Pillow. Offline by default.
"""
import argparse
import io
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
C = 299792.458
REST = np.array([5008.240, 4960.295])[:, None]  # vacuum, Angstrom
LABEL = ["WDJ204448.75−025613.67", "V1084 Her"]
APERTURE = {"A": 3, "B": 16}


def table(name):
    return np.genfromtxt(HERE / (name + ".csv"), names=True, delimiter=",",
                         dtype=None, encoding="utf-8").view(np.recarray)


def profile(q, dx):
    v, width = q[:2]
    z = (dx - REST * v / C) / width
    return q[2:4, None] * np.exp(-z*z/2) / (np.sqrt(2*np.pi)*width)


def fit(rows):
    # Same velocity and width, independent areas and straight continua.
    assert np.array_equal(rows.line.reshape(2, -1)[:, 0], [5007, 4959])
    x, y, e = [a.reshape(2, -1) for a in (rows.dx, rows.flux, rows.error)]

    def continuum(q):
        return q[4:6, None] + q[6:8, None] * x

    def residual(q):
        return ((y - continuum(q) - profile(q, x)) / e).ravel()

    opt = least_squares(residual, [-30, .72, .5, .17, 0, 0, 0, 0],
                        bounds=([-160, .38] + [-np.inf]*6, [130, 1.5] + [np.inf]*6))
    assert opt.success and not opt.active_mask.any()
    err = np.sqrt(np.diag(np.linalg.inv(opt.jac.T @ opt.jac)))
    return opt.x, err, x, y - continuum(opt.x), e


def check_velocity(rows, q):
    """Let 4959 shift relative to 5007, keeping only their width in common."""
    x, y, e = [a.reshape(2, -1) for a in (rows.dx, rows.flux, rows.error)]

    def residual(p):
        shift = np.array([0, p[-1]])[:, None] * REST/C
        line = profile(p, x - shift)
        return ((y - line - p[4:6, None] - p[6:8, None]*x)/e).ravel()

    opt = least_squares(residual, np.r_[q, 0.],
                        bounds=([-160, .38] + [-np.inf]*6 + [-100], [130, 1.5] + [np.inf]*6 + [100]))
    assert opt.success and not opt.active_mask.any()
    uncertainty = np.sqrt(np.linalg.inv(opt.jac.T @ opt.jac)[-1, -1])
    print(f"{rows.sample[0]}  free velocity difference 4959 − 5007 "
          f"{opt.x[-1]:+.2f} ± {uncertainty:.2f} km/s")
    return opt.x[-1], uncertainty


def combine(rows):
    """Weight spectra by continuum precision, then account for shared reference noise."""
    _, first, group = np.unique(rows.tile*10 + rows.fibre//500, return_index=True,
                                return_inverse=True)
    w = rows.weight.copy()
    bg = rows.ref_variance[first]
    assert np.allclose(bg[group], rows.ref_variance)
    var = np.bincount(group, w*w*rows.variance) / np.bincount(group, w)**2
    w /= (1 + bg/var)[group]
    w /= w.sum()
    error = np.sqrt(w**2 @ rows.variance + np.bincount(group, w)**2 @ bg)
    return w @ rows.contrast, error


def radial(k, rows):
    r = np.hypot(rows.east, rows.north)
    edges = [0, 1, 2, 3, 4, 6, 9, 12] if k == "A" else [0, 3, 6, 10, 14, 18, 22, 26, 30]
    last = None
    for lo, hi in zip(edges, edges[1:]):
        part = rows[(r >= lo) & (r < hi)]
        value, err = combine(part)
        print(f"{k} {lo:2}–{hi:2}′   n={len(part):4d}    5007 {value:.4f} ± {err:.4f} R")
        if value >= 3*err and (lo == 0 or (last and last[1] == lo)):
            last = lo, hi, value
    lo, hi, value = last
    print(f"{k} rough diameter {lo+hi}′ from the last contiguous ≥3σ ring, {lo}–{hi}′")
    if k == "A":
        assert (lo, hi) == (4, 6)
        control = table("controls")
        print("A  4–6′ controls at least as bright:", sum(control.contrast >= value),
              "of", len(control))
    return lo, hi


def centre(rows):
    """Signed first moment, 1′ smoothing on a 0.2′ grid. Keep shared errors."""
    a = rows[np.hypot(rows.east, rows.north) < 6]
    grid = np.arange(-5.9, 6, .2)
    x, y = np.meshgrid(grid, grid)
    cells = np.column_stack((x.ravel(), y.ravel()))
    cells = cells[np.linalg.norm(cells, axis=1) < 6]
    delta = cells[:, None, :] - np.column_stack((a.east, a.north))
    kernel = np.exp(-.5 * (delta**2).sum(axis=2)) * a.weight
    kernel /= kernel.sum(axis=1, keepdims=True)
    light = kernel @ a.contrast
    c = cells.T @ light / light.sum()
    grad = (cells - c).T @ kernel / light.sum()
    _, ix, group = np.unique(a.tile*10 + a.fibre//500, return_index=True, return_inverse=True)
    shared = np.array([np.bincount(group, row) for row in grad])
    err = np.sqrt(grad**2 @ a.variance + shared**2 @ a.ref_variance[ix])
    print(f"A  east {c[0]:+.2f} ± {err[0]:.2f}′, north {c[1]:+.2f} ± {err[1]:.2f}′")
    return c, err


def epochs(fits):
    speeds = []
    for row in table("epochs"):
        q, e = fits[str(row.tile)][:2]
        obs = (q[0] - row.correction)/(1 + row.correction/C)
        print(f"A  {row.night} barycentric {q[0]:.2f}, telescope {obs:.2f} ± {e[0]:.2f} km/s")
        speeds.append([q[0], obs, e[0]])
    db, dt = np.subtract(speeds[1], speeds[0])[:2]
    error = np.hypot(*np.array(speeds)[:, 2])
    print(f"A  October − June, barycentric {db:+.2f}, telescope {dt:+.2f} ± {error:.2f} km/s")
    return db, dt, error


def nsns(rows, cache):
    """Optional check against public NSNS DR0.2. Never plot or redistribute pixels."""
    import time
    import requests
    from astropy.io import fits
    from astropy.coordinates import SkyCoord
    from astropy.wcs import WCS
    with requests.Session() as session:
        session.trust_env = False
        session.headers["User-Agent"] = "python-requests"
        for star in np.unique(rows.star):
            part = rows[rows.star == star]
            ra, dec = part.ra[0], part.dec[0]
            if cache:
                blob = (cache / f"nsns_{star}_oiii.fits").read_bytes()
            else:
                params = dict(hips="simg.de/P/NSNS/DR0_2/oiii", ra=ra, dec=dec,
                              width=384, height=384, fov=1.2, projection="TAN",
                              coordsys="icrs", format="fits")
                time.sleep(1.2)
                result = session.get("https://alasky.cds.unistra.fr/hips-image-services/hips2fits",
                                     params=params, timeout=45)
                result.raise_for_status()
                blob = result.content
            a, h = fits.getdata(io.BytesIO(blob), header=True)
            x0, y0 = WCS(h).world_to_pixel(SkyCoord(ra, dec, unit="deg"))
            y, x = np.indices(a.shape)
            r = 60 * np.hypot((x-x0)*h["CDELT1"], (y-y0)*h["CDELT2"])
            for row in part:
                for lo, hi, expected in [(row.inner, row.outer, row.median), (22, 30, row.background)]:
                    val = np.nanmedian(a[(r >= lo) & (r < hi)])
                    assert np.isclose(val, expected, atol=2e-5), (star, lo, hi, val, expected)
    print("NSNS annular medians checked against FITS data.")


def photometry(args):
    p = table("photometry")
    if args.check_nsns or args.nsns_cache:
        nsns(p, args.nsns_cache)
    diff = p.median - p.background
    print("NSNS A, 1.5–3′, 4.5–6′ and 6–9′ (R)", diff[p.star == "A"].round(2))
    for lo in (0, 6):
        on = diff[(p.star == "6222") & (p.inner == lo)].item()
        others = diff[(p.star != "6222") & (p.star != "A") & (p.inner == lo)]
        print(f"NSNS HR 6222 from {lo}′, {on:.3f} R, rank {1+sum(others >= on)} "
              f"of {len(others)+1}, maximum of {len(others)} controls {max(others):.3f} R")
    return diff


def plot(k, rows, result, png):
    import matplotlib as mpl
    mpl.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.ticker import MaxNLocator
    from PIL import Image
    ink, teal, slate = "#132d43", "#007967", "#4b6274"
    mpl.rcParams.update({"text.color": ink, "axes.labelcolor": slate, "font.size": 11,
                         "xtick.color": slate, "ytick.color": slate, "axes.edgecolor": "#bccbd2",
                         "axes.spines.top": False, "axes.spines.right": False})
    fig = plt.figure(figsize=(11.8, 6.05), dpi=122, facecolor="white")
    a = k == "A"
    ax = fig.add_axes([.074, .236, .342, .667])
    ax.set_aspect("equal")
    ax.set_facecolor("#f5f8fa")
    ax.spines[["top","right"]].set_visible(True)
    fig.text(.074, .944, k + "   " + LABEL[0 if a else 1], weight="bold", fontsize=15)
    fig.text(.535, .944, f"DESI DR1   /   Spectra within {APERTURE[k]}′", fontsize=15, weight="bold")
    colors = LinearSegmentedColormap.from_list("oxygen", ["#8472a9", "#dae3ea", "#6dc8c0",
                                                        "#149484", "#184c71", "#10233c"])
    if a:
        scale = mpl.colors.Normalize(-.55, 2.2)
        # Downweight noisy sightlines visually without hiding any measurement.
        area = np.clip(7.5/(rows.variance + rows.ref_variance), 11, 92)
        im = ax.scatter(rows.east, rows.north, c=rows.contrast, cmap=colors, norm=scale,
                        s=area, linewidths=.4, edgecolor="#8295a3", clip_on=True)
        ticks = [-.5, 0, .5, 1, 1.5, 2]
        extent, step = 8.5, 4
    else:
        extent, step = 30, 10
        edges = np.arange(-extent, extent+1, 5)
        z = np.full((len(edges)-1, len(edges)-1), np.nan)
        for i, x in enumerate(edges[:-1]):
            for j, y in enumerate(edges[:-1]):
                cell = rows[(rows.east >= x) & (rows.east < x+5) &
                            (rows.north >= y) & (rows.north < y+5)]
                if len(cell) >= 8:
                    z[j, i] = combine(cell)[0]
        im = ax.pcolormesh(edges, edges, z, cmap=colors, vmin=-.1, vmax=.4,
                           linewidth=.35, edgecolors="white")
        ticks = [-.1, 0, .1, .2, .3, .4]
    ax.scatter([0], [0], marker="*", s=177 if a else 245, facecolor="#ffd04b", edgecolor=ink,
               linewidth=1.25, zorder=10)
    pos = np.arange(-2, 3)*step
    ax.set(xticks=pos, yticks=pos, xlim=(extent, -extent), ylim=(-extent, extent),
           xlabel="East offset (arcmin)", ylabel="North offset (arcmin)")
    cb = fig.colorbar(im, cax=fig.add_axes([.074, .094, .342, .021]),
                      ticks=ticks, orientation="horizontal", extend="both")
    cb.ax.tick_params(labelsize=10, length=2)
    cb.outline.set_visible(False)
    fig.text(.245, .018, "5007 contrast (R)   ·   " + ("larger dots are more precise" if a else "5′ fibre bins"),
             ha="center", color=slate, fontsize=11)
    q, err, dx, y, error = result
    for j, bottom in enumerate([.577, .176]):
        z = fig.add_axes([.535, bottom, .43, .314])
        z.axhline(0, color="#c9d5da", lw=1)
        z.axvline(0, color="#99aab5", lw=1, ls=":")
        u = np.linspace(-555, 555, 600)
        z.plot(u, profile(q, REST*u/C)[j], color=teal, lw=2.3)
        z.errorbar(dx[j]*C/REST[j,0], y[j], yerr=error[j], fmt="o", ms=4, lw=1.15,
                   color=ink, ecolor="#648094", capsize=2.3)
        z.text(.025, .92, f"[O III]  { [5007, 4959][j] } Å", weight="bold", fontsize=12,
               transform=z.transAxes, va="top")
        z.yaxis.set_major_locator(MaxNLocator(5))
        z.set(xlim=(-580, 580), xticks=np.arange(-500,501,250), ylabel="R / Å")
        z.margins(y=.18)
        if not j:
            z.tick_params(labelbottom=False)
        else:
            z.set_xlabel("Barycentric velocity (km/s)")
    fig.text(.75, .018, "Dots and bars show data ± 1σ. Green curves show the joint fit.",
             ha="center", fontsize=10, color=slate)
    fig.canvas.draw()
    image = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("RGB")
    if png:
        png.mkdir(parents=True, exist_ok=True)
        image.save(png/(k.lower()+".png"))
    path = HERE.parents[1]/"assets"/HERE.name/(k.lower()+".webp")
    path.parent.mkdir(parents=True, exist_ok=True)
    for quality in (93, 89, 84, 80):
        image.save(path, quality=quality, method=6)
        if path.stat().st_size <= 150000:
            break
    assert path.stat().st_size <= 150000
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-nsns", action="store_true", help="Also fetch public cutouts in memory")
    parser.add_argument("--nsns-cache", type=Path, help="Check local NSNS FITS files instead")
    parser.add_argument("--png-dir", type=Path, help="Optional directory for PNG copies")
    args = parser.parse_args()
    spectra = table("spectra")
    fibres = table("fibres")
    fits = {}
    for name in np.unique(spectra.sample):
        sample = spectra[spectra.sample == name]
        fits[name] = fit(sample)
        q, e = fits[name][:2]
        print(f"{name}  n={sample.n[0]}   v={q[0]:+.1f} ± {e[0]:.1f} km/s   "
              f"5007 {q[2]:.3f} ± {e[2]:.3f} R   4959 {q[3]:.3f} ± {e[3]:.3f} R   "
              f"ratio {q[2]/q[3]:.2f}")
        if name in ("A", "B"):
            check_velocity(sample, q)
    epochs(fits)
    for k in ["A", "B"]:
        rows = fibres[fibres['field'] == k]
        assert (np.hypot(rows.east, rows.north) < APERTURE[k]).sum() == spectra.n[spectra.sample == k][0]
        radial(k, rows)
        if k == "A":
            centre(rows)
        plot(k, rows, fits[k], args.png_dir)
    photometry(args)


if __name__ == "__main__":
    main()
