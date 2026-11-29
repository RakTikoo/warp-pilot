#!/usr/bin/env python3
"""Gate-60 independent implementation of the P69-1 (S1) route-A subtraction
assembly, written from the registered definitions ONLY:

  - CHECKPOINT69 phase certification rule + section P69-1 (object, site data);
  - phase69/results/p691_run_record.md sections 2, 4, 5, 7 (the S1 scheme,
    the ladder, the arms, the discrete-propagator second path);
  - the inherited P60-1R route-A assembly formulas as restated there
    (bracket1 = T_GF - T_lead; T from the split bilinears; trapezoid
    (xi, kperp) quadrature with weight kp/(2 pi)^2; M1 eps-fit
    R(eps) = rhoT + a eps^2 + b eps^2 log eps; rho = rhoT/KN for the
    const control, rhoT for flat).

NO phase code is imported: no p691_lib, no p661_lib, no p601r modules.
The 2-column least-squares fits are solved here from the Gram system of
the column-scaled design in closed form, and are cross-validated against
per-point SVD lstsq solves at sampled (xi, kperp) points in the gate's
verification scripts (agreement reported there).
float64 everywhere (complex only inside the discrete-propagator path).
"""
import numpy as np

BS = 0.45                      # beta_site (registered site data)
KN = 1.0 - BS ** 2             # 0.7975
CUTS = (2.0, 3.0, 4.5, 6.0)
WP = "/home/hatch/workspace/warp-pilot"


# ---------------------------------------------------------------- grids
def trapw(g):
    """Trapezoid weights of a (possibly non-uniform) 1-D grid."""
    g = np.asarray(g, dtype=np.float64)
    w = np.empty_like(g)
    w[0] = 0.5 * (g[1] - g[0])
    w[1:-1] = 0.5 * (g[2:] - g[:-2])
    w[-1] = 0.5 * (g[-1] - g[-2])
    return w


def full_line(blocks_p, blocks_m, XI):
    """Full-line (signed xi) assembly: negative-xi rows are the -beta
    blocks' rows mirrored (the (xi, beta) -> (-xi, -beta) symmetry)."""
    xi_f = np.concatenate([-XI[:0:-1], XI])
    B = np.concatenate([blocks_m[:0:-1], blocks_p], axis=0)
    return xi_f, B


def load_npz(path):
    d = np.load(path)
    return d["blocks"], d["XI"], d["KP"]


def load_cache(cfg, h):
    return load_npz(f"{WP}/phase69/gf_cache_p601r/gf7_{cfg}_h{h}.npz")


def load_p66(tag):
    return load_npz(f"{WP}/phase69/gf_p66/gf7_{tag}.npz")


def load_p444(tag):
    return load_npz(f"{WP}/phase444/gf_p444/gf7_{tag}.npz")


# ------------------------------------------------------- analytic lead
def lead_samples(beta_s, h, xi_f, kp_arr):
    """Pair samples of the analytic const-beta lead, source column c = 0:
    g_m = exp(lam_- * m h) / (2 S), m = 0..6, with
    lam_- = (xi beta_s - S)/(1 - beta_s^2), S = sqrt(xi^2 + (1-beta_s^2) kp^2).
    (const_blocks' c=0 column: dx = m h >= 0 branch.) S = 0 -> 0
    (the inherited nan_to_num convention; the point carries zero
    quadrature weight since W ~ kp and xi = 0 there)."""
    xi = xi_f[:, None].astype(np.float64)
    kp = kp_arr[None, :].astype(np.float64)
    a = 1.0 - beta_s ** 2
    S = np.sqrt(xi ** 2 + a * kp ** 2)
    lam_m = (xi * beta_s - S) / a
    Dm = np.arange(7) * h
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        g = np.exp(lam_m[..., None] * Dm) / (2.0 * S)[..., None]
    return np.nan_to_num(g, nan=0.0, posinf=0.0, neginf=0.0)


def lead_bilinears_closed(beta_s, xi_f, kp_arr, eps):
    """Closed-form split bilinears of the lead (run-record Amendment 1):
    P = e^{lam_- eps}/(2S), Dxx = -lam_-^2 e^{lam_- eps}/(2S),
    A = 2 lam_- e^{lam_- eps}/(2S). Instrument check only."""
    xi = xi_f[:, None].astype(np.float64)
    kp = kp_arr[None, :].astype(np.float64)
    a = 1.0 - beta_s ** 2
    S = np.sqrt(xi ** 2 + a * kp ** 2)
    lam_m = (xi * beta_s - S) / a
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        e = np.exp(lam_m * eps) / (2.0 * S)
    e = np.nan_to_num(e, nan=0.0, posinf=0.0, neginf=0.0)
    return e, -lam_m ** 2 * e, 2.0 * lam_m * e, S


