#!/usr/bin/env python3
"""Gate-60: independent re-derivation of the STORED P69-1 record
(phase69/results/p691_results.json) on the gate's own machinery
(g60_lib.py -- no phase code). Every deciding read recomputed and
diffed against the stored JSON. Writes gate60/results/g60_stored.json."""
import json, sys, time
import numpy as np
sys.path.insert(0, "/home/hatch/workspace/warp-pilot/gate60/work")
import g60_lib as G

WP = "/home/hatch/workspace/warp-pilot"
S = json.load(open(f"{WP}/phase69/results/p691_results.json"))
OUT = {"scope": "stored P69-1 record re-derived on gate machinery",
       "diffs": {}, "reads": {}}
t00 = time.time()


def rel(a, b):
    return abs(a - b) / max(abs(b), 1e-300)


worst = {"rel": 0.0, "where": None}
worst_sig = {"rel": 0.0, "where": None}   # restricted to |stored| >= 1e-6
worst_abs = {"abs": 0.0, "where": None}
ncomp = [0]


def cmp(name, mine, stored):
    r = rel(mine, stored)
    ncomp[0] += 1
    if r > worst["rel"]:
        worst["rel"], worst["where"] = r, name
    if abs(stored) >= 1e-6 and r > worst_sig["rel"]:
        worst_sig["rel"], worst_sig["where"] = r, name
    if abs(mine - stored) > worst_abs["abs"]:
        worst_abs["abs"], worst_abs["where"] = abs(mine - stored), name
    OUT["diffs"][name] = {"mine": float(mine), "stored": float(stored), "rel_diff": float(r)}


def cmp_reads(prefix, my_reads, st_reads):
    for cut in ("2.0", "3.0", "4.5", "6.0"):
        mr, sr = my_reads[cut], st_reads[cut]
        cmp(f"{prefix}/{cut}/rho", mr["rho"], sr["rho"])
        cmp(f"{prefix}/{cut}/rho_finest4", mr["rho_finest4"], sr["rho_finest4"])
        for i, (a, b) in enumerate(zip(mr["bracket_by_eps"], sr["bracket_by_eps"])):
            cmp(f"{prefix}/{cut}/bracket_eps[{i}]", a, b)
        if cut == "6.0":
            for k in ("model_spread_M1_M5",):
                for j in (0, 1):
                    cmp(f"{prefix}/{cut}/{k}[{j}]", mr[k][j], sr[k][j])
            for m in ("M1", "M2", "M3", "M4", "M5", "M6"):
                for kk in ("full", "finest4"):
                    cmp(f"{prefix}/{cut}/var_{m}_{kk}",
                        mr["model_variants"][m][kk], sr["model_variants"][m][kk])


def cache_getter(cfg, h):
    return G.load_cache(cfg, h)


def tag_getter(suffix):
    def g(cfg, h):
        return G.load_p66(f"{cfg}_{suffix}_h{h}")
    return g


RUNGS = [("E_h0.125", cache_getter, 0.125),
         ("E_h0.0625", cache_getter, 0.0625),
         ("H_h0.25", cache_getter, 0.25),
         ("H_h0.03125", tag_getter("H1"), 0.03125),
         ("H_h0.015625_stretch", tag_getter("H2"), 0.015625),
         ("Q1_h0.125", tag_getter("Q1"), 0.125),
         ("Q2_h0.125", tag_getter("Q2"), 0.125),
         ("Q2_h0.0625", tag_getter("Q2"), 0.0625),
         ("C69_h0.03125_Q2", tag_getter("Q2"), 0.03125)]

my_ladder = {}
for name, getter, h in RUNGS:
    t0 = time.time()
    rp = G.rung_pair(getter, h)
    my_ladder[name] = rp
    for ctrl in ("const", "flat"):
        cmp_reads(f"ladder/{name}/{ctrl}", rp[ctrl]["reads"], S["ladder"][name][ctrl]["reads"])
    print(f"ladder {name} done {time.time()-t0:.1f}s worst_rel={worst['rel']:.3e}", flush=True)

# second path (disc) at the deciding settings
for name, getter, h in (("E_h0.125", cache_getter, 0.125),
                        ("H_h0.03125", tag_getter("H1"), 0.03125),
                        ("C69_h0.03125_Q2", tag_getter("Q2"), 0.03125)):
    t0 = time.time()
    rp = G.rung_pair(getter, h, mode="disc")
    for ctrl in ("const", "flat"):
        cmp(f"second_path/{name}/{ctrl}/rho",
            rp[ctrl]["reads"]["6.0"]["rho"],
            S["second_path_disc"][name][ctrl]["reads"]["6.0"]["rho"])
        cmp(f"second_path/{name}/{ctrl}/rho_finest4",
            rp[ctrl]["reads"]["6.0"]["rho_finest4"],
            S["second_path_disc"][name][ctrl]["reads"]["6.0"]["rho_finest4"])
    print(f"disc {name} done {time.time()-t0:.1f}s", flush=True)

