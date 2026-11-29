# Gate-60 CHECKPOINT — verify Phase 444 (F-P69-1a, the fitted crossing)

**Charge:** ledger entry 1175 (2026-11-27). Verify Phase
444's certification claim (entry 1174) before any quotation:
the (S1) ODE-derivative subtraction assembly, certified at
(G2′)-grade by Phase 444 at h = 0.0078125 × Q2 under clauses
(i)–(v) of CHECKPOINT69's phase certification rule, clause
(iii) by its scaling route. The gate re-judges on its own
machinery: (a) the controls (p691_check.py outcome; the
stored P69-1 ladder re-derivation; the generator's bitwise
block reproduction); (b) the deciding reads at
h = 0.0078125 and the Q-invariance; (c) each clause (i)–(v)
at the certified setting, with a specific ruling on clause
(iii)'s scaling-route pass; (d) the disclosures (ρ_flat
below its predicted band; the provenance-JSON race and its
repair); (e) the claim's exact quotable scope, including
whether P69-4 is unlocked and in what form. On PASS,
assemble the v1.50.0 bundle in landing order and hand it
back (the gate does not push).

**Machinery:** the gate's own implementation
(`gate60/work/g60_lib.py`) of the registered assembly,
written from the registered definitions only (CHECKPOINT69
certification rule + §P69-1; p691_run_record.md §§2, 4, 5,
7; the inherited route-A formulas as restated there). No
phase code in any deciding path: no p691_lib, no p661_lib,
no p601r module is imported by the gate's library; the
analytic lead enters through its closed-form pair samples
e^{λ₋D}/(2S); the two-exponential fits are solved from the
Gram system of the column-scaled design and cross-validated
against per-point SVD lstsq solves (124 sampled points:
worst rel diff 1.35×10⁻¹⁴, median 3.7×10⁻¹⁶). Deciding
reads on the VM (programme venv, Phase-166 pin — frame of
record), float64. The pool was not used; Phase 432's
priority pool run was not disturbed.

**Controls (all before the rung was believed):**
- p691_check.py re-run unmodified: **ALL PASS** (33 PASS
  lines, exit 0).
- Stored P69-1 record re-derived on gate machinery: 968
  comparisons — ladder cut-6 ρ reads (36) worst rel diff
  1.1×10⁻¹³; second path (12) worst 4.3×10⁻¹⁴;
  ε-shift perturbations (4) worst 5.7×10⁻¹⁵; overall worst
  2.42×10⁻¹² (a finest-four fit read; worst abs diff over
  all 968 is 1.24×10⁻¹²). (D-sub) bracket ≡ 0.0 exactly,
  both controls, on gate machinery. Amended-T2 analogue
  (gate fit on analytic lead vs closed-form bilinears):
  ≤ 5.2×10⁻¹² against the 1×10⁻⁶ bar.
- The phase's C-3 as a file fact: p444_controls.json vs
  the stored p691_results.json — 3,939 numeric leaves,
  worst rel diff 0.0. C-2: the two stored G0 JSONs agree
  at rel diff 0.0 (ρ_const = −0.022745503555538192,
  ρ_flat = −0.030870801291118338; G0_pass both).
- Generator bitwise control, run by the gate: the
  inherited generator (md5 3001bc3d95e369beb7e3dc763064a3e2,
  matching the phase's claim; p691_lib md5 likewise)
  regenerated the stored constp H2 block — blocks, XI, KP
  **bitwise equal** (array equality; wall 83.9 s).
- Provenance: all six Phase 444 blocks re-verify against
  the repaired provenance JSON (file md5, shape, grid
  spacings, config β/xsite, grid-N formula, finiteness).
- Phase 444's checker re-run unmodified: **ALL PASS** —
  41 deciding PASS lines + the prediction tests reported
  separately (see correction C-1 in the report).

**Verdict: PASS — the certification claim SURVIVES as
fenced** (GATE60_REPORT.md). Gate deciding reads at the
certified setting (h = 0.0078125 × Q2, cut 6, M1):
ρ_const = +0.002187219369152513, ρ_flat =
+0.0015044479013693961 (phase: +0.0021872193691532577 /
+0.00150444790136911; rel diffs 3.4×10⁻¹³ / 1.9×10⁻¹³) —
below the 5×10⁻³ bar by a factor 2.286. Clauses on gate
numbers: (i) PASS; (ii) PASS (ratio 1.45384 ≤ 3);
(iii) PASS BY THE SCALING ROUTE — ruled in §5 of the
report (six-rung Q-baseline ladder strictly monotone,
all-fit exponent 1.6436 and last-two 1.9559 in the
registration's pre-stated class [1.4, 2.1] / [1.8, 2.1];
Q2 four-rung 1.7972 / 1.9267; fitted crossings
0.0119–0.0129, all above the certified h; the ε-shift
(+0.0021616) and Q-step (+0.0021877) perturbations are
within the bar; the h-step-coarser read is above the
bar, as the crossing anatomy requires — rider G60-R2);
(iv) PASS (1.107% ≤ 25%); (v) PASS (second path
+0.002186935471354741, ratio 0.999870). The Q-baseline
candidate passes all clauses identically (concurring
setting). Q-invariance at the rung: 2.07×10⁻⁴ relative
(const), 1.91×10⁻⁴ (flat).

**Corrections (no verdict touched):** C-1 the phase
checker's deciding-check count is 41 as written, not 45
(rider G60-R4); C-2 the phase memo §7's framing sentence
(the certification "removing the certification block
that has gated those prices since Phase 60") is not
quotable — P69-4 already executed under P69-3's
certification; the prices are gated by the
F-P69-4s-a / F-P69-4t-a obstructions (rider G60-R5).

**Incidents (gate-side, disclosed):** (i) the gate's
rung script crashed on a bookkeeping key error after
its reads were computed; fixed and re-run entire — no
numbers affected; (ii) the gate's first SVD spot-check
omitted the registered degenerate basis in its reference
solve and showed a 1.56×10⁻⁴ artefact at the
(ξ, k⊥) = (0, 0)-class point — an artefact of the
check, diagnosed and corrected (final: worst
1.35×10⁻¹⁴). The phase's provenance-race incident and
its repair are verified as disclosed (rider G60-R7).

**Bundle:** gate60/bundle_v1.50.0/gate60-claims/
(assembled on PASS, handed back; the gate does not
push, create the release, or append to the ledger).

Files: `work/g60_lib.py`, `work/g60_stored.py`,
`work/g60_rung.py`, `work/g60_controls.py`,
`work/g60_spot.py`; `results/g60_stored.json`,
`results/g60_rung.json`, `results/g60_controls.json`,
`results/g60_spot.json`, `results/g60_resid.json`;
`GATE60_REPORT.md`, `GATE60_CHECKPOINT.md`;
`bundle_v1.50.0/`.

THREE GOALS: (1) FTL drive/mechanism — instrument work
only: the route-A subtraction behind the programme's
stationary price items now carries a second certified
assembly of record, in the local pair-function form;
no drive or transport claim. (2) Functional wormhole —
the tube price line's registered follow-up (F-P69-4t-a)
gains the S1 assembly as an adoptable certified object;
otherwise untouched. (3) Best subluminal record — no
content.

**DESK: NO DATA CONTACT.**