# ------------------------------------------------------- S1 extraction
def _fit_eval(lam1, lam2, g, Dm, eps):
    """Least-squares fit of g(D) ~ c1 e^{lam1 D} + c2 e^{lam2 D} to the
    samples g (..., 7) at Dm, evaluated at eps: returns
    P = g(eps), Dxx = -g''(eps), A = 2 g'(eps), and the per-point
    relative fit residual. Degenerate pairs (|lam1 - lam2| * 6h < 1e-8)
    use the basis [e^{lam1 D}, D e^{lam1 D}] (registered form)."""
    shp = g.shape[:-1]
    dt = np.complex128 if np.iscomplexobj(g) else np.float64
    lam1b = np.broadcast_to(lam1, shp).astype(dt)
    lam2b = np.broadcast_to(lam2, shp).astype(dt)
    degen = np.abs(lam1b - lam2b) * max(Dm[-1], 1e-30) < 1e-8
    E1 = np.exp(lam1b[..., None] * Dm)
    E2 = np.where(degen[..., None], Dm * E1, np.exp(lam2b[..., None] * Dm))
    s1 = np.max(np.abs(E1), axis=-1, keepdims=True)
    s2 = np.max(np.abs(E2), axis=-1, keepdims=True)
    s1 = np.where(s1 == 0, 1.0, s1)
    s2 = np.where(s2 == 0, 1.0, s2)
    A1 = E1 / s1
    A2 = E2 / s2
    # 2x2 Gram system of the column-scaled design, solved in closed form
    # (vectorised). Cross-validated against per-point SVD lstsq solves in
    # g60_stored.py / g60_rung.py spot checks.
    G11 = np.sum(np.conj(A1) * A1, axis=-1)
    G12 = np.sum(np.conj(A1) * A2, axis=-1)
    G22 = np.sum(np.conj(A2) * A2, axis=-1)
    b1 = np.sum(np.conj(A1) * g, axis=-1)
    b2 = np.sum(np.conj(A2) * g, axis=-1)
    det = G11 * G22 - np.abs(G12) ** 2
    det = np.where(np.abs(det) < 1e-300, 1e-300, det)
    c1 = (G22 * b1 - G12 * b2) / det / s1[..., 0]
    c2 = (G11 * b2 - np.conj(G12) * b1) / det / s2[..., 0]
    fit = c1[..., None] * E1 + c2[..., None] * E2
    scale = np.max(np.abs(g), axis=-1)
    resid = np.max(np.abs(fit - g), axis=-1) / np.where(scale == 0, 1.0, scale)
    e1 = np.exp(lam1b * eps)
    e2 = np.where(degen, eps * e1, np.exp(lam2b * eps))
    d1 = np.where(degen, e1 + eps * lam1b * e1, lam2b * e2)
    d2 = np.where(degen, 2 * lam1b * e1 + eps * lam1b ** 2 * e1, lam2b ** 2 * e2)
    P = c1 * e1 + c2 * e2
    gp = c1 * lam1b * e1 + c2 * d1
    gpp = c1 * lam1b ** 2 * e1 + c2 * d2
    return P, -gpp, 2.0 * gp, resid


def s1_bilinears_from_samples(g, h, beta_s, xi_f, kp_arr, eps, mode="ode"):
    """g: (nxi_f, nkp, 7) pair samples at separations 0..6h."""
    Dm = np.arange(7) * h
    xi = xi_f[:, None].astype(np.float64)
    kp = kp_arr[None, :].astype(np.float64)
    a = 1.0 - beta_s ** 2
    S = np.sqrt(xi ** 2 + a * kp ** 2)
    if mode == "ode":
        lam1 = (xi * beta_s - S) / a
        lam2 = (xi * beta_s + S) / a
        return _fit_eval(lam1, lam2, np.real(g).astype(np.float64), Dm, eps)
    if mode == "disc":
        # characteristic roots of the solver's difference equation
        # (run record section 7): A2 r^2 + A1 r + A0 = 0 with
        A2 = -a / h ** 2 + xi * beta_s / h
        A1 = 2.0 * a / h ** 2 + (xi ** 2 + kp ** 2)
        A0 = -a / h ** 2 - xi * beta_s / h
        sq = np.sqrt((A1 ** 2 - 4 * A2 * A0).astype(np.complex128))
        with np.errstate(divide="ignore", invalid="ignore"):
            r1 = (-A1 + sq) / (2 * A2)
            r2 = (-A1 - sq) / (2 * A2)
        bad = np.abs(A2) < 1e-14
        if np.any(bad):
            r1 = np.where(bad, -A0 / np.where(A1 == 0, 1.0, A1), r1)
            r2 = np.where(bad, 1e6 + 0j, r2)
        lam1 = np.log(r1.astype(np.complex128)) / h
        lam2 = np.log(r2.astype(np.complex128)) / h
        P, Dxx, A, resid = _fit_eval(lam1, lam2, g.astype(np.complex128), Dm, eps)
        return P.real, Dxx.real, A.real, resid
    raise ValueError(mode)


