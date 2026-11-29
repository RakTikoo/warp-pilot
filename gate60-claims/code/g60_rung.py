#!/usr/bin/env python3
"""Gate-60: independent re-derivation of Phase 444's new rung
(h = 0.0078125, Q baseline 'H3' and Q2) from the phase444 GF blocks on
the gate's own machinery, diffed against phase444/results/
p444_results.json; then the extended-ladder scaling analysis and the
clause (i)-(v) evaluation at both candidate settings, ALL on gate
numbers. Writes gate60/results/g60_rung.json."""
import json, sys, time
import numpy as np
sys.path.insert(0, "/home/hatch/workspace/warp-pilot/gate60/work")
import g60_lib as G

WP = "/home/hatch/workspace/warp-pilot"
R = json.load(open(f"{WP}/phase444/results/p444_results.json"))
GST = json.load(open(f"{WP}/gate60/results/g60_stored.json"))
BAR = 5e-3
H = 0.0078125
OUT = {"scope": "Phase 444 new rung re-derived on gate machinery", "diffs": {}, "reads": {}}
t00 = time.time()
worst_sig = {"rel": 0.0, "where": None}
ncomp = [0]


def cmp(name, mine, stored):
    r = abs(mine - stored) / max(abs(stored), 1e-300)
    ncomp[0] += 1
    if abs(stored) >= 1e-9 and r > worst_sig["rel"]:
        worst_sig["rel"], worst_sig["where"] = r, name
    OUT["diffs"][name] = {"mine": float(mine), "stored": float(stored), "rel_diff": float(r)}


def cmp_reads(prefix, my_reads, st_reads):
    for cut in ("2.0", "3.0", "4.5", "6.0"):
        mr, sr = my_reads[cut], st_reads[cut]
        cmp(f"{prefix}/{cut}/rho", mr["rho"], sr["rho"])
        cmp(f"{prefix}/{cut}/rho_finest4", mr["rho_finest4"], sr["rho_finest4"])
        for i, (a, b) in enumerate(zip(mr["bracket_by_eps"], sr["bracket_by_eps"])):
            cmp(f"{prefix}/{cut}/bracket_eps[{i}]", a, b)
        if cut == "6.0":
            for j in (0, 1):
                cmp(f"{prefix}/{cut}/spread[{j}]", mr["model_spread_M1_M5"][j],
                    sr["model_spread_M1_M5"][j])
            for m in ("M1", "M2", "M3", "M4", "M5", "M6"):
                for kk in ("full", "finest4"):
                    cmp(f"{prefix}/{cut}/var_{m}_{kk}", mr["model_variants"][m][kk],
                        sr["model_variants"][m][kk])


def getter444(suffix):
    def g(cfg, h):
        return G.load_p444(f"{cfg}_{suffix}_h{H}")
    return g


my = {}
for key, suffix in (("H3_h0.0078125_Qbaseline", "H3"), ("Q2_h0.0078125", "Q2")):
    t0 = time.time()
    rp = G.rung_pair(getter444(suffix), H)
    my[key] = rp
    for ctrl in ("const", "flat"):
        cmp_reads(f"ladder/{key}/{ctrl}", rp[ctrl]["reads"], R["ladder"][key][ctrl]["reads"])
    print(f"rung {key} done {time.time()-t0:.1f}s worst={worst_sig['rel']:.3e}", flush=True)

my_sp, my_pert = {}, {}
for key, suffix in (("H3_h0.0078125_Qbaseline", "H3"), ("Q2_h0.0078125", "Q2")):
    rp = G.rung_pair(getter444(suffix), H, mode="disc")
    my_sp[key] = rp
    for ctrl in ("const", "flat"):
        cmp(f"disc/{key}/{ctrl}/rho", rp[ctrl]["reads"]["6.0"]["rho"],
            R["second_path_disc"][key][ctrl]["reads"]["6.0"]["rho"])
    rp2 = G.rung_pair(getter444(suffix), H, epsrel=G.EPSREL_SHIFT)
    my_pert[key] = rp2
    pkey = "H3_eps_shift" if suffix == "H3" else "Q2_eps_shift"
    for ctrl in ("const", "flat"):
        cmp(f"pert/{pkey}/{ctrl}/rho", rp2[ctrl]["reads"]["6.0"]["rho"],
            R["perturbations"][pkey][ctrl]["reads"]["6.0"]["rho"])
    print(f"disc+pert {key} done", flush=True)

