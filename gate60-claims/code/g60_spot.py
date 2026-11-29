#!/usr/bin/env python3
"""Gate-60 fit-path cross-validation: the gate's vectorised Gram solve
vs per-point SVD lstsq solves of the same registered two-exponential
fit (WITH the registered degenerate basis where |lam1-lam2|*6h < 1e-8),
at 124 sampled (xi, kperp) points of the C69 grid (h = 0.03125, Q2),
eps = 2h, const control. Writes gate60/results/g60_spot.json.

Note (disclosed in GATE60_REPORT): the first spot-check pass omitted
the degenerate basis in the SVD reference and showed a 1.56e-4 worst
relative difference, localised at the degenerate (xi, kp) = (0, 0)
class point -- an artefact of the check's reference solve (two
identical design columns; the amplitude split is arbitrary and the
eps-evaluation inherits it), not of either production path. With the
registered basis in both solves, the paths agree as recorded here."""
import json, sys
import numpy as np
sys.path.insert(0, "/home/hatch/workspace/warp-pilot/gate60/work")
import g60_lib as G

WP = "/home/hatch/workspace/warp-pilot"
bp, XI, KP = G.load_p66("constp_Q2_h0.03125")
bm, _, _ = G.load_p66("constm_Q2_h0.03125")
xi_f, B = G.full_line(bp, bm, XI)
g = np.stack([B[:, :, m, 0] for m in range(7)], axis=-1)
h = 0.03125
eps = 2 * h
P, Dxx, A, resid = G.s1_bilinears(B, h, G.BS, xi_f, KP, eps)
rng = np.random.default_rng(60)
idx = set()
while len(idx) < 120:
    idx.add((int(rng.integers(0, g.shape[0])), int(rng.integers(0, g.shape[1]))))
idx |= {(0, 0), (320, 100), (640, 200), (320, 0)}
rows = []
for (i, j) in sorted(idx):
    xi, kp = xi_f[i], KP[j]
    a = 1 - G.BS ** 2
    Sx = np.sqrt(xi ** 2 + a * kp ** 2)
    lam1, lam2 = (xi * G.BS - Sx) / a, (xi * G.BS + Sx) / a
    Dm = np.arange(7) * h
    degen = abs(lam1 - lam2) * 6 * h < 1e-8
    if degen:
        E = np.column_stack([np.exp(lam1 * Dm), Dm * np.exp(lam1 * Dm)])
    else:
        E = np.column_stack([np.exp(lam1 * Dm), np.exp(lam2 * Dm)])
    sc = np.max(np.abs(E), axis=0)
    coef, *_ = np.linalg.lstsq(E / sc, g[i, j], rcond=None)
    c1, c2 = coef[0] / sc[0], coef[1] / sc[1]
    if degen:
        Pv = c1 * np.exp(lam1 * eps) + c2 * eps * np.exp(lam1 * eps)
    else:
        Pv = c1 * np.exp(lam1 * eps) + c2 * np.exp(lam2 * eps)
    rows.append({"i": i, "j": j, "xi": float(xi), "kp": float(kp),
                 "P_gate": float(P[i, j]), "P_svd": float(Pv),
                 "rel_diff": float(abs(Pv - P[i, j]) / max(abs(P[i, j]), 1e-300)),
                 "fit_resid": float(resid[i, j]), "degen": bool(degen)})
rows.sort(key=lambda r: -r["rel_diff"])
out = {"n_points": len(rows), "worst_rel_diff": rows[0]["rel_diff"],
       "median_rel_diff": float(np.median([r["rel_diff"] for r in rows])),
       "worst_five": rows[:5],
       "note": "SVD reference uses the registered degenerate basis; see docstring."}
json.dump(out, open(f"{WP}/gate60/results/g60_spot.json", "w"), indent=1)
print(json.dumps({k: out[k] for k in ("n_points", "worst_rel_diff", "median_rel_diff")}))