def s1_bilinears(B, h, beta_s, xi_f, kp_arr, eps, mode="ode"):
    """B: full-line blocks (nxi_f, nkp, 7, 7); samples are column c = 0."""
    g = np.stack([B[:, :, m, 0] for m in range(7)], axis=-1)
    return s1_bilinears_from_samples(g, h, beta_s, xi_f, kp_arr, eps, mode=mode)


# ------------------------------------------------------- T assembly
def T_integral(P, Dxx, A, xi_f, kp_arr, cut, beta_s):
    """Route-A T from the split bilinears (P60-1R form):
    Dtt = -xi^2 P; M = -xi A;
    Sig = -Dtt - beta_s M + (1 - beta_s^2) Dxx + kp^2 P;
    T = Dtt + (1 - beta_s^2)/2 * Sig   [since g_tt = -(1 - beta_s^2)];
    integrated with trapezoid weights and the kp/(2 pi)^2 measure,
    masked to |xi| <= cut, kp <= cut."""
    xi = xi_f[:, None].astype(np.float64)
    kp2 = kp_arr[None, :].astype(np.float64) ** 2
    Dtt = -(xi ** 2) * P
    M = -xi * A
    Sig = -Dtt + (-beta_s) * M + (1 - beta_s ** 2) * Dxx + kp2 * P
    T = Dtt - 0.5 * (-(1 - beta_s ** 2)) * Sig
    W = (trapw(xi_f)[:, None] * trapw(kp_arr)[None, :] * kp_arr[None, :]) / (2 * np.pi) ** 2
    mask = (np.abs(xi) <= cut + 1e-9) & (kp_arr[None, :] <= cut + 1e-9)
    return float(np.sum(T * W * mask))


def bracket(blocks_p, blocks_m, XI, KP, h, eps, beta_s, mode="ode"):
    """bracket1 with the S1 extraction on both the numeric GF and the
    analytic lead. Returns ({cut: value}, resid_stats)."""
    xi_f, B = full_line(blocks_p, blocks_m, XI)
    P, Dxx, A, resid = s1_bilinears(B, h, beta_s, xi_f, KP, eps, mode=mode)
    gl = lead_samples(beta_s, h, xi_f, KP)
    Pl, Dxxl, Al, _ = s1_bilinears_from_samples(gl, h, beta_s, xi_f, KP, eps, mode=mode)
    out = {}
    for cut in CUTS:
        out[str(cut)] = (T_integral(P, Dxx, A, xi_f, KP, cut, beta_s)
                         - T_integral(Pl, Dxxl, Al, xi_f, KP, cut, beta_s))
    rs = {"median": float(np.median(resid)), "p99": float(np.percentile(resid, 99)),
          "max": float(np.max(resid))}
    return out, rs


def bracket_substituted(beta_s, XI, KP, h, eps, cut):
    """(D-sub): numeric blocks replaced by analytic blocks at every xi.
    The substituted GF travels the full_line assembly of half-grid
    analytic blocks (+beta and -beta); the lead travels the direct
    full-line lead path -- two code paths, one object."""
    def half_samples(beta):
        # half-grid (XI >= 0) analytic block c=0 column, as a (nxi, nkp, 7, 7)
        # block array whose only consumed column is c = 0
        xi = XI[:, None].astype(np.float64)
        kp = KP[None, :].astype(np.float64)
        a = 1.0 - beta ** 2
        S = np.sqrt(xi ** 2 + a * kp ** 2)
        lam_m = (xi * beta - S) / a
        Dm = np.arange(7) * h
        with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
            g = np.exp(lam_m[..., None] * Dm) / (2.0 * S)[..., None]
        g = np.nan_to_num(g, nan=0.0, posinf=0.0, neginf=0.0)
        B = np.zeros((len(XI), len(KP), 7, 7))
        B[:, :, :, 0] = g
        return B
    Bp = half_samples(beta_s)
    Bm = half_samples(-beta_s)
    xi_f, B = full_line(Bp, Bm, XI)
    P, Dxx, A, _ = s1_bilinears(B, h, beta_s, xi_f, KP, eps, mode="ode")
    gl = lead_samples(beta_s, h, xi_f, KP)
    Pl, Dxxl, Al, _ = s1_bilinears_from_samples(gl, h, beta_s, xi_f, KP, eps, mode="ode")
    return (T_integral(P, Dxx, A, xi_f, KP, cut, beta_s)
            - T_integral(Pl, Dxxl, Al, xi_f, KP, cut, beta_s))


