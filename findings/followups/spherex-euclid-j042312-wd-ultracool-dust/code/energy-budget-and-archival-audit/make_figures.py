#!/usr/bin/env python3
"""Generate publication figures for the independent follow-up on
CWISE J042312.71-430948.4 (Gaia DR4 4839381854199347328).

Usage:
  # Rebuild the 4-panel diagnostic figure offline from committed CSV/JSON tables:
  python3 make_figures.py

  # Also rebuild the 4-panel real-data cutout from downloaded FITS files:
  # (fetch them first via: python3 fetch_archive_data.py --cutouts-only --out-dir ./fits)
  python3 make_figures.py --fits-dir ./fits
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ASSET_DIR = HERE.parent.parent / "assets" / HERE.name

H_P = 6.62607015e-34
C_L = 2.99792458e8
K_B = 1.380649e-23
EBV_SF11 = 0.0166


def planck_nu_si(wl_um: np.ndarray, temp_k: float) -> np.ndarray:
    nu = C_L / (wl_um * 1e-6)
    x = np.clip((H_P * nu) / (K_B * temp_k), 1e-9, 500.0)
    return (2.0 * H_P * nu**3 / C_L**2) / np.expm1(x)


def save_webp(fig: plt.Figure, out_path: Path, dpi: int = 165, max_bytes: int = 148000) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    for q in (88, 82, 76, 70, 62, 54):
        out_buf = io.BytesIO()
        im.save(out_buf, format="WEBP", quality=q, method=6)
        data = out_buf.getvalue()
        if len(data) <= max_bytes:
            out_path.write_bytes(data)
            print(f"Saved {out_path.name}: {im.size[0]}x{im.size[1]} px, q={q}, {len(data)/1024:.1f} KB")
            return
    im2 = im.resize((int(im.width * 0.85), int(im.height * 0.85)), Image.Resampling.LANCZOS)
    im2.save(out_path, format="WEBP", quality=75, method=6)
    print(f"Saved {out_path.name} (resized): {im2.size[0]}x{im2.size[1]} px, {out_path.stat().st_size/1024:.1f} KB")


def make_diagnostic_figure() -> None:
    res = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    sed_rows = list(csv.DictReader((HERE / "multiband_sed_extended.csv").open(encoding="utf-8")))
    spx_rows = list(csv.DictReader((HERE / "spherex_l2_bins.csv").open(encoding="utf-8")))
    ep_rows = list(csv.DictReader((HERE / "gaia_dr4_epphot.csv").open(encoding="utf-8")))
    ctrl_rows = list(csv.DictReader((HERE / "gaia_dr4_controls.csv").open(encoding="utf-8")))

    plt.rcParams.update({
        "font.size": 9.0,
        "axes.titlesize": 9.8,
        "axes.titleweight": "bold",
        "axes.labelsize": 9.0,
        "xtick.labelsize": 8.2,
        "ytick.labelsize": 8.2,
        "legend.fontsize": 7.4,
        "axes.linewidth": 0.9,
    })

    fig, axes = plt.subplots(2, 2, figsize=(11.4, 8.0), dpi=160)
    fig.subplots_adjust(wspace=0.40, hspace=0.35)

    # ---------------- Panel A: Extended De-reddened SED ----------------
    ax = axes[0, 0]
    se = res["sed_and_energy_budget"]
    b11 = se["best_11band"]
    wl_grid = np.geomspace(0.16, 14.0, 400)
    c0, c1, c2 = b11["omega_coeffs"]
    f_wd = c0 * np.pi * planck_nu_si(wl_grid, b11["T_wd_K"]) * 1e32
    f_co = c1 * np.pi * planck_nu_si(wl_grid, b11["T_comp_K"]) * 1e32
    f_du = c2 * np.pi * planck_nu_si(wl_grid, b11["T_dust_K"]) * 1e32

    ax.plot(wl_grid, f_wd + f_co + f_du, color="#111827", lw=1.6,
            label=f"3-BB fit (T_WD={b11['T_wd_K']/1e3:.1f}kK, T_IR={b11['T_dust_K']:.0f}K)", zorder=3)
    ax.plot(wl_grid, f_wd + f_co, color="#6b7280", lw=1.2, ls="--", label="WD + 2,705 K comp. only", zorder=2)

    def dered(r: dict) -> tuple[float, float]:
        fac = 10.0 ** (0.4 * float(r["R_ext"]) * EBV_SF11)
        return float(r["flux_ujy"]) * fac, float(r["err_ujy"]) * fac

    groups = [
        ("GALEX NUV (cand.)", lambda r: r["band"] == "GALEX_NUV", "#7c3aed", "D", 5.5),
        ("DES griz", lambda r: r["band"].startswith("DES_"), "#0f766e", "o", 4.5),
        ("Euclid VIS/Y/J/H", lambda r: r["band"].startswith("Euclid_"), "#2563eb", "s", 4.5),
        ("VHS DR5 J (Jap3)", lambda r: r["band"] == "VHS_J", "#059669", "^", 5.8),
        ("CatWISE W1/W2", lambda r: r["band"].startswith("CatWISE_"), "#d97706", "o", 5.5),
    ]
    for lbl, pred, col, mk, ms in groups:
        sub = [r for r in sed_rows if pred(r) and int(r["is_ul"]) == 0]
        xs = [float(r["wl_um"]) for r in sub]
        ys = [dered(r)[0] for r in sub]
        es = [dered(r)[1] for r in sub]
        ax.errorbar(xs, ys, yerr=es, fmt=mk, color=col, ms=ms, lw=1.1, capsize=2.2, label=lbl, zorder=5)

    sx = [float(r["wl_mid_um"]) for r in spx_rows]
    sy = [float(r["wmean_r83_ujy"]) for r in spx_rows]
    se_y = [float(r["err_r83_ujy"]) for r in spx_rows]
    ax.errorbar(sx, sy, yerr=se_y, fmt="o", mfc="none", color="#dc2626", ms=5.0, lw=1.0, capsize=2.0,
                label='SPHEREx L2 (r=8.3")', zorder=4)

    for r in sed_rows:
        if int(r["is_ul"]) == 1:
            x = float(r["wl_um"])
            y = dered(r)[0]
            ax.annotate("", xy=(x, y * 0.58), xytext=(x, y),
                        arrowprops=dict(arrowstyle="-|>", color="#374151", lw=1.1))
            ax.plot(x, y, marker="_", color="#374151", ms=8, mew=1.4)
    ax.text(11.56, 335, "AllWISE W3\n95% UL", fontsize=6.8, ha="center", va="bottom", color="#374151")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.16, 17.5)
    ax.set_ylim(2.0, 1300)
    ax.set_xlabel("Wavelength (µm)")
    ax.set_ylabel("Flux density Fν (µJy)")
    ax.set_title("A. Extended SED: GALEX + VHS + Euclid + WISE + SPHEREx")
    ax.grid(True, which="major", alpha=0.25, lw=0.6)
    ax.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.93, fontsize=6.2, handlelength=1.1, columnspacing=0.45)
    ax.text(0.03, 0.04, "Broadbands dereddened,\nSPHEREx observed", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=6.4, color="#374151",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.90, ec="#d1d5db"))

    # ---------------- Panel B: Fractional IR Luminosity Scan ----------------
    ax = axes[0, 1]
    grid = se["twd_sensitivity_grid"]
    tws = np.array([g["T_wd_K"] / 1000.0 for g in grid])
    tau_wd = np.array([g["tau_wd"] * 100.0 for g in grid])
    tau_bin = np.array([g["tau_bin"] * 100.0 for g in grid])

    ax.axhline(5.82, color="#0284c7", lw=1.1, ls=":", label="WD J0846+5703 (5.8%, GF21)")
    ax.axhline(3.0, color="#15803d", lw=1.1, ls="--", label="GD 56 (~3%, Rocchetto+15)")

    ax.plot(tws, tau_wd, "o-", color="#b91c1c", lw=1.8, ms=4.8, label="Refitted 3-BB: L_IR / L_WD (%)")
    ax.plot(tws, tau_bin, "s--", color="#ea580c", lw=1.4, ms=4.2, label="Refitted 3-BB: L_IR / L_binary (%)")

    mc = se["mc_11band_300draws"]
    ax.errorbar([b11["T_wd_K"] / 1000.0], [b11["tau_wd"] * 100.0],
                xerr=[[mc["T_wd_K"]["err_minus"] / 1e3], [mc["T_wd_K"]["err_plus"] / 1e3]],
                yerr=[[mc["tau_wd"]["err_minus"] * 100], [mc["tau_wd"]["err_plus"] * 100]],
                fmt="*", color="#111827", ms=9, capsize=2.5, zorder=6)
    ax.annotate("Best 11-band fit\n27.0% WD · 23.7% bin", xy=(13.45, 27.0), xytext=(8.0, 13.5),
                fontsize=7.5, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", alpha=0.90, ec="#d1d5db"),
                arrowprops=dict(arrowstyle="->", color="#111827", lw=1.0))

    ax.set_xlim(7.4, 20.5)
    ax.set_ylim(0, 62)
    ax.set_xlabel("Assumed White-Dwarf Effective Temperature T_WD (kK)")
    ax.set_ylabel("Isotropic Luminosity Ratio L_IR / L_host (%)")
    ax.set_title("B. Fitted Fractional IR Luminosity vs Assumed T_WD")
    ax.grid(True, alpha=0.25, lw=0.6)
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.1)

    # ---------------- Panel C: Gaia DR4 73-transit G LC + 60 Comparisons ----------------
    ax = axes[1, 0]
    g = res["gaia_dr4_variability"]
    t_yr, mag, merr = [], [], []
    for r in ep_rows:
        if r["g_obs_time"] and r["g_mag"] and r["g_flux_over_error"] and float(r["g_flux_over_error"]) > 5.0:
            t_yr.append(2010.0 + float(r["g_obs_time"]) / 365.25)
            mag.append(float(r["g_mag"]))
            merr.append(1.085736 / float(r["g_flux_over_error"]))
    t_yr, mag, merr = np.array(t_yr), np.array(mag), np.array(merr)

    p200 = g["periodogram_200k_oversampled_blind"]
    ax.errorbar(t_yr, mag, yerr=merr, fmt="o", color="#2563eb", ms=3.5, lw=0.8, alpha=0.85, capsize=1.5,
                label=f"Gaia DR4 G ({len(mag)} transits)")
    ax.axhline(g["g_weighted_mean"], color="#111827", lw=1.1, ls="-",
               label=f"Mean G = {g['g_weighted_mean']:.3f} (σ = {g['g_std']:.3f}, FAP = {p200['permutation_fap_1000']:.3f})")
    ax.invert_yaxis()
    ax.set_xlim(2014.4, 2020.2)
    ax.set_ylim(20.58, 19.98)
    ax.set_xlabel("Epoch (year)")
    ax.set_ylabel("Gaia DR4 G Magnitude")
    ax.set_title("C. Gaia DR4 G Light Curve vs 60 Field Comparisons")
    ax.grid(True, alpha=0.25, lw=0.6)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.0)

    def ordinal(n: int) -> str:
        if 11 <= (n % 100) <= 13:
            return f"{n}th"
        return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th') }"

    ins = ax.inset_axes([0.54, 0.69, 0.43, 0.28])
    ins.set_facecolor("white")
    ins.patch.set_alpha(0.95)
    c_all = np.array([float(c["std"]) for c in ctrl_rows])
    c_nv = np.array([float(c["std"]) for c in ctrl_rows if c["var_flag"] == "NON_VARIABLE"])
    bins = np.linspace(0.025, 0.14, 15)
    n_over = int(np.sum(c_all > 0.14))
    counts_all, _, patches_all = ins.hist(np.clip(c_all, 0, 0.14), bins=bins, color="#cbd5e1", edgecolor="white", alpha=0.9, label="All 60")
    ins.hist(np.clip(c_nv, 0, 0.14), bins=bins, color="#64748b", edgecolor="white", alpha=0.85, label="47 NON_VAR")
    patches_all[-1].set_hatch("///")
    patches_all[-1].set_edgecolor("#64748b")
    patches_all[-1].set_linewidth(0.6)
    last_center = 0.5 * (bins[-2] + bins[-1])
    ins.text(last_center, counts_all[-1] + 0.6, f"{n_over} >0.14", ha="center", va="bottom", fontsize=5.5, color="#475569")
    ins.axvline(g["g_std"], color="#dc2626", lw=1.8)
    pct60 = g["field_comparison_sample"]["all_60_comparisons"]["std"]["target_percentile"]
    pct47 = g["field_comparison_sample"]["non_variable_47_subset"]["std"]["target_percentile"]
    ins.text(0.96, 0.92, f"Target: {ordinal(round(pct60))} pct (all 60)\n{ordinal(round(pct47))} pct (47 NON_VAR)",
             transform=ins.transAxes, ha="right", va="top", fontsize=6.1, color="#991b1b", fontweight="bold")
    ins.set_xlabel("std(G) mag (last bin: >0.14)", fontsize=6.1, labelpad=1, bbox=dict(boxstyle="square,pad=0.1", fc="white", ec="none", alpha=0.9))
    ins.set_xlim(0.022, 0.147)
    ins.set_xticks([0.04, 0.08, last_center])
    ins.set_xticklabels(["0.04", "0.08", ">0.14"])
    ins.set_yticks([])
    ins.tick_params(labelsize=5.9)

    # ---------------- Panel D: Chance-Alignment Sensitivity Scenarios ----------------
    ax = axes[1, 1]
    ca = res["chance_alignment_audit"]["poisson_sensitivity_scenarios"]
    labels = [
        "Parent bright-red\n(static, W2≤15.55, ≥1.3)",
        "Assef+18 R90\n(1° empirical)",
        "Assef+18 R90\n(catalog SigPix)",
        "Broad red (static)\n(W2≤16.5, ≥0.80)",
        "Wide color (static)\n(W2≤16.5, ≥0.25)",
    ]
    keys = [
        "parent_cuts_static_1deg",
        "Assef18_R90_1deg_empirical",
        "Assef18_R90_SigPix_catalog",
        "broad_red_W2le16p5_col0p80_static_0p5deg",
        "wide_color_W2le16p5_col0p25_static_0p5deg",
    ]
    p_1d = [ca[k]['r=0.251"']["p_global"] * 100.0 for k in keys]
    p_2d = [ca[k]['r=0.353"']["p_global"] * 100.0 for k in keys]
    y_pos = np.arange(len(labels))
    h = 0.36
    ax.barh(y_pos - h / 2, p_1d, height=h, color="#3b82f6", label='r = 0.251" (2σ_1D)')
    ax.barh(y_pos + h / 2, p_2d, height=h, color="#f59e0b", label='r = 0.353" (2×quad)')
    for i, (v1, v2) in enumerate(zip(p_1d, p_2d)):
        ax.text(v1 * 1.15, i - h / 2, f"{v1:.2f}%" if v1 < 1 else f"{v1:.1f}%", va="center", fontsize=7.2, color="#1d4ed8")
        ax.text(v2 * 1.15, i + h / 2, f"{v2:.2f}%" if v2 < 1 else f"{v2:.1f}%", va="center", fontsize=7.2, color="#b45309")

    ax.axvline(1.0, color="#dc2626", lw=1.0, ls="--", label="1% reference")
    ax.set_xscale("log")
    ax.set_xlim(0.15, 230)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=7.4)
    ax.invert_yaxis()
    ax.set_xlabel("Poisson Positional-Overlap Probability p_global (%, N = 13,369)")
    ax.set_title("D. Chance-Alignment Sensitivity Scenarios")
    ax.grid(True, axis="x", alpha=0.25, lw=0.6)
    ax.legend(loc="upper right", frameon=True, framealpha=0.93, fontsize=7.1)

    fig.suptitle("Archival Audit of CWISE J042312.71-430948.4 (Gaia DR4 4839381854199347328)", fontsize=11.3, fontweight="bold", y=0.98)
    save_webp(fig, ASSET_DIR / "figure.webp", dpi=165)


def make_cutout_mosaic(fits_dir: Path) -> None:
    from astropy.io import fits
    from astropy.wcs import WCS

    astro = json.loads((HERE / "astrometry_and_neighbors.json").read_text(encoding="utf-8"))
    # Center on the Euclid DR1 MER 2025-02-10 target position
    ra_c = astro["euclid_mer_catalog"]["ra_deg"]
    dec_c = astro["euclid_mer_catalog"]["dec_deg"]
    cosd = math.cos(math.radians(dec_c))

    fov_as = 22.0
    half_as = fov_as / 2.0

    fig, axes = plt.subplots(2, 2, figsize=(7.6, 7.6), dpi=150)
    fig.subplots_adjust(wspace=0.06, hspace=0.14)

    panels = [
        (axes[0, 0], "euclid_vis.fits", 'Euclid DR1 VIS (0.1"/px, 2025-02-10)', None, "gray_r"),
        (axes[0, 1], "euclid_nir-h.fits", 'Euclid DR1 NIR-H (0.1"/px, 2025-02-10)', None, "magma"),
        (axes[1, 0], "ls_dr10_griz.fits", 'DECam LS-DR10 r-band (0.26"/px)', 1, "gray_r"),
        (axes[1, 1], "unwise_neo7.fits", 'unWISE W2 4.6 µm (2.75"/px)', 1, "inferno"),
    ]

    neighbors = [
        ('G1 (2.54")', 65.80240224, -43.16294025, "#38bdf8"),
        ('G2 (7.63")', 65.80460957, -43.16526097, "#fbbf24"),
        ('G3 (8.83")', 65.80155198, -43.16128734, "#fbbf24"),
    ]

    for ax, fname, title, band_idx, cmap in panels:
        hdu = fits.open(fits_dir / fname)[0]
        data = hdu.data if band_idx is None else hdu.data[band_idx]
        w = WCS(hdu.header, naxis=2)
        px0, py0 = w.wcs_world2pix(ra_c, dec_c, 0)
        ra_dx, dec_dx = w.wcs_pix2world(float(px0) + 1.0, float(py0), 0)
        ra_dy, dec_dy = w.wcs_pix2world(float(px0), float(py0) + 1.0, 0)
        sx = math.hypot((float(ra_dx) - ra_c) * cosd, float(dec_dx) - dec_c) * 3600.0
        sy = math.hypot((float(ra_dy) - ra_c) * cosd, float(dec_dy) - dec_c) * 3600.0
        flip_x = (float(ra_dx) - ra_c) > 0
        flip_y = (float(dec_dy) - dec_c) < 0
        img = np.asarray(data, dtype=float)
        ny, nx = img.shape
        if flip_x:
            img = img[:, ::-1]
            px0 = (nx - 1) - float(px0)
        if flip_y:
            img = img[::-1, :]
            py0 = (ny - 1) - float(py0)
        ext = [float(px0) * sx, -(nx - 1 - float(px0)) * sx, -float(py0) * sy, (ny - 1 - float(py0)) * sy]

        bg = np.median(img)
        mad = max(1.4826 * np.median(np.abs(img - bg)), 1e-6)
        vmax = np.percentile(img, 99.6) if "unwise" in fname else bg + 35.0 * mad
        if "euclid_vis" in fname:
            vmax = bg + 60.0 * mad
        elif "euclid_nir-h" in fname:
            vmax = bg + 55.0 * mad
        norm_img = np.arcsinh(np.clip((img - bg) / (3.0 * mad), -2.0, 200.0))
        vmin_s = np.arcsinh(-1.0)
        vmax_s = np.arcsinh((vmax - bg) / (3.0 * mad))

        ax.imshow(norm_img, origin="lower", extent=ext, cmap=cmap, vmin=vmin_s, vmax=vmax_s, interpolation="nearest")
        ax.set_xlim(half_as, -half_as)
        ax.set_ylim(-half_as, half_as)

        c_col = "#22c55e" if cmap in ("magma", "inferno") else "#dc2626"
        gap, arm = 0.7, 1.8
        ax.plot([gap, arm], [0, 0], color=c_col, lw=1.1)
        ax.plot([-gap, -arm], [0, 0], color=c_col, lw=1.1)
        ax.plot([0, 0], [gap, arm], color=c_col, lw=1.1)
        ax.plot([0, 0], [-gap, -arm], color=c_col, lw=1.1)

        sph_circ = mpatches.Circle((0, 0), 8.3, fill=False,
                                   edgecolor="#ffffff" if cmap in ("magma", "inferno") else "#2563eb",
                                   ls="--", lw=1.0, alpha=0.85)
        ax.add_patch(sph_circ)

        for nlbl, nra, ndec, ncol in neighbors:
            e_as = (nra - ra_c) * cosd * 3600.0
            n_as = (ndec - dec_c) * 3600.0
            ec = ncol if cmap in ("magma", "inferno") else "#d97706"
            ax.add_patch(mpatches.Circle((e_as, n_as), 0.9, fill=False, edgecolor=ec, lw=1.0))
            if "nir-h" in fname:
                ax.text(e_as - 1.1, n_as + 1.0, nlbl, color="white", fontsize=7.0, fontweight="bold",
                        bbox=dict(boxstyle="round,pad=0.15", fc="black", alpha=0.55, ec="none"))

        ax.plot([half_as - 1.5, half_as - 6.5], [-half_as + 1.5, -half_as + 1.5],
                color="white" if cmap in ("magma", "inferno") else "black", lw=2.0)
        ax.text(half_as - 4.0, -half_as + 2.2, '5"', color="white" if cmap in ("magma", "inferno") else "black",
                fontsize=8.0, fontweight="bold", ha="center")

        if "euclid_vis" in fname:
            ox, oy = -half_as + 2.0, half_as - 4.2
            ax.annotate("", xy=(ox, oy + 2.8), xytext=(ox, oy),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(ox, oy + 3.0, "N", color="black", fontsize=8.0, fontweight="bold", ha="center", va="bottom")
            ax.annotate("", xy=(ox + 2.8, oy), xytext=(ox, oy),
                        arrowprops=dict(arrowstyle="->", color="black", lw=1.2))
            ax.text(ox + 3.1, oy, "E", color="black", fontsize=8.0, fontweight="bold", ha="right", va="center")
            ax.text(half_as - 1.0, half_as - 1.3, 'r=8.3" SPHEREx', color="#1d4ed8", fontsize=7.2,
                    ha="left", va="top", bbox=dict(boxstyle="round,pad=0.15", fc="white", alpha=0.85, ec="none"))

        if "unwise" in fname:
            aw_e = (65.8030726 - ra_c) * cosd * 3600.0
            aw_n = (-43.1634950 - dec_c) * 3600.0
            ax.plot(aw_e, aw_n, "+", color="#38bdf8", ms=7, mew=1.3, label="AllWISE")
            ax.text(half_as - 1.0, half_as - 1.5, "G2/G3 bright in H;\nno unWISE W2 entry", color="white",
                    fontsize=6.9, ha="left", va="top", bbox=dict(boxstyle="round,pad=0.18", fc="black", alpha=0.6, ec="none"))

        ax.set_title(title, fontsize=9.0, pad=4)
        ax.set_xticks([])
        ax.set_yticks([])

    fig.suptitle('CWISE J042312.71-430948.4: 22" × 22" Field (Euclid 2025-02-10 center; N up, E left)',
                 fontsize=10.2, fontweight="bold", y=0.97)
    save_webp(fig, ASSET_DIR / "cutout.webp", dpi=150)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fits-dir", type=Path, default=None, help="Directory with Euclid/DECam/unWISE FITS cutouts")
    args = parser.parse_args()
    make_diagnostic_figure()
    if args.fits_dir is not None:
        make_cutout_mosaic(args.fits_dir)


if __name__ == "__main__":
    main()
