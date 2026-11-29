#!/usr/bin/env python3
"""Gate-60 controls verification:
 (1) md5 of the inherited generator and of p691_lib vs the phase's claims;
 (2) Phase 444 block provenance: every block file's md5/shape/grid
     re-verified against results/p444_block_provenance.json (the repaired
     file) and against the generator's registered conventions;
 (3) the phase's C-3 claim as a file fact: phase444/results/
     p444_controls.json (their verbatim re-run output) diffed leaf-by-leaf
     against the stored phase69/results/p691_results.json; likewise
     p444_g0.json vs p691_g0.json;
 (4) unmodified re-runs of phase69/p691_check.py and
     phase444/work/p444_check.py (JSON-level checkers; controls only,
     not in the gate's deciding path);
 (5) bitwise regeneration of a stored block with the inherited generator.
Writes gate60/results/g60_controls.json."""
import hashlib, json, subprocess, sys, time
import numpy as np

WP = "/home/hatch/workspace/warp-pilot"
OUT = {}


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


# (1) code md5s
OUT["code_md5"] = {
    "p661_gf.py": {"md5": md5(f"{WP}/phase66/p661_gf.py"),
                   "phase_claim": "3001bc3d95e369beb7e3dc763064a3e2"},
    "p691_lib.py": {"md5": md5(f"{WP}/phase69/p691_lib.py"),
                    "phase_claim": "5a726fa9234c5492b3d3c31c84c85464"}}
OUT["code_md5"]["p661_gf.py"]["match"] = OUT["code_md5"]["p661_gf.py"]["md5"] == "3001bc3d95e369beb7e3dc763064a3e2"
OUT["code_md5"]["p691_lib.py"]["match"] = OUT["code_md5"]["p691_lib.py"]["md5"] == "5a726fa9234c5492b3d3c31c84c85464"
print("code md5:", OUT["code_md5"], flush=True)

# (2) provenance
PV = json.load(open(f"{WP}/phase444/results/p444_block_provenance.json"))
prov = {"repair_note_present": "repair_note" in PV, "repair_note": PV.get("repair_note"),
        "generator_md5_in_file": PV.get("generator_md5"),
        "generator_md5_matches": PV.get("generator_md5") == md5(f"{WP}/phase66/p661_gf.py"),
        "blocks": {}}
CONFIGS = {"constp": (0.45, 0.0), "constm": (-0.45, 0.0), "flat": (0.0, 100.0)}
for tag, ent in PV["blocks"].items():
    path = f"{WP}/phase444/{ent['file']}"
    d = np.load(path)
    blocks, XI, KP = d["blocks"], d["XI"], d["KP"]
    n_grid = int(round(2 * ent["L"] / ent["h"])) + 1
    rec = {"file_md5_match": md5(path) == ent["file_md5"],
           "shape_match": list(blocks.shape) == ent["blocks_shape"],
           "nxi_match": len(XI) == ent["nxi"], "nkp_match": len(KP) == ent["nkp"],
           "dxi_match": bool(abs((XI[1] - XI[0]) - ent["dxi"]) < 1e-12),
           "dkp_match": bool(abs((KP[1] - KP[0]) - ent["dkp"]) < 1e-12),
           "xi_max": float(XI[-1]), "kp_max": float(KP[-1]),
           "grid_N_formula_match": n_grid == ent["grid_N"],
           "beta_xsite_match": (abs(CONFIGS[ent["config"]][0] - ent["beta"]) < 1e-15
                                and abs(CONFIGS[ent["config"]][1] - ent["xsite"]) < 1e-15),
           "dtype": str(blocks.dtype),
           "all_finite": bool(np.all(np.isfinite(blocks)))}
    rec["all_match"] = all(v for k, v in rec.items() if k.endswith("match"))
    prov["blocks"][tag] = rec
    print(f"prov {tag}: {rec['all_match']}", flush=True)
OUT["provenance"] = prov