# ------------------------------------------------------- eps fits
def fit_model(eps_arr, vals, model):
    eps_arr = np.asarray(eps_arr, float)
    vals = np.asarray(vals, float)
    e2 = eps_arr ** 2
    le = np.log(eps_arr)
    one = np.ones_like(e2)
    cols = {"M1": [one, e2, e2 * le],
            "M2": [one, e2],
            "M3": [one, e2 * le],
            "M4": [one, e2, e2 * le, eps_arr ** 4],
            "M5": [one, e2, e2 * le, eps_arr ** 4 * le],
            "M6": [one]}[model]
    A = np.column_stack(cols)
    coef, *_ = np.linalg.lstsq(A, vals, rcond=None)
    pred = A @ coef
    return float(coef[0]), float(np.max(np.abs(pred - vals))), [float(c) for c in coef]


def eps_fit_reads(eps_arr, vals_by_cut, kn_div):
    """Same read form as the registered eps_fit_reads: per cut the M1
    full-ladder and finest-four (four smallest eps) fits; at cut 6 the
    M1..M6 variants and the M1-M5 spread."""
    out = {}
    eps_arr = np.asarray(eps_arr, float)
    for cut, vals in vals_by_cut.items():
        vals = np.asarray(vals, float)
        rhoT, resid, coef = fit_model(eps_arr, vals, "M1")
        n4 = min(4, len(vals))
        rhoT4, resid4, _ = fit_model(eps_arr[:n4], vals[:n4], "M1")
        rec = {"bracket_by_eps": [float(v) for v in vals],
               "eps": [float(e) for e in eps_arr],
               "rhoT": rhoT, "coef": coef, "rho": rhoT / kn_div,
               "fit_max_resid": resid,
               "rho_finest4": rhoT4 / kn_div, "fit4_max_resid": resid4}
        if str(cut) == "6.0":
            var = {}
            for m in ("M1", "M2", "M3", "M4", "M5", "M6"):
                r_full, _, _ = fit_model(eps_arr, vals, m)
                r_f4, _, _ = fit_model(eps_arr[:n4], vals[:n4], m)
                var[m] = {"full": r_full / kn_div, "finest4": r_f4 / kn_div}
            m15 = [var[m][k] for m in ("M1", "M2", "M3", "M4", "M5")
                   for k in ("full", "finest4")]
            rec["model_variants"] = var
            rec["model_spread_M1_M5"] = [float(min(m15)), float(max(m15))]
        out[str(cut)] = rec
    return out


EPSREL = [0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0]
EPSREL_SHIFT = [0.75, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]


def eps_ladder_read(blocks_p, blocks_m, XI, KP, h, beta_s, kn_div,
                    mode="ode", epsrel=EPSREL):
    eps_arr = np.array([r * h for r in epsrel])
    vals = {str(c): [] for c in CUTS}
    resid_by_eps = []
    for eps in eps_arr:
        bc, rs = bracket(blocks_p, blocks_m, XI, KP, h, float(eps), beta_s, mode=mode)
        for c in CUTS:
            vals[str(c)].append(bc[str(c)])
        resid_by_eps.append(rs)
    reads = eps_fit_reads(eps_arr, vals, kn_div)
    return {"h": h, "eps_rel": list(epsrel), "reads": reads,
            "fit_resid_by_eps": resid_by_eps}


def rung_pair(getter, h, mode="ode", epsrel=EPSREL):
    """getter(cfg, h) -> (blocks, XI, KP). Const control: constp/constm at
    beta_s = BS, rho = rhoT/KN. Flat: flat/flat at beta_s = 0, rho = rhoT."""
    bp, XI, KP = getter("constp", h)
    bm, _, _ = getter("constm", h)
    const = eps_ladder_read(bp, bm, XI, KP, h, BS, KN, mode, epsrel)
    bf, XIf, KPf = getter("flat", h)
    flat = eps_ladder_read(bf, bf, XIf, KPf, h, 0.0, 1.0, mode, epsrel)
    return {"const": const, "flat": flat}