# fixed-eps diagnostic at the new h
for name, suffix in (("Qbaseline_H3", "H3"), ("Q2", "Q2")):
    for nm, cfgp, cfgm, bs in (("const", "constp", "constm", G.BS), ("flat", "flat", "flat", 0.0)):
        bp, XI, KP = G.load_p444(f"{cfgp}_{suffix}_h{H}")
        bm, _, _ = G.load_p444(f"{cfgm}_{suffix}_h{H}")
        bc, _ = G.bracket(bp, bm, XI, KP, H, 0.125, bs)
        for cut in ("2.0", "3.0", "4.5", "6.0"):
            cmp(f"fixeps/{name}/{nm}/{cut}", bc[cut], R["fixed_eps_0.125_diagnostic"][name][nm][cut])
print("fixeps done", flush=True)

# ---------------- extended ladders, on GATE numbers throughout ----------
def stored_rho(rung, ctrl):
    return GST["diffs"][f"ladder/{rung}/{ctrl}/6.0/rho"]["mine"]


def ladder_analysis(hs, vals):
    hs = np.array(hs, float)
    vals = np.array(vals, float)
    av = np.abs(vals)
    p_all = float(np.polyfit(np.log(hs), np.log(av), 1)[0])
    p_last3 = float(np.polyfit(np.log(hs[-3:]), np.log(av[-3:]), 1)[0])
    p_last2 = float(np.log(av[-2] / av[-1]) / np.log(hs[-2] / hs[-1]))
    cross = lambda p: float(hs[-1] * (BAR / av[-1]) ** (1.0 / p))
    return {"h": [float(x) for x in hs], "rho": [float(x) for x in vals],
            "monotone_falling": bool(np.all(np.diff(av) < 0)),
            "exponent_all_fit": p_all, "exponent_last3": p_last3,
            "exponent_last2": p_last2,
            "crossing_h_last2": cross(p_last2), "crossing_h_all_fit": cross(p_all),
            "pred_at_finest_from_prev_last2": float(av[-2] * (hs[-1] / hs[-2]) ** p_last2),
            "pred_at_finest_from_prev_all_fit": float(av[-2] * (hs[-1] / hs[-2]) ** p_all)}


ext = {}
for ctrl in ("const", "flat"):
    ext[f"Qbaseline_{ctrl}"] = ladder_analysis(
        [0.25, 0.125, 0.0625, 0.03125, 0.015625, 0.0078125],
        [stored_rho("H_h0.25", ctrl), stored_rho("E_h0.125", ctrl),
         stored_rho("E_h0.0625", ctrl), stored_rho("H_h0.03125", ctrl),
         stored_rho("H_h0.015625_stretch", ctrl),
         my["H3_h0.0078125_Qbaseline"][ctrl]["reads"]["6.0"]["rho"]])
    ext[f"Q2_{ctrl}"] = ladder_analysis(
        [0.125, 0.0625, 0.03125, 0.0078125],
        [stored_rho("Q2_h0.125", ctrl), stored_rho("Q2_h0.0625", ctrl),
         stored_rho("C69_h0.03125_Q2", ctrl),
         my["Q2_h0.0078125"][ctrl]["reads"]["6.0"]["rho"]])
OUT["extended_ladder_gate"] = ext
for k, e in ext.items():
    print(f"ext {k}: all={e['exponent_all_fit']:.4f} last3={e['exponent_last3']:.4f} "
          f"last2={e['exponent_last2']:.4f} cross_last2={e['crossing_h_last2']:.5f} "
          f"monotone={e['monotone_falling']}", flush=True)

# P69-1's ORIGINAL five-rung predictions for the new rung (gate numbers):
# fits over the five stored rungs only, evaluated at h = 0.0078125.
pred = {}
for ctrl in ("const", "flat"):
    hs5 = np.array([0.25, 0.125, 0.0625, 0.03125, 0.015625])
    v5 = np.array([abs(stored_rho(r, ctrl)) for r in
                   ("H_h0.25", "E_h0.125", "E_h0.0625", "H_h0.03125", "H_h0.015625_stretch")])
    p_all5 = float(np.polyfit(np.log(hs5), np.log(v5), 1)[0])
    p_l2_5 = float(np.log(v5[-2] / v5[-1]) / np.log(2.0))
    pred[ctrl] = {
        "exponent_all_fit_5rung": p_all5, "exponent_last2_5rung": p_l2_5,
        "pred_last2": float(v5[-1] * 0.5 ** p_l2_5),
        "pred_all_fit": float(v5[-1] * 0.5 ** p_all5),
        "crossing_h_last2_5rung": float(hs5[-1] * (BAR / v5[-1]) ** (1.0 / p_l2_5)),
        "measured_Q2": my["Q2_h0.0078125"][ctrl]["reads"]["6.0"]["rho"],
        "measured_Qbaseline": my["H3_h0.0078125_Qbaseline"][ctrl]["reads"]["6.0"]["rho"]}