# eps-shift perturbations
for name, getter, h in (("C69_eps_shift", tag_getter("Q2"), 0.03125),
                        ("H_h0.03125_eps_shift", tag_getter("H1"), 0.03125)):
    rp = G.rung_pair(getter, h, epsrel=G.EPSREL_SHIFT)
    for ctrl in ("const", "flat"):
        cmp(f"pert/{name}/{ctrl}/rho",
            rp[ctrl]["reads"]["6.0"]["rho"], S["perturbations"][name][ctrl]["reads"]["6.0"]["rho"])
    print(f"pert {name} done", flush=True)

# fixed-eps = 0.125 diagnostic across Axis H
for name, getter, h in (("h0.25", cache_getter, 0.25), ("h0.125", cache_getter, 0.125),
                        ("h0.0625", cache_getter, 0.0625), ("h0.03125", tag_getter("H1"), 0.03125),
                        ("h0.015625", tag_getter("H2"), 0.015625)):
    for nm, cfgp, cfgm, bs in (("const", "constp", "constm", G.BS), ("flat", "flat", "flat", 0.0)):
        bp, XI, KP = getter(cfgp, h)
        bm, _, _ = getter(cfgm, h)
        bc, _ = G.bracket(bp, bm, XI, KP, h, 0.125, bs)
        for cut in ("2.0", "3.0", "4.5", "6.0"):
            cmp(f"fixeps/{name}/{nm}/{cut}", bc[cut],
                S["fixed_eps_0.125_diagnostic"][name][nm][cut])
    print(f"fixeps {name} done", flush=True)

# (D-sub) full substitution
dsub = {}
for name, beta_s, kn in (("flat", 0.0, 1.0), ("const", G.BS, G.KN)):
    bp, XI, KP = G.load_cache("constp" if name == "const" else "flat", 0.125)
    eps_arr = np.array([r * 0.125 for r in G.EPSREL])
    vals = {str(c): [] for c in G.CUTS}
    for eps in eps_arr:
        for c in G.CUTS:
            vals[str(c)].append(G.bracket_substituted(beta_s, XI, KP, 0.125, float(eps), c))
    reads = G.eps_fit_reads(eps_arr, vals, kn)
    mx = float(np.max(np.abs(vals["6.0"])))
    dsub[name] = {"max_abs_bracket_cut6": mx, "rho_cut6": reads["6.0"]["rho"]}
    cmp(f"dsub/{name}/max_abs_bracket_cut6", mx, S["D_sub"][name]["max_abs_bracket_cut6"])
    cmp(f"dsub/{name}/rho", reads["6.0"]["rho"], S["D_sub"][name]["reads"]["6.0"]["rho"])
    print(f"dsub {name}: max|bracket| cut6 = {mx:.3e}", flush=True)
OUT["dsub"] = dsub

# (D-beta)
def beta_read(getter, beta, h):
    tag = {0.225: "225", 0.1125: "1125"}[beta]
    bp, XI, KP = getter(f"constp{tag}", h)
    bm, _, _ = getter(f"constm{tag}", h)
    return G.eps_ladder_read(bp, bm, XI, KP, h, beta, 1 - beta ** 2)["reads"]["6.0"]["rho"]

dbeta = {}
for setting, dial, h, rho45, rhofl in (
        ("BASE_h0.125", tag_getter("B"), 0.125,
         my_ladder["E_h0.125"]["const"]["reads"]["6.0"]["rho"],
         my_ladder["E_h0.125"]["flat"]["reads"]["6.0"]["rho"]),
        ("FINEST_h0.03125_Q2", tag_getter("BC"), 0.03125,
         my_ladder["C69_h0.03125_Q2"]["const"]["reads"]["6.0"]["rho"],
         my_ladder["C69_h0.03125_Q2"]["flat"]["reads"]["6.0"]["rho"])):
    ent = {"rho_by_beta": {}, "Delta_by_beta": {}}
    for beta in (0.45, 0.225, 0.1125):
        rho = rho45 if beta == 0.45 else beta_read(dial, beta, h)
        ent["rho_by_beta"][str(beta)] = rho
        ent["Delta_by_beta"][str(beta)] = rho - rhofl
        cmp(f"dbeta/{setting}/Delta({beta})", rho - rhofl,
            S["D_beta"][setting]["Delta_by_beta"][str(beta)])
    bs_ = np.array([0.1125, 0.225, 0.45])
    ds_ = np.array([abs(ent["Delta_by_beta"][str(b)]) for b in bs_])
    ent["beta_exponent_fit_absDelta"] = float(np.polyfit(np.log(bs_), np.log(ds_), 1)[0])
    cmp(f"dbeta/{setting}/exponent", ent["beta_exponent_fit_absDelta"],
        S["D_beta"][setting]["beta_exponent_fit_absDelta"])
    dbeta[setting] = ent
    print(f"dbeta {setting} done", flush=True)