# (3) C-3 / C-2 as file facts
def leaf_diff(a, b, path="", acc=None):
    if acc is None:
        acc = {"n": 0, "worst_rel": 0.0, "worst_where": None, "worst_abs": 0.0}
    if isinstance(a, dict) and isinstance(b, dict):
        for k in a:
            if k in b:
                leaf_diff(a[k], b[k], f"{path}/{k}", acc)
    elif isinstance(a, list) and isinstance(b, list):
        for i, (x, y) in enumerate(zip(a, b)):
            leaf_diff(x, y, f"{path}[{i}]", acc)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)):
        acc["n"] += 1
        r = abs(a - b) / max(abs(b), 1e-300)
        if r > acc["worst_rel"]:
            acc["worst_rel"], acc["worst_where"] = r, path
        acc["worst_abs"] = max(acc["worst_abs"], abs(a - b))
    return acc


C3 = json.load(open(f"{WP}/phase444/results/p444_controls.json"))
S = json.load(open(f"{WP}/phase69/results/p691_results.json"))
OUT["C3_file_diff"] = leaf_diff(C3, S)
print("C3 file diff:", OUT["C3_file_diff"], flush=True)
G0a = json.load(open(f"{WP}/phase444/results/p444_g0.json"))
G0b = json.load(open(f"{WP}/phase69/results/p691_g0.json"))
OUT["C2_file_diff"] = {
    "rho_const_p444": G0a["G0_reproduction"]["rho_const"],
    "rho_const_stored": G0b["G0_reproduction"]["rho_const"],
    "rel_diff_const": abs(G0a["G0_reproduction"]["rho_const"] - G0b["G0_reproduction"]["rho_const"])
    / abs(G0b["G0_reproduction"]["rho_const"]),
    "rho_flat_p444": G0a["G0_reproduction"]["rho_flat"],
    "rho_flat_stored": G0b["G0_reproduction"]["rho_flat"],
    "rel_diff_flat": abs(G0a["G0_reproduction"]["rho_flat"] - G0b["G0_reproduction"]["rho_flat"])
    / abs(G0b["G0_reproduction"]["rho_flat"]),
    "G0_pass_both": bool(G0a["G0_pass"] and G0b["G0_pass"])}
print("C2 file diff:", OUT["C2_file_diff"], flush=True)

# (4) checker re-runs (unmodified)
for name, script in (("p691_check", f"{WP}/phase69/p691_check.py"),
                     ("p444_check", f"{WP}/phase444/work/p444_check.py")):
    t0 = time.time()
    p = subprocess.run([f"{WP}/venv/bin/python", script], capture_output=True, text=True)
    lines = p.stdout.strip().splitlines()
    OUT[f"{name}_rerun"] = {"exit": p.returncode,
                            "n_pass_lines": sum(1 for l in lines if l.startswith("PASS")),
                            "n_fail_lines": sum(1 for l in lines if l.startswith("FAIL")),
                            "last_line": lines[-1] if lines else "",
                            "wall_s": time.time() - t0}
    print(name, OUT[f"{name}_rerun"], flush=True)

# (5) bitwise regeneration of the stored constp H2 block
sys.path.insert(0, f"{WP}/phase66")
import p661_gf as GF  # the inherited generator -- this control's subject
h = 0.015625
XI = np.arange(0.0, 6.0 + 1e-9, 0.075)
KP = np.arange(0.0, 6.0 + 1e-9, 0.12)
t0 = time.time()
blocks = GF.gf_blocks_const(0.45, 200.0, h, 0.0, XI, KP)
wall = time.time() - t0
d = np.load(f"{WP}/phase69/gf_p66/gf7_constp_H2_h0.015625.npz")
OUT["bitwise_H2"] = {
    "blocks_bitwise_equal": bool(np.array_equal(blocks, d["blocks"])),
    "XI_bitwise_equal": bool(np.array_equal(XI, d["XI"])),
    "KP_bitwise_equal": bool(np.array_equal(KP, d["KP"])),
    "regen_wall_s": wall}
print("bitwise H2:", OUT["bitwise_H2"], flush=True)

json.dump(OUT, open(f"{WP}/gate60/results/g60_controls.json", "w"), indent=1)
print("CONTROLS WRITTEN", flush=True)