OUT["predictions_from_stored_5rung"] = pred
print("predictions:", json.dumps(pred, indent=1), flush=True)

# ---------------- clause evaluation on GATE numbers ----------------------
def clause_eval(cand, spkey, pertkey, extkey, hcoarser_rho):
    r = my[cand]["const"]["reads"]["6.0"]
    rf = my[cand]["flat"]["reads"]["6.0"]
    rho_c, rho_f = r["rho"], rf["rho"]
    spr = my_sp[spkey]["const"]["reads"]["6.0"]["rho"]
    pr = my_pert[pertkey]["const"]["reads"]["6.0"]["rho"]
    e = ext[extkey]
    return {
        "rho_const": rho_c, "rho_flat": rho_f,
        "rho_const_finest4": r["rho_finest4"],
        "model_spread_M1_M5_const": r["model_spread_M1_M5"],
        "clause_i": {"value": abs(rho_c), "bar": BAR, "pass": bool(abs(rho_c) <= BAR),
                     "margin_factor": float(BAR / abs(rho_c))},
        "clause_ii": {"ratio": float(abs(rho_c) / abs(rho_f)), "limit": 3.0,
                      "pass": bool(abs(rho_c) <= 3 * abs(rho_f))},
        "clause_iii_perturbations": {
            "eps_shift_rho_const": pr, "eps_shift_within_bar": bool(abs(pr) <= BAR),
            "h_step_coarser_rho_const": hcoarser_rho,
            "h_step_coarser_within_bar": bool(abs(hcoarser_rho) <= BAR)},
        "clause_iii_scaling": {
            "exponent_all_fit": e["exponent_all_fit"], "exponent_last2": e["exponent_last2"],
            "exponent_last3": e["exponent_last3"],
            "class_all_fit_[1.4,2.1]": bool(1.4 <= e["exponent_all_fit"] <= 2.1),
            "class_last2_[1.8,2.1]": bool(1.8 <= e["exponent_last2"] <= 2.1),
            "crossing_h_last2": e["crossing_h_last2"],
            "crossing_h_all_fit": e["crossing_h_all_fit"],
            "crossing_above_certified_h": bool(e["crossing_h_last2"] > H and e["crossing_h_all_fit"] > H),
            "monotone_falling": e["monotone_falling"],
            "measured_read_below_bar": bool(abs(rho_c) <= BAR)},
        "clause_iv": {"rel_diff": float(abs(r["rho_finest4"] - rho_c) / abs(rho_c)),
                      "limit": 0.25,
                      "pass": bool(abs(r["rho_finest4"] - rho_c) / abs(rho_c) <= 0.25)},
        "clause_v": {"second_path_rho_const": spr, "ratio": float(spr / rho_c),
                     "pass": bool(np.sign(spr) == np.sign(rho_c) and 0.5 <= spr / rho_c <= 2.0)}}


cert = {}
cert["candidate_a_Q2"] = clause_eval("Q2_h0.0078125", "Q2_h0.0078125", "Q2_h0.0078125",
                                     "Q2_const", stored_rho("C69_h0.03125_Q2", "const"))
cert["candidate_b_Qbaseline"] = clause_eval("H3_h0.0078125_Qbaseline", "H3_h0.0078125_Qbaseline",
                                            "H3_h0.0078125_Qbaseline", "Qbaseline_const",
                                            stored_rho("H_h0.015625_stretch", "const"))
OUT["certification_gate"] = cert
print("cert a:", json.dumps(cert["candidate_a_Q2"], indent=1), flush=True)
print("cert b:", json.dumps(cert["candidate_b_Qbaseline"], indent=1), flush=True)

# Q-invariance at the new rung
qi = {}
for ctrl in ("const", "flat"):
    a = my["Q2_h0.0078125"][ctrl]["reads"]["6.0"]["rho"]
    b = my["H3_h0.0078125_Qbaseline"][ctrl]["reads"]["6.0"]["rho"]
    qi[ctrl] = {"rho_Q2": a, "rho_Qbaseline": b, "rel_diff": float(abs(a - b) / abs(b))}
OUT["q_invariance_new_rung"] = qi
print("Q-invariance:", json.dumps(qi), flush=True)

OUT["summary"] = {"n_comparisons": ncomp[0], "worst_rel_diff_significant": worst_sig["rel"],
                  "worst_where": worst_sig["where"], "wall_s": time.time() - t00}
json.dump(OUT, open(f"{WP}/gate60/results/g60_rung.json", "w"), indent=1)
print("SUMMARY", json.dumps(OUT["summary"]), flush=True)
