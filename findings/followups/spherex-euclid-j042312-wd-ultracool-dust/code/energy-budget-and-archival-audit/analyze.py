#!/usr/bin/env python3
"""Independent energy-budget, Gaia DR4 variability, multi-epoch WISE astrometry,
and chance-alignment sensitivity audit of CWISE J042312.71-430948.4
(Gaia DR4 4839381854199347328).

Regenerates derived statistics in results.json offline from the committed
archival summary tables in this folder. Requires Python >= 3.12, NumPy >= 2,
and SciPy.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize, nnls
from scipy.stats import chi2 as chi2_dist

HERE = Path(__file__).resolve().parent

H_P = 6.62607015e-34
C_L = 2.99792458e8
K_B = 1.380649e-23
SIGMA_SB = 5.670374419e-8
L_SUN = 3.828e26
R_SUN = 6.957e8
R_JUP = 7.1492e7
PC_M = 3.08567758e16

EBV_SF11 = 0.0166  # 0.86 * SFD98 E(B-V)=0.0193 (Schlafly & Finkbeiner 2011)


def planck_nu_si(wl_um: np.ndarray | float, temp_k: float) -> np.ndarray | float:
    nu = C_L / (np.asarray(wl_um, dtype=float) * 1e-6)
    x = np.clip((H_P * nu) / (K_B * temp_k), 1e-9, 500.0)
    return (2.0 * H_P * nu**3 / C_L**2) / np.expm1(x)


def component_fluxes_ujy(wl_um: np.ndarray | float, model: dict) -> np.ndarray:
    temps = (model["T_wd_K"], model["T_comp_K"], model["T_dust_K"])
    return np.array([
        c * np.pi * planck_nu_si(wl_um, t) * 1e32
        for c, t in zip(model["omega_coeffs"], temps)
    ])


def fit_3bb(
    wl: np.ndarray,
    flux: np.ndarray,
    err: np.ndarray,
    d_pc: float = 357.1,
    fix_twd: float | None = None,
    fix_td: float | None = None,
) -> dict:
    d_m = d_pc * PC_M

    def loss(params: np.ndarray) -> float:
        twd = fix_twd if fix_twd is not None else float(params[0])
        tco = float(params[1])
        tdu = fix_td if fix_td is not None else float(params[2])
        if not (5500.0 <= twd <= 26000.0 and 1400.0 <= tco <= 3600.0 and 250.0 <= tdu <= 1200.0):
            return 1e12
        A = np.column_stack([
            np.pi * planck_nu_si(wl, twd) * 1e32 / err,
            np.pi * planck_nu_si(wl, tco) * 1e32 / err,
            np.pi * planck_nu_si(wl, tdu) * 1e32 / err,
        ])
        c, _ = nnls(A, flux / err)
        pred = (A @ c) * err
        return float(np.sum(((flux - pred) / err) ** 2))

    res = minimize(loss, [12000.0, 2600.0, 600.0], method="Nelder-Mead", options={"maxiter": 8000, "xatol": 1e-2})
    twd = fix_twd if fix_twd is not None else float(res.x[0])
    tco = float(res.x[1])
    tdu = fix_td if fix_td is not None else float(res.x[2])
    A = np.column_stack([
        np.pi * planck_nu_si(wl, twd) * 1e32 / err,
        np.pi * planck_nu_si(wl, tco) * 1e32 / err,
        np.pi * planck_nu_si(wl, tdu) * 1e32 / err,
    ])
    c, _ = nnls(A, flux / err)
    r_wd_m = d_m * math.sqrt(max(c[0], 0.0))
    r_co_m = d_m * math.sqrt(max(c[1], 0.0))
    r_du_m = d_m * math.sqrt(max(c[2], 0.0))
    l_wd = 4.0 * math.pi * r_wd_m**2 * SIGMA_SB * twd**4 / L_SUN
    l_co = 4.0 * math.pi * r_co_m**2 * SIGMA_SB * tco**4 / L_SUN
    l_du = 4.0 * math.pi * r_du_m**2 * SIGMA_SB * tdu**4 / L_SUN
    l_bin = l_wd + l_co
    r_eq_wd_m = math.sqrt(max(l_wd, 1e-12) * L_SUN / (16.0 * math.pi * SIGMA_SB * tdu**4))
    r_eq_bin_m = math.sqrt(max(l_bin, 1e-12) * L_SUN / (16.0 * math.pi * SIGMA_SB * tdu**4))
    f_w3_wd = float(c[0] * np.pi * planck_nu_si(11.5608, twd) * 1e32)
    f_w3_co = float(c[1] * np.pi * planck_nu_si(11.5608, tco) * 1e32)
    f_w3_du = float(c[2] * np.pi * planck_nu_si(11.5608, tdu) * 1e32)
    tau_wd = (l_du / l_wd) if l_wd > 0 else None
    tau_bin = (l_du / l_bin) if l_bin > 0 else None
    return {
        "chi2": round(float(res.fun), 3),
        "T_wd_K": round(twd, 1),
        "R_wd_Rsun": round(r_wd_m / R_SUN, 5),
        "L_wd_Lsun": l_wd,
        "T_comp_K": round(tco, 1),
        "R_comp_Rjup": round(r_co_m / R_JUP, 3),
        "L_comp_Lsun": l_co,
        "T_dust_K": round(tdu, 1),
        "R_dust_Rjup": round(r_du_m / R_JUP, 2),
        "R_dust_Rsun": round(r_du_m / R_SUN, 3),
        "L_dust_Lsun": l_du,
        "tau_wd": round(tau_wd, 4) if tau_wd is not None else None,
        "tau_bin": round(tau_bin, 4) if tau_bin is not None else None,
        "r_eq_wd_Rsun": round(r_eq_wd_m / R_SUN, 3),
        "r_eq_bin_Rsun": round(r_eq_bin_m / R_SUN, 3),
        "equatorial_half_angle_deg": round(math.degrees(math.asin(min(tau_bin, 1.0))), 2) if tau_bin is not None else None,
        "pred_W3_dust_ujy": round(f_w3_du, 1),
        "pred_W3_total_ujy": round(f_w3_wd + f_w3_co + f_w3_du, 1),
        "omega_coeffs": [float(v) for v in c],
    }


def analyze_sed_and_energy() -> dict:
    rows = list(csv.DictReader((HERE / "multiband_sed_extended.csv").open(encoding="utf-8")))
    spx = list(csv.DictReader((HERE / "spherex_l2_bins.csv").open(encoding="utf-8")))
    fit_rows = [r for r in rows if int(r["use_in_fit"]) == 1]

    wl = np.array([float(r["wl_um"]) for r in fit_rows])
    r_ext = np.array([float(r["R_ext"]) for r in fit_rows])
    flx_obs = np.array([float(r["flux_ujy"]) for r in fit_rows])
    err_obs = np.array([float(r["err_ujy"]) for r in fit_rows])

    ext = 10.0 ** (0.4 * r_ext * EBV_SF11)
    flx = flx_obs * ext
    err = err_obs * ext

    best_11 = fit_3bb(wl, flx, err)

    # Monochromatic component flux partition at key wavelengths (dereddened, uJy)
    partition = {}
    for label, lam in [
        ("GALEX_NUV_0.231um", 0.231),
        ("VHS_J_1.254um", 1.254),
        ("CatWISE_W1_3.353um", 3.3526),
        ("CatWISE_W2_4.603um", 4.6028),
        ("AllWISE_W3_11.561um", 11.5608),
    ]:
        comps = component_fluxes_ujy(lam, best_11)
        partition[label] = {
            "wd_ujy": round(float(comps[0]), 2),
            "comp_ujy": round(float(comps[1]), 2),
            "ir_ujy": round(float(comps[2]), 2),
            "total_ujy": round(float(np.sum(comps)), 2),
        }

    # Include SPHEREx L2 7 bins (18 points total; mixes dereddened broadband with uncorrected SPHEREx)
    wl_spx = np.array([float(r["wl_mid_um"]) for r in spx])
    flx_spx = np.array([float(r["wmean_r83_ujy"]) for r in spx])
    err_spx = np.array([max(float(r["err_r83_ujy"]), 0.05 * abs(float(r["wmean_r83_ujy"]))) for r in spx])
    best_18 = fit_3bb(
        np.concatenate([wl, wl_spx]),
        np.concatenate([flx, flx_spx]),
        np.concatenate([err, err_spx]),
    )
    best_18["dof_nominal"] = 12
    best_18["note"] = "Combines dereddened 11-band broadband fluxes with uncorrected 7-bin SPHEREx L2 fluxes."

    # Monte Carlo flux-resampling uncertainties on best_11 (300 draws; excludes model systematics)
    rng = np.random.default_rng(20261220)
    mc_twd, mc_tdu, mc_tau_wd, mc_tau_bin, mc_rdu = [], [], [], [], []
    for _ in range(300):
        f_draw = np.maximum(rng.normal(flx, err), 0.1)
        r_draw = fit_3bb(wl, f_draw, err)
        if r_draw["tau_wd"] is not None:
            mc_twd.append(r_draw["T_wd_K"])
            mc_tdu.append(r_draw["T_dust_K"])
            mc_tau_wd.append(r_draw["tau_wd"])
            mc_tau_bin.append(r_draw["tau_bin"])
            mc_rdu.append(r_draw["R_dust_Rsun"])

    def pct_summary(arr: list[float]) -> dict:
        a = np.array(arr)
        med = float(np.median(a))
        lo, hi = float(np.percentile(a, 16)), float(np.percentile(a, 84))
        return {
            "median": round(med, 4),
            "p16": round(lo, 4),
            "p84": round(hi, 4),
            "err_minus": round(med - lo, 4),
            "err_plus": round(hi - med, 4),
        }

    # Sensitivity checks: reddening, omitting NUV, doubling distance, adding VHS point-source J
    sensitivity = {}
    for label, ebv, omit_nuv, d_pc in [
        ("ebv_0", 0.0, False, 357.1),
        ("ebv_0p0166_baseline", 0.0166, False, 357.1),
        ("ebv_0p0193_sfd", 0.0193, False, 357.1),
        ("omit_nuv", 0.0166, True, 357.1),
        ("double_distance_714p2pc", 0.0166, False, 714.2),
    ]:
        sl = slice(1 if omit_nuv else 0, None)
        e_fac = 10.0 ** (0.4 * r_ext[sl] * ebv)
        m_s = fit_3bb(wl[sl], flx_obs[sl] * e_fac, err_obs[sl] * e_fac, d_pc=d_pc)
        sensitivity[label] = {
            k: m_s[k] for k in ("chi2", "T_wd_K", "T_dust_K", "R_wd_Rsun", "tau_wd", "tau_bin")
        }

    vhs_row = next(r for r in rows if r["band"] == "VHS_J")
    vhs_ext = 10.0 ** (0.4 * float(vhs_row["R_ext"]) * EBV_SF11)
    m_vhs = fit_3bb(
        np.append(wl, float(vhs_row["wl_um"])),
        np.append(flx, float(vhs_row["flux_ujy"]) * vhs_ext),
        np.append(err, float(vhs_row["err_ujy"]) * vhs_ext),
    )
    sensitivity["with_vhs_jap3_monochromatic"] = {
        **{k: m_vhs[k] for k in ("chi2", "T_wd_K", "T_dust_K", "R_wd_Rsun", "tau_wd", "tau_bin")},
        "note": "Monochromatic 12-point sensitivity test without filter-passband synthetic photometry.",
    }

    # Fraction of the fitted 597.6 K blackbody power emitted beyond 5.1 um
    x_5p1 = H_P * C_L / (5.1e-6 * K_B * best_11["T_dust_K"])
    frac_beyond_5p1 = float(quad(lambda z: z**3 / np.expm1(z), 0.0, x_5p1)[0] * 15.0 / np.pi**4)

    # Grids over fixed T_wd and fixed T_dust
    twd_grid = [fit_3bb(wl, flx, err, fix_twd=float(t)) for t in (7900, 9000, 10000, 11000, 12500, 14000, 16000, 18000, 20000)]
    tdust_grid = [fit_3bb(wl, flx, err, fix_td=float(t)) for t in (450, 500, 550, 600, 650, 700, 800)]

    # Illustrative photosphere-subtracted in-band integral over 3.353-4.720 um
    # (NOT a strict model-independent bound: depends on fitted photospheres, interpolation, and overlapping bands)
    obs_mir_wl = np.array([3.3526, 3.485, 4.120, 4.6028, 4.720])
    obs_mir_flx = np.array([
        float(flx[wl == 3.3526][0]),
        float(flx_spx[4]),
        float(flx_spx[5]),
        float(flx[wl == 4.6028][0]),
        float(flx_spx[6]),
    ])
    stars_mir = np.sum(component_fluxes_ujy(obs_mir_wl, best_11)[:2], axis=0)
    excess_mir = obs_mir_flx - stars_mir
    nus = (C_L / (obs_mir_wl * 1e-6))[::-1]
    flux_excess_band = float(np.trapezoid((excess_mir * 1e-32)[::-1], nus))
    d_m = 357.1 * PC_M
    l_excess_inband = 4.0 * math.pi * d_m**2 * flux_excess_band / L_SUN
    l_bin = best_11["L_wd_Lsun"] + best_11["L_comp_Lsun"]

    # Observed-flux comparison of SPHEREx D2/D3 vs Euclid J/H (note: different filter bandpasses, esp. D3 2.03 vs H 1.772 um)
    euc_j_obs = float(flx_obs[wl == 1.3750][0])
    euc_j_err = float(err_obs[wl == 1.3750][0])
    euc_h_obs = float(flx_obs[wl == 1.7720][0])
    euc_h_err = float(err_obs[wl == 1.7720][0])
    d2_z_obs = (float(flx_spx[1]) - euc_j_obs) / math.hypot(float(spx[1]["err_r83_ujy"]), euc_j_err)
    d3_z_obs = (float(flx_spx[2]) - euc_h_obs) / math.hypot(float(spx[2]["err_r83_ujy"]), euc_h_err)

    return {
        "best_11band": best_11,
        "component_fluxes_ujy": partition,
        "best_18band_with_spherex": best_18,
        "mc_11band_300draws": {
            "T_wd_K": pct_summary(mc_twd),
            "T_dust_K": pct_summary(mc_tdu),
            "tau_wd": pct_summary(mc_tau_wd),
            "tau_bin": pct_summary(mc_tau_bin),
            "R_dust_Rsun": pct_summary(mc_rdu),
        },
        "sensitivity_checks": sensitivity,
        "fraction_598K_power_beyond_5p1um": round(frac_beyond_5p1, 4),
        "twd_sensitivity_grid": [
            {k: r[k] for k in ("T_wd_K", "T_dust_K", "chi2", "R_wd_Rsun", "tau_wd", "tau_bin", "pred_W3_dust_ujy", "pred_W3_total_ujy")}
            for r in twd_grid
        ],
        "tdust_sensitivity_grid": [
            {k: r[k] for k in ("T_dust_K", "T_wd_K", "chi2", "R_dust_Rjup", "R_dust_Rsun", "tau_wd", "tau_bin", "pred_W3_dust_ujy", "pred_W3_total_ujy")}
            for r in tdust_grid
        ],
        "illustrative_inband_excess_3p35_4p72": {
            "L_excess_Lsun": l_excess_inband,
            "frac_of_fitted_L_wd": round(l_excess_inband / best_11["L_wd_Lsun"], 4),
            "frac_of_fitted_L_bin": round(l_excess_inband / l_bin, 4),
            "note": "Illustrative trapezoid integral over 3.353-4.720 um after subtracting both fitted 3-BB photospheres; not a strict model-independent bound.",
        },
        "spherex_vs_euclid_observed_diff": {
            "D2_1p375_vs_Euclid_J_1p375_sigma": round(d2_z_obs, 2),
            "D3_2p030_vs_Euclid_H_1p772_sigma": round(d3_z_obs, 2),
            "D3_minus_Euclid_H_ujy": round(float(flx_spx[2]) - euc_h_obs, 2),
            "note": "Observed (un-dereddened) fluxes compared directly; D3 (1.64-2.42 um) and Euclid H (1.772 um) sample different bandpasses across the H2O band.",
        },
    }


def batch_lombscargle_max(
    t: np.ndarray,
    Y: np.ndarray,
    freqs: np.ndarray,
    chunk: int = 10000,
) -> tuple[np.ndarray, np.ndarray]:
    """Exact classical Lomb-Scargle peak power and frequency across many trials sharing timestamps t.
    Matches scipy.signal.lombscargle(..., precenter=True, normalize=True) to machine precision.
    """
    Yc = Y - np.mean(Y, axis=0, keepdims=True)
    Ynorm = Yc / np.sqrt(np.sum(Yc**2, axis=0, keepdims=True))
    t0 = t - np.mean(t)
    n_trials = Y.shape[1]
    best_p = np.zeros(n_trials, dtype=float)
    best_f = np.zeros(n_trials, dtype=float)
    for i in range(0, len(freqs), chunk):
        f = freqs[i : i + chunk]
        w = 2.0 * np.pi * f[:, None]
        wt = w * t0[None, :]
        s2 = np.sum(np.sin(2.0 * wt), axis=1)
        c2 = np.sum(np.cos(2.0 * wt), axis=1)
        tau = 0.5 * np.arctan2(s2, c2) / w[:, 0]
        arg = wt - (w[:, 0] * tau)[:, None]
        cs = np.cos(arg)
        sn = np.sin(arg)
        cs /= np.sqrt(np.sum(cs**2, axis=1, keepdims=True))
        sn /= np.sqrt(np.sum(sn**2, axis=1, keepdims=True))
        P = (cs @ Ynorm) ** 2 + (sn @ Ynorm) ** 2
        idx = np.argmax(P, axis=0)
        pmax = P[idx, np.arange(n_trials)]
        mask = pmax > best_p
        best_p[mask] = pmax[mask]
        best_f[mask] = f[idx[mask]]
    return best_p, best_f


def analyze_gaia_dr4() -> dict:
    ep = list(csv.DictReader((HERE / "gaia_dr4_epphot.csv").open(encoding="utf-8")))
    ctrls = list(csv.DictReader((HERE / "gaia_dr4_controls.csv").open(encoding="utf-8")))

    n_bp = sum(bool(r["bp_mag"]) for r in ep)
    n_rp = sum(bool(r["rp_mag"]) for r in ep)

    t, m, e = [], [], []
    for r in ep:
        if r["g_obs_time"] and r["g_mag"] and r["g_flux_over_error"] and float(r["g_flux_over_error"]) > 5.0:
            t.append(float(r["g_obs_time"]))
            m.append(float(r["g_mag"]))
            e.append(1.085736 / float(r["g_flux_over_error"]))
    t, m, e = np.array(t), np.array(m), np.array(e)
    w = 1.0 / e**2
    wm = float(np.average(m, weights=w))
    chi2 = float(np.sum(((m - wm) / e) ** 2))
    dof = int(len(m) - 1)
    chi2_red = chi2 / dof
    chi2_p_gaussian = float(chi2_dist.sf(chi2, dof))
    std = float(np.std(m))
    mad_scaled = float(1.4826 * np.median(np.abs(m - np.median(m))))
    span_d = float(np.ptp(t))

    # Linear trend in magnitude
    dt_yr = (t - np.mean(t)) / 365.25
    X = np.column_stack([np.ones_like(dt_yr), dt_yr])
    cov = np.linalg.inv((X * w[:, None]).T @ X)
    beta = cov @ ((X * w[:, None]).T @ m)
    slope = float(beta[1])
    slope_err = float(math.sqrt(cov[1, 1] * max(1.0, chi2_red)))

    # 1) 50,000-point grid (df = 0.000499 d^-1 ~= 0.96 / baseline) — matched to gaia_dr4_controls.csv
    freqs_50k = np.linspace(0.05, 25.0, 50000)
    obs_p50, obs_f50 = batch_lombscargle_max(t, (m - wm)[:, None], freqs_50k)
    obs_max_50k = float(obs_p50[0])
    best_f_50k = float(obs_f50[0])

    rng50 = np.random.default_rng(42)
    Y_null50 = np.column_stack([rng50.permutation(m) - wm for _ in range(500)])
    null_max50, _ = batch_lombscargle_max(t, Y_null50, freqs_50k)
    fap_50k = float(np.mean(null_max50 >= obs_max_50k))
    p99_50k = float(np.percentile(null_max50, 99))

    # Exact blind check on the same 50k grid at 0.06 mag (200 trials, uniform f in 1-24 d^-1)
    rng50_inj = np.random.default_rng(42)
    for _ in range(500):
        rng50_inj.permutation(m)
    for _ in range(4 * 200):
        rng50_inj.uniform(1.0, 24.0)
        rng50_inj.uniform(0.0, 2.0 * np.pi)
        rng50_inj.permutation(m - wm)
    f50_injs = np.empty(200)
    Y50_006 = np.empty((len(t), 200))
    for k in range(200):
        f_inj = float(rng50_inj.uniform(1.0, 24.0))
        ph_inj = float(rng50_inj.uniform(0.0, 2.0 * np.pi))
        f50_injs[k] = f_inj
        Y50_006[:, k] = rng50_inj.permutation(m - wm) + 0.06 * np.sin(2.0 * np.pi * f_inj * t + ph_inj)
    bp50, bf50 = batch_lombscargle_max(t, Y50_006, freqs_50k)
    blind_50k_006_any = float(np.mean(bp50 > p99_50k))
    blind_50k_006_peak = float(np.mean((bp50 > p99_50k) & (np.abs(bf50 - f50_injs) <= 0.005)))

    # 2) Properly oversampled 200,000-point blind search (df = 0.000125 d^-1 ~= 0.24 / baseline, ~4.15x oversampled)
    freqs_200k = np.linspace(0.05, 25.0, 200000)
    obs_p200, obs_f200 = batch_lombscargle_max(t, (m - wm)[:, None], freqs_200k)
    obs_max_200k = float(obs_p200[0])
    best_f_200k = float(obs_f200[0])

    rng200 = np.random.default_rng(20261220)
    Y_null200 = np.column_stack([rng200.permutation(m - wm) for _ in range(1000)])
    null_max200, _ = batch_lombscargle_max(t, Y_null200, freqs_200k)
    fap_200k = float(np.mean(null_max200 >= obs_max_200k))
    p99_200k = float(np.percentile(null_max200, 99))

    # Blind sinusoid recovery (log-uniform period 1-24 h, 400 trials/amp) through the exact same 200k blind search
    blind_sinusoid = {}
    n_inj = 400
    for amp in (0.04, 0.05, 0.06, 0.07, 0.08, 0.10):
        f_injs = np.exp(rng200.uniform(math.log(1.0), math.log(24.0), n_inj))
        phs = rng200.uniform(0.0, 2.0 * np.pi, n_inj)
        Y_inj = np.column_stack([
            rng200.permutation(m - wm) + amp * np.sin(2.0 * np.pi * f_injs[k] * t + phs[k])
            for k in range(n_inj)
        ])
        bp, bf = batch_lombscargle_max(t, Y_inj, freqs_200k)
        ok_any = bp > p99_200k
        ok_peak = ok_any & (np.abs(bf - f_injs) <= 0.005)
        per_h = 24.0 / f_injs
        blind_sinusoid[f"{amp:.2f}"] = {
            "any_peak_gt_p99": round(float(np.mean(ok_any)), 4),
            "any_peak_count": int(np.sum(ok_any)),
            "correct_peak_gt_p99": round(float(np.mean(ok_peak)), 4),
            "correct_peak_count": int(np.sum(ok_peak)),
            "n_trials": n_inj,
            "by_period_h_correct_peak": {
                "1_to_4h": round(float(np.mean(ok_peak[(per_h >= 1.0) & (per_h < 4.0)])), 3),
                "4_to_12h": round(float(np.mean(ok_peak[(per_h >= 4.0) & (per_h < 12.0)])), 3),
                "12_to_24h": round(float(np.mean(ok_peak[(per_h >= 12.0) & (per_h <= 24.0)])), 3),
            },
        }

    # Non-sinusoidal narrow boxcar eclipse test (10% duty cycle) through the exact same 200k blind LS search
    blind_boxcar_10pct = {}
    for depth in (0.15, 0.25, 0.40):
        f_injs = np.exp(rng200.uniform(math.log(1.0), math.log(24.0), n_inj))
        phs = rng200.uniform(0.0, 1.0, n_inj)
        Y_inj = np.column_stack([
            rng200.permutation(m - wm) + depth * (((f_injs[k] * t + phs[k]) % 1.0) < 0.10)
            for k in range(n_inj)
        ])
        bp, bf = batch_lombscargle_max(t, Y_inj, freqs_200k)
        ok_any = bp > p99_200k
        ok_peak = ok_any & (np.abs(bf - f_injs) <= 0.005)
        blind_boxcar_10pct[f"{depth:.2f}"] = {
            "any_peak_gt_p99": round(float(np.mean(ok_any)), 4),
            "any_peak_count": int(np.sum(ok_any)),
            "correct_peak_gt_p99": round(float(np.mean(ok_peak)), 4),
            "correct_peak_count": int(np.sum(ok_peak)),
            "n_trials": n_inj,
        }

    # Sensitivity check: shuffle centered standardized residuals and restore transit-specific errors
    resid = m - wm
    z_std = resid / e
    z_std = z_std - np.mean(z_std)
    restored_rms = float(math.sqrt(np.mean(e**2)) * np.std(z_std))
    rng_std = np.random.default_rng(20261220)
    Y_null_std = np.column_stack([z_std[rng_std.permutation(len(t))] * e for _ in range(1000)])
    null_max_std, _ = batch_lombscargle_max(t, Y_null_std, freqs_200k)
    fap_200k_std = float(np.mean(null_max_std >= obs_max_200k))
    p99_200k_std = float(np.percentile(null_max_std, 99))

    std_sinusoid_sens = {}
    for amp in (0.04, 0.05, 0.06):
        f_injs = np.exp(rng_std.uniform(math.log(1.0), math.log(24.0), n_inj))
        phs = rng_std.uniform(0.0, 2.0 * np.pi, n_inj)
        bg_std = np.column_stack([z_std[rng_std.permutation(len(t))] * e for _ in range(n_inj)])
        if amp == 0.04:
            continue
        sig = np.column_stack([amp * np.sin(2.0 * np.pi * f_injs[k] * t + phs[k]) for k in range(n_inj)])
        bp_s, bf_s = batch_lombscargle_max(t, bg_std + sig, freqs_200k)
        ok_any_s = bp_s > p99_200k_std
        ok_peak_s = ok_any_s & (np.abs(bf_s - f_injs) <= 0.005)
        bp_m, bf_m = batch_lombscargle_max(t, bg_std * (std / restored_rms) + sig, freqs_200k)
        ok_any_m = bp_m > p99_200k_std
        ok_peak_m = ok_any_m & (np.abs(bf_m - f_injs) <= 0.005)
        std_sinusoid_sens[f"{amp:.2f}"] = {
            "restored_errors_any_peak_count": int(np.sum(ok_any_s)),
            "restored_errors_correct_peak_count": int(np.sum(ok_peak_s)),
            "restored_errors_correct_peak_gt_p99": round(float(np.mean(ok_peak_s)), 4),
            "rms_matched_any_peak_count": int(np.sum(ok_any_m)),
            "rms_matched_correct_peak_count": int(np.sum(ok_peak_m)),
            "rms_matched_correct_peak_gt_p99": round(float(np.mean(ok_peak_m)), 4),
            "n_trials": n_inj,
        }

    # Benchmark vs 60 field comparisons AND vs the 47 NON_VARIABLE subset
    tgt_proxy = math.sqrt(625.0) / 281.8336 * 1.085736
    nonvar_ctrls = [c for c in ctrls if c["var_flag"] == "NON_VARIABLE"]
    flag_counts = {}
    for c in ctrls:
        flag_counts[c["var_flag"]] = flag_counts.get(c["var_flag"], 0) + 1

    def benchmark_subset(sub: list[dict]) -> dict:
        out = {}
        for key, tval in [
            ("std", std),
            ("mad", mad_scaled),
            ("chi2_red", chi2_red),
            ("max_ls", obs_max_50k),
            ("g_rms_proxy", tgt_proxy),
        ]:
            vals = np.array([float(c[key]) for c in sub])
            out[key] = {
                "target": round(tval, 4),
                "median": round(float(np.median(vals)), 4),
                "p25": round(float(np.percentile(vals, 25)), 4),
                "p75": round(float(np.percentile(vals, 75)), 4),
                "p90": round(float(np.percentile(vals, 90)), 4),
                "target_percentile": round(100.0 * float(np.mean(vals <= tval)), 1),
            }
        return out

    return {
        "n_g_transits": int(len(m)),
        "n_bp_magnitudes": int(n_bp),
        "n_rp_magnitudes": int(n_rp),
        "baseline_yr": round(span_d / 365.25, 2),
        "g_median": round(float(np.median(m)), 4),
        "g_weighted_mean": round(wm, 4),
        "g_std": round(std, 4),
        "g_mad_scaled_1p4826": round(mad_scaled, 4),
        "g_med_err": round(float(np.median(e)), 4),
        "chi2_const_mag": round(chi2, 2),
        "dof": dof,
        "chi2_red_const_mag": round(chi2_red, 3),
        "chi2_const_mag_gaussian_p": round(chi2_p_gaussian, 6),
        "slope_mmag_yr": round(slope * 1000.0, 2),
        "slope_err_mmag_yr": round(slope_err * 1000.0, 2),
        "periodogram_50k_matched_to_controls": {
            "n_freqs": 50000,
            "df_cd": round(float(freqs_50k[1] - freqs_50k[0]), 6),
            "inv_baseline_cd": round(1.0 / span_d, 6),
            "max_ls_power": round(obs_max_50k, 4),
            "best_freq_cd": round(best_f_50k, 4),
            "permutation_fap_500": round(fap_50k, 3),
            "ls_99pct_threshold": round(p99_50k, 4),
            "blind_0p06mag_any_peak_200tr": round(blind_50k_006_any, 3),
            "blind_0p06mag_correct_peak_200tr": round(blind_50k_006_peak, 3),
        },
        "periodogram_200k_oversampled_blind": {
            "n_freqs": 200000,
            "df_cd": round(float(freqs_200k[1] - freqs_200k[0]), 6),
            "oversampling_factor": round((1.0 / span_d) / float(freqs_200k[1] - freqs_200k[0]), 2),
            "max_ls_power": round(obs_max_200k, 4),
            "best_freq_cd": round(best_f_200k, 4),
            "permutation_fap_1000": round(fap_200k, 3),
            "ls_99pct_threshold": round(p99_200k, 4),
            "blind_sinusoid_recovery_1_24h_400tr": blind_sinusoid,
            "blind_boxcar_eclipse_10pct_duty_400tr_any_and_correct_peak": blind_boxcar_10pct,
            "standardized_residual_sensitivity_restored_errors": {
                "err_range_mag": [round(float(np.min(e)), 4), round(float(np.max(e)), 4)],
                "raw_residual_std_mag": round(std, 4),
                "restored_expected_rms_mag": round(restored_rms, 4),
                "permutation_fap_1000": round(fap_200k_std, 3),
                "ls_99pct_threshold": round(p99_200k_std, 6),
                "blind_sinusoid_recovery_1_24h_400tr": std_sinusoid_sens,
                "note": "Sensitivity check shuffling centered standardized residuals and restoring transit-specific errors; second control rescales noise RMS back to raw std.",
            },
            "note": "Mean recovery completeness across injected waveforms is not a formal confidence exclusion for this individual system. Shuffling magnitude residuals preserves the 73 Gaia times but loses transit-specific errors and correlations.",
        },
        "field_comparison_sample": {
            "n_total": len(ctrls),
            "n_transits_range": [int(min(float(c["n"]) for c in ctrls)), int(max(float(c["n"]) for c in ctrls))],
            "var_flag_counts": flag_counts,
            "all_60_comparisons": benchmark_subset(ctrls),
            "non_variable_47_subset": benchmark_subset(nonvar_ctrls),
        },
    }


def analyze_neowise_and_astrometry() -> dict:
    astro = json.loads((HERE / "astrometry_and_neighbors.json").read_text(encoding="utf-8"))
    g4 = astro["gaia_dr4"]
    ra0, dec0, ep0 = g4["ra_deg"], g4["dec_deg"], g4["epoch_yr"]
    pmra0, pmdec0 = g4["pmra_masyr"], g4["pmdec_masyr"]
    cosd = math.cos(math.radians(dec0))

    # Field-calibrated WISE & VHS offsets relative to Gaia DR4 trajectory
    cal = astro["wise_field_calibrations_15arcmin"]
    epoch_checks = {}
    for name, d in astro["wise_catalog_epochs"].items():
        ep = d["epoch_yr"]
        dra_obs = (d["ra_deg"] - ra0) * cosd * 3.6e6
        ddec_obs = (d["dec_deg"] - dec0) * 3.6e6
        dra_pred = pmra0 * (ep - ep0)
        ddec_pred = pmdec0 * (ep - ep0)
        dra_raw_res = dra_obs - dra_pred
        ddec_raw_res = ddec_obs - ddec_pred
        n_cal = cal.get(name, {}).get("n_cal", 0)
        zp_ra = cal.get(name, {}).get("med_dra_mas") or 0.0
        zp_dec = cal.get(name, {}).get("med_ddec_mas") or 0.0
        dra_cal = dra_raw_res - zp_ra
        ddec_cal = ddec_raw_res - zp_dec
        entry = {
            "epoch_yr": ep,
            "n_cal": n_cal,
            "raw_resid_vs_gaia_mas": [round(dra_raw_res, 1), round(ddec_raw_res, 1)],
            "raw_sep_mas": round(math.hypot(dra_raw_res, ddec_raw_res), 1),
            "field_zp_mas": [zp_ra, zp_dec] if n_cal > 0 else None,
            "cal_resid_vs_gaia_mas": [round(dra_cal, 1), round(ddec_cal, 1)] if n_cal > 0 else None,
            "cal_sep_mas": round(math.hypot(dra_cal, ddec_cal), 1) if n_cal > 0 else None,
        }
        if name == "AllWISE":
            pa = math.radians(d["eePA_deg"])
            u_maj = dra_cal * math.sin(pa) + ddec_cal * math.cos(pa)
            u_min = dra_cal * math.cos(pa) - ddec_cal * math.sin(pa)
            mahal = math.hypot(u_maj / d["eeMaj_mas"], u_min / d["eeMin_mas"])
            entry["mahalanobis_sigma"] = round(mahal, 2)
        if name == "unWISE_0665":
            dw_n = d["w2_minus_w1_dN_mas"] - cal["unWISE_0665"]["w2_minus_w1_dN_med_mas"]
            dw_e = -(d["w2_minus_w1_dW_mas"] - cal["unWISE_0665"]["w2_minus_w1_dW_med_mas"])
            entry["w2_cal_resid_vs_gaia_mas"] = [round(dra_cal + dw_e, 1), round(ddec_cal + dw_n, 1)]
            entry["w2_cal_sep_mas"] = round(math.hypot(dra_cal + dw_e, ddec_cal + dw_n), 1)
            entry["w2_minus_w1_cal_sep_mas"] = round(math.hypot(dw_e, dw_n), 1)
            entry["w2_single_coord_err_mas"] = d["e_x2_mas"]
        epoch_checks[name] = entry

    # Euclid epoch & neighbor separations from both Gaia 2017.5 and Euclid 2025.112
    euc_fit = astro["euclid_2d_gaussian_vs_gaia2017_5"]
    euc_mer = astro["euclid_mer_catalog"]
    ep_euc = euc_fit["epoch_yr"]
    gaia_pred_euc = [round(pmra0 * (ep_euc - ep0), 1), round(pmdec0 * (ep_euc - ep0), 1)]
    neighbors_summary = []
    for nb in astro["euclid_red_neighbors"]:
        sep_gaia = math.hypot((nb["ra_deg"] - ra0) * cosd, nb["dec_deg"] - dec0) * 3600.0
        sep_euc = math.hypot((nb["ra_deg"] - euc_mer["ra_deg"]) * cosd, nb["dec_deg"] - euc_mer["dec_deg"]) * 3600.0
        neighbors_summary.append({
            "object_id": nb["object_id"],
            "sep_from_gaia2017_5_as": round(sep_gaia, 2),
            "sep_from_euclid2025_112_as": round(sep_euc, 2),
            "h_ujy": nb["h_ujy"],
            "spurious_flag": nb["spurious_flag"],
        })

    # NEOWISE-R 121-exposure light curve and 10-yr PM fit
    neo = list(csv.DictReader((HERE / "neowise_r_clean.csv").open(encoding="utf-8")))
    yrs = np.array([2000.0 + (float(r["mjd"]) - 51544.5) / 365.25 for r in neo])
    dra = np.array([(float(r["ra"]) - ra0) * cosd * 3.6e6 for r in neo])
    ddec = np.array([(float(r["dec"]) - dec0) * 3.6e6 for r in neo])
    sra = np.array([float(r["sigra"]) * 1000.0 for r in neo])
    sdec = np.array([float(r["sigdec"]) * 1000.0 for r in neo])
    w1 = np.array([float(r["w1mpro"]) if r["w1mpro"] else np.nan for r in neo])
    e1 = np.array([float(r["w1sigmpro"]) if r["w1sigmpro"] else np.nan for r in neo])
    w2 = np.array([float(r["w2mpro"]) if r["w2mpro"] else np.nan for r in neo])
    e2 = np.array([float(r["w2sigmpro"]) if r["w2sigmpro"] else np.nan for r in neo])

    order = np.argsort(yrs)
    visits = []
    cur = [int(order[0])]
    for idx in order[1:]:
        if (yrs[idx] - yrs[cur[-1]]) * 365.25 > 30.0:
            visits.append(cur)
            cur = [int(idx)]
        else:
            cur.append(int(idx))
    visits.append(cur)

    v_w2, v_e2, v_yr = [], [], []
    for v in visits:
        vi = np.array(v)
        m2 = np.isfinite(w2[vi]) & np.isfinite(e2[vi]) & (e2[vi] > 0)
        if np.any(m2):
            ww = 1.0 / e2[vi][m2] ** 2
            v_w2.append(float(np.average(w2[vi][m2], weights=ww)))
            v_e2.append(float(1.0 / math.sqrt(np.sum(ww))))
            v_yr.append(float(np.mean(yrs[vi])))
    v_w2, v_e2, v_yr = np.array(v_w2), np.array(v_e2), np.array(v_yr)
    w2_wm = float(np.average(v_w2, weights=1.0 / v_e2**2))
    chi2_w2 = float(np.sum(((v_w2 - w2_wm) / v_e2) ** 2))

    mg = np.isfinite(e2) & (e2 > 0)
    dt = yrs[mg] - 2017.5
    pm_fit = {}
    for axis, y, sig, gpm in [("RA", dra[mg], sra[mg], pmra0), ("Dec", ddec[mg], sdec[mg], pmdec0)]:
        X = np.column_stack([np.ones_like(dt), dt])
        ww = 1.0 / sig**2
        cov = np.linalg.inv((X * ww[:, None]).T @ X)
        beta = cov @ ((X * ww[:, None]).T @ y)
        chi2_r = float(np.sum(((y - X @ beta) / sig) ** 2) / (len(y) - 2))
        err_emp = np.sqrt(np.diag(cov) * max(1.0, chi2_r))
        pm_fit[axis] = {
            "offset_2017_5_mas": round(float(beta[0]), 1),
            "offset_err_mas": round(float(err_emp[0]), 1),
            "pm_masyr": round(float(beta[1]), 1),
            "pm_err_masyr": round(float(err_emp[1]), 1),
            "chi2_red": round(chi2_r, 2),
            "sigma_vs_gaia": round(float((beta[1] - gpm) / err_emp[1]), 2),
            "sigma_vs_zero": round(float(beta[1] / err_emp[1]), 2),
        }

    return {
        "euclid_epoch": {
            "reference_observation_utc": euc_fit["reference_observation_utc"],
            "epoch_yr": ep_euc,
            "baseline_yr_from_gaia2017_5": round(ep_euc - ep0, 3),
            "baseline_yr_from_vhs_j": round(ep_euc - astro["vhs_dr5"]["j_epoch_yr"], 3),
            "gaia_linear_displacement_mas": gaia_pred_euc,
            "mer_offset_vs_gaia2017_5_mas": euc_mer["offset_vs_gaia2017_5_mas"],
            "euclid_h_minus_vis_mas": [
                round(euc_fit["nir_h"]["dra_mas"] - euc_fit["vis"]["dra_mas"], 1),
                round(euc_fit["nir_h"]["ddec_mas"] - euc_fit["vis"]["ddec_mas"], 1),
                round(math.hypot(
                    euc_fit["nir_h"]["dra_mas"] - euc_fit["vis"]["dra_mas"],
                    euc_fit["nir_h"]["ddec_mas"] - euc_fit["vis"]["ddec_mas"],
                ), 1),
            ],
        },
        "euclid_neighbors_separations": neighbors_summary,
        "epoch_checks": epoch_checks,
        "neowise_r": {
            "n_clean_frames": len(neo),
            "n_w1_with_err": int(np.sum(np.isfinite(e1))),
            "n_w2_with_err": int(np.sum(np.isfinite(e2))),
            "n_visits": len(visits),
            "span_yr": [round(float(yrs.min()), 2), round(float(yrs.max()), 2)],
            "single_exp_w2_det_mean": round(float(np.nanmean(w2[mg])), 3),
            "detection_conditioned_offset_vs_catwise_mag": round(15.465 - float(np.nanmean(w2[mg])), 3),
            "visit_w2_wmean": round(w2_wm, 3),
            "visit_w2_chi2": round(chi2_w2, 2),
            "visit_w2_dof": int(len(v_w2) - 1),
            "pm_fit_w2_det": pm_fit,
        },
    }


def analyze_chance_alignment() -> dict:
    ch = json.loads((HERE / "chance_alignment_counts.json").read_text(encoding="utf-8"))
    n_tr = ch["n_trials_euclid_clean_wds"]
    c1 = ch["irsa_catwise2020_ab00_counts"]["r1p0deg_w2le15p55"]
    c05 = ch["irsa_catwise2020_ab00_counts"]["r0p5deg_w2le16p50"]
    r90 = ch["assef2018_r90_1deg"]

    area_1 = math.pi * (c1["radius_deg"] ** 2)
    area_05 = math.pi * (c05["radius_deg"] ** 2)

    scenarios = {
        "parent_cuts_static_1deg": (c1["static_col_ge_1p30"], c1["static_col_ge_1p30"] / area_1),
        "parent_cuts_pm_1deg": (c1["pm_col_ge_1p30"], c1["pm_col_ge_1p30"] / area_1),
        "Assef18_R90_1deg_empirical": (r90["count"], r90["count"] / area_1),
        "Assef18_R90_SigPix_catalog": (None, r90["catalog_sigpix_deg2"]),
        "broad_red_W2le16p5_col0p80_static_0p5deg": (c05["static_col_ge_0p80"], c05["static_col_ge_0p80"] / area_05),
        "broad_red_W2le16p5_col0p80_pm_0p5deg": (c05["pm_col_ge_0p80"], c05["pm_col_ge_0p80"] / area_05),
        "wide_color_W2le16p5_col0p25_static_0p5deg": (c05["static_col_ge_0p25"], c05["static_col_ge_0p25"] / area_05),
        "wide_color_W2le16p5_col0p25_pm_0p5deg": (c05["pm_col_ge_0p25"], c05["pm_col_ge_0p25"] / area_05),
    }
    table = {}
    for label, (cnt, rho) in scenarios.items():
        row = {"count": cnt, "rho_deg2": round(rho, 2)}
        for r_as in (0.251, 0.353, 0.403, 1.0, 2.5):
            lam = n_tr * rho * math.pi * (r_as / 3600.0) ** 2
            p_glob = -math.expm1(-lam)
            row[f'r={r_as}"'] = {"expected": round(lam, 3), "p_global": round(p_glob, 5)}
        table[label] = row

    return {
        "n_trials": n_tr,
        "poisson_sensitivity_scenarios": table,
        "note": "Uniform-density Poisson positional-overlap sensitivity scenarios (1 - exp(-N rho pi r^2)); excludes brightness/color/morphology selection and does not identify the emitter.",
    }


def main() -> None:
    results = {
        "sed_and_energy_budget": analyze_sed_and_energy(),
        "gaia_dr4_variability": analyze_gaia_dr4(),
        "astrometry_and_neowise": analyze_neowise_and_astrometry(),
        "chance_alignment_audit": analyze_chance_alignment(),
    }
    out_path = HERE / "results.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    se = results["sed_and_energy_budget"]
    b11 = se["best_11band"]
    mc = se["mc_11band_300draws"]
    g = results["gaia_dr4_variability"]
    an = results["astrometry_and_neowise"]
    ca = results["chance_alignment_audit"]

    print("=== Independent Audit Summary: CWISE J042312.71-430948.4 ===")
    print(f"1. SED & Energy Budget (11 dereddened bands, chi2={b11['chi2']}):")
    print(f"   Best fit: T_WD = {b11['T_wd_K']} K, T_comp = {b11['T_comp_K']} K, T_dust = {b11['T_dust_K']} K")
    print(f"   Best-fit isotropic luminosity ratios: L_IR/L_WD = {100*b11['tau_wd']:.2f}%, L_IR/L_bin = {100*b11['tau_bin']:.2f}% (opaque eq. half-angle ~{b11['equatorial_half_angle_deg']} deg)")
    print(f"   MC flux-resampling medians (300 draws): T_WD = {mc['T_wd_K']['median']:.0f} (+{mc['T_wd_K']['err_plus']:.0f}/-{mc['T_wd_K']['err_minus']:.0f}) K, "
          f"L_IR/L_WD = {100*mc['tau_wd']['median']:.1f} (+{100*mc['tau_wd']['err_plus']:.1f}/-{100*mc['tau_wd']['err_minus']:.1f})%, "
          f"L_IR/L_bin = {100*mc['tau_bin']['median']:.1f} (+{100*mc['tau_bin']['err_plus']:.1f}/-{100*mc['tau_bin']['err_minus']:.1f})%")
    print(f"   Power beyond 5.1 um: {100*se['fraction_598K_power_beyond_5p1um']:.1f}%; illustrative photosphere-subtracted 3.35-4.72 um excess: {100*se['illustrative_inband_excess_3p35_4p72']['frac_of_fitted_L_wd']:.2f}% of L_WD")
    print(f"   Predicted W3 (11.56 um): dust={b11['pred_W3_dust_ujy']} uJy, total={b11['pred_W3_total_ujy']} uJy (AllWISE 95% UL ~279 uJy)")
    print(f"   SPHEREx vs Euclid (observed fluxes): D2 vs J = {se['spherex_vs_euclid_observed_diff']['D2_1p375_vs_Euclid_J_1p375_sigma']}sig, D3 vs H = {se['spherex_vs_euclid_observed_diff']['D3_2p030_vs_Euclid_H_1p772_sigma']}sig")

    p50 = g["periodogram_50k_matched_to_controls"]
    p200 = g["periodogram_200k_oversampled_blind"]
    fc60 = g["field_comparison_sample"]["all_60_comparisons"]
    fc47 = g["field_comparison_sample"]["non_variable_47_subset"]
    print(f"\n2. Gaia DR4 Epoch Photometry ({g['n_g_transits']} G, {g['n_bp_magnitudes']} BP, {g['n_rp_magnitudes']} RP; {g['baseline_yr']} yr):")
    print(f"   std = {g['g_std']} mag (40th/51st pct of 60 all / 47 NON_VARIABLE), 1.4826*MAD = {g['g_mad_scaled_1p4826']} mag")
    print(f"   const-mag chi2/dof = {g['chi2_const_mag']}/{g['dof']} ({g['chi2_red_const_mag']}, Gaussian p={g['chi2_const_mag_gaussian_p']:.5f}; 62nd/79th pct of 60/47)")
    print(f"   50k-grid LS max = {p50['max_ls_power']} (FAP={p50['permutation_fap_500']}; 65th/77th pct of 60/47; blind 0.06 mag recovery = {100*p50['blind_0p06mag_correct_peak_200tr']:.1f}%)")
    print(f"   200k-grid (4x oversampled) LS max = {p200['max_ls_power']} (FAP={p200['permutation_fap_1000']}, p99={p200['ls_99pct_threshold']})")
    s200 = p200["blind_sinusoid_recovery_1_24h_400tr"]
    ss = p200["standardized_residual_sensitivity_restored_errors"]
    sss = ss["blind_sinusoid_recovery_1_24h_400tr"]
    bx = p200["blind_boxcar_eclipse_10pct_duty_400tr_any_and_correct_peak"]
    print(f"   200k blind sinusoid recovery (raw residual shuffle, correct peak): "
          f"0.04={s200['0.04']['correct_peak_count']}/400 ({100*s200['0.04']['correct_peak_gt_p99']:.2f}%), "
          f"0.05={s200['0.05']['correct_peak_count']}/400 ({100*s200['0.05']['correct_peak_gt_p99']:.1f}%), "
          f"0.06={s200['0.06']['correct_peak_count']}/400 ({100*s200['0.06']['correct_peak_gt_p99']:.2f}%), "
          f"0.07={s200['0.07']['correct_peak_count']}/400 ({100*s200['0.07']['correct_peak_gt_p99']:.1f}%), "
          f"0.08={s200['0.08']['correct_peak_count']}/400, 0.10={s200['0.10']['correct_peak_count']}/400")
    print(f"   200k sensitivity (standardized shuffle, transit errors restored; FAP={ss['permutation_fap_1000']}, p99={ss['ls_99pct_threshold']}): "
          f"0.05={sss['0.05']['restored_errors_correct_peak_count']}/400 ({100*sss['0.05']['restored_errors_correct_peak_gt_p99']:.1f}%), "
          f"0.06={sss['0.06']['restored_errors_correct_peak_count']}/400 ({100*sss['0.06']['restored_errors_correct_peak_gt_p99']:.2f}%); "
          f"RMS-matched: 0.05={sss['0.05']['rms_matched_correct_peak_count']}/400, 0.06={sss['0.06']['rms_matched_correct_peak_count']}/400")
    print(f"   200k blind boxcar eclipse (10% duty, raw shuffle): "
          f"any peak > p99 = {bx['0.15']['any_peak_count']}/400 (0.15), {bx['0.25']['any_peak_count']}/400 (0.25), {bx['0.40']['any_peak_count']}/400 (0.40); "
          f"correct peak = {bx['0.15']['correct_peak_count']}/400, {bx['0.25']['correct_peak_count']}/400, {bx['0.40']['correct_peak_count']}/400")

    ee = an["euclid_epoch"]
    print(f"\n3. Euclid ({ee['reference_observation_utc']}, {ee['baseline_yr_from_gaia2017_5']} yr from Gaia; {ee['baseline_yr_from_vhs_j']} yr from VHS J) & WISE:")
    print(f"   Gaia linear displacement = {ee['gaia_linear_displacement_mas']} mas; MER offset = {ee['mer_offset_vs_gaia2017_5_mas']} mas; H-VIS = {ee['euclid_h_minus_vis_mas']} mas")
    nw = an["neowise_r"]
    print(f"   NEOWISE-R ({nw['n_clean_frames']} rows, {nw['n_w2_with_err']} W2 errs, {nw['n_visits']} visits): visit chi2={nw['visit_w2_chi2']}/{nw['visit_w2_dof']}, det-cond offset={nw['detection_conditioned_offset_vs_catwise_mag']:+.3f} mag")

    print(f"\n4. Chance-Alignment Sensitivity Scenarios (N={ca['n_trials']} Euclid WDs):")
    for k, v in ca["poisson_sensitivity_scenarios"].items():
        print(f"   {k:44s} (rho={v['rho_deg2']:6.1f}/deg2): p(0.251\")={100*v['r=0.251\"']['p_global']:5.2f}%, p(0.353\")={100*v['r=0.353\"']['p_global']:5.2f}%")


if __name__ == "__main__":
    main()