OUT["dbeta"] = dbeta

# instrument check (amended-T2 analogue): gate S1 fit on analytic lead
# samples vs the closed-form split bilinears, eps = 2h, S > 0.05 mask
t2 = {}
for label, getter, h in (("cache_h0.125", cache_getter, 0.125),
                         ("C69_h0.03125_Q2", tag_getter("Q2"), 0.03125)):
    for beta_s in (G.BS, 0.0):
        bp, XI, KP = getter("constp", h)
        xi_f = np.concatenate([-XI[:0:-1], XI])
        gl = G.lead_samples(beta_s, h, xi_f, KP)
        P, Dxx, A, _ = G.s1_bilinears_from_samples(gl, h, beta_s, xi_f, KP, 2 * h)
        Pc, Dxxc, Ac, Sm = G.lead_bilinears_closed(beta_s, xi_f, KP, 2 * h)
        m = Sm > 0.05
        rec = {}
        for nm, mine, exact in (("P", P, Pc), ("Dxx", Dxx, Dxxc), ("A", A, Ac)):
            scale = np.max(np.abs(exact[m]))
            rec[nm] = float(np.max(np.abs(mine[m] - exact[m])) / scale)
        t2[f"{label}/beta{beta_s}"] = rec
    print(f"T2 {label} done", flush=True)
OUT["T2_analogue"] = t2

# SVD spot check of the fit path: per-point lstsq vs the gate's Gram solve
bp, XI, KP = G.load_p66("constp_Q2_h0.03125")
bm, _, _ = G.load_p66("constm_Q2_h0.03125")
xi_f, B = G.full_line(bp, bm, XI)
g = np.stack([B[:, :, mm, 0] for mm in range(7)], axis=-1)
h = 0.03125
eps = 2 * h
P, Dxx, A, resid = G.s1_bilinears(B, h, G.BS, xi_f, KP, eps)
rng = np.random.default_rng(60)
idx = set()
while len(idx) < 120:
    idx.add((int(rng.integers(0, g.shape[0])), int(rng.integers(0, g.shape[1]))))
idx |= {(0, 0), (320, 100), (640, 200), (320, 0)}
worst_sp = 0.0
for (i, j) in sorted(idx):
    xi, kp = xi_f[i], KP[j]
    a = 1 - G.BS ** 2
    Sx = np.sqrt(xi ** 2 + a * kp ** 2)
    lam1, lam2 = (xi * G.BS - Sx) / a, (xi * G.BS + Sx) / a
    Dm = np.arange(7) * h
    E = np.column_stack([np.exp(lam1 * Dm), np.exp(lam2 * Dm)])
    sc = np.max(np.abs(E), axis=0)
    coef, *_ = np.linalg.lstsq(E / sc, g[i, j], rcond=None)
    c1, c2 = coef[0] / sc[0], coef[1] / sc[1]
    Pv = c1 * np.exp(lam1 * eps) + c2 * np.exp(lam2 * eps)
    worst_sp = max(worst_sp, abs(Pv - P[i, j]) / max(abs(P[i, j]), 1e-300))
OUT["svd_spot_check"] = {"n_points": len(idx), "worst_rel_diff_P": float(worst_sp)}
print(f"SVD spot check: worst rel diff {worst_sp:.3e} over {len(idx)} points", flush=True)

OUT["summary"] = {"n_comparisons": ncomp[0], "worst_rel_diff": worst["rel"],
                  "worst_where": worst["where"],
                  "worst_rel_diff_significant": worst_sig["rel"],
                  "worst_sig_where": worst_sig["where"],
                  "worst_abs_diff": worst_abs["abs"], "worst_abs_where": worst_abs["where"],
                  "wall_s": time.time() - t00}
json.dump(OUT, open(f"{WP}/gate60/results/g60_stored.json", "w"), indent=1)
print("SUMMARY", json.dumps(OUT["summary"]), flush=True)
