# Phase 1059 — MEMO

**Charge (entry 2129):** run 1058 stage B's priced
remainder — assemble the margin LP from the banked
window (Jacobian persisted at every point), run the
LP and the (eps, delta) frontier, let one candidate
true sweep decide. Cap 8,000 screens.

## Controls (2,506 screens) — PASS at diff 0.0
The banked window's record was reproduced through
the same paths 1058 used (stage-A verification code
re-run on `p1058_window_banked.npz`): interval phi
located 0.0 on all six intervals; interval sigma
located per interval {29: 1.759425968233037e-17,
30: 2.138979333623278e-20, 31: 6.748851730256054e-19,
32: 2.9451309982174067e-18, 33: 1.44004800640469e-18,
34: 2.1021931714273048e-20}, span max
1.759425968233037e-17; psi proved 0 (psi jets vanish
at all span knots); knot point reads and scales
identical (held ratios at the posed levels,
scale_bad FALSE, dust in caps); sweep47 sampled
layer identical (worst margin −8544.959101912798,
n_bad 10, eom_bad 0). Max float abs diff over every
compared field: **0.0**. Note on the charge text:
it quotes the sigma span as 1.7594256266130132e-17
(1058's verdict text); the stage-A record's own
value, reproduced here exactly, is
1.759425968233037e-17. Both are ~14 orders under
bar; the discrepancy is in the two texts, not in
the state.

## Assembly (3,616 screens) — persisted, resumable
Exactly 1058's measured cost: rows 1,141 (span
sweep + analytic EOM Jacobian rows + 7 scale
gradients) + FD margin Jacobian 25 × 99 = 2,475.
The rows were persisted to `p1059_assembly_rows.npz`
on landing; each FD point was persisted to
`work/p1059_jac_partial.npz` (atomic replace) as it
landed, with the cap guard read before each point;
the completed assembly is in `p1059_assembly.npz`.
No cap trip occurred; the resume path was exercised
only in code, not in anger. Start read from the
assembly (true reads): worst margin
−8544.959101912798 at r = 4.697444362855157,
max |e0| = 1.3609843199382428e-17, all 25 window
points Type-I, scales at levels (s0 within 4.2e-12).

## The LP and frontier (pure algebra, 0 screens)
Form: 1041's margin-first LP as staged by 1058 —
maximise t; margin rows at the 25 window points;
EOM rows (150) hard at |e| ≤ 1e-3 (every sector
hard, none traded — 1047's per-sector discipline in
its strictest form); scales at knots 31–34 hard
equalities at 1057's levels; dust knots 29/30/35 as
caps (scale ≤ 2× target); motion = all 11 jets ×
knots {30..35}, knot 29 the anchor; box = jet bounds
∩ rho-ball. All solves after the assembly are
linprog on the persisted arrays (CTR-verified 0
screens over the analysis process).

Registered points (rho = 0.25): LP t* =
−5503.98220612782 (status 0; dx norm 2.887).
Frontier: eps {1e-3: −5503.982, 3e-3: −5503.982,
1e-2: −5503.980, 3e-2: −5503.975, 1e-1: −5503.959};
scale band δ {2e-3: −5494.436, 1e-2: −5456.252,
5e-2: −5265.329}.

Supplementary (labelled, same algebra): rho axis at
(eps = bar, scales eq): rho 0.5 → −2470.130460054933,
rho 1.0 → identical (same vertex; 11/66 coordinates
at bounds). Eps axis at rho = 1.0: eps 1e-2 →
−2470.128, 1e-1 → −2470.107, 1.0 → −2469.897.
Band frontier extended: (rho 0.25) δ 0.1 →
−5026.677, 0.25 → −4310.718, 0.5 → −3117.454,
1.0 → −730.926; (rho 1.0) δ 0.1 → −1992.825,
0.25 → −1276.866, 0.5 → −550.955, 1.0 → −316.207.
Row-set ceilings at rho = 1.0: margins only −0.0;
margins+EOM −70.30891284486792; margins+scales
−0.3498782183398056; full −2470.130460054933.

## Anatomy (duals, cross-checked)
At the rho = 0.25 optimum a single margin row binds
(r = 4.697444362855157, dual −1.0); at the floor
(rho ≥ 0.5) two bind: r = 4.694196271567792 (1037's
original worst-margin address) and
r = 4.697444362855157, both in interval 34. 46 EOM
rows are active at the bar but their dual mass is
0.2333 — equal, to 3 digits, to the eps-axis gain
from eps = 1e-3 to 1.0 (+0.2328): the EOM price is
real but negligible. Scale equality duals: knots
31/32/33 = −0.0; knot 34 = +10734.829772525549 per
absolute unit; × target 0.4446326604190053 =
4772.9 per relative unit, against the band
frontier's finite-difference slope
(5456.252 − 5265.329)/0.04 = 4773.1 — the dual and
the frontier agree, so the exchange rate is
measured two independent ways. Dust duals: knot 35
−0.0178, others 0 (knots 30 and 35 both sit at
their caps at the optimum; only 35's is priced).
Per-knot motion at the floor: |dx| = {30: 3.007,
31: 1.212, 32: 0.083, 33: 3.217, 34: 0.050,
35: 2.998} — the step is carried by knots 30/33/35
while knot 34, whose scale equality is the priced
row, is held almost still: the neighbours' motion
is what knot 34's scale pays for.

Reading: the trade binds, and it binds jointly.
Neither hard family is expensive alone (EOM ≤
70.31 of t*, scales ≤ 0.35, at full box), and the
margins alone just touch 0 with no headroom; with
both families in force the floor is −2470.13, and
the marginal price of progress concentrates in a
single row — knot 34's scale equality — at
~4.77e3 per relative unit. Even a ±100% scale band
at full box leaves t* = −316.21.

## Candidate and sweep
No LP point on any computed frontier reached
t* ≥ 0, so no candidate state exists; per the
charge the deciding true sweep is conditional on a
candidate, and none was run. The unspent budget
(1,823 screens) is the direct consequence. This is
stated plainly: the absence of a sweep is not an
omission — there was nothing to sweep.

## Incidents
None. One accounting note, on the face: the
analysis process mirrored 55 screens at its single
mirror; its own CTR check over the solve section
reads 0 — the 55 are the module-level lineage
reads at import (p1054b_lib's assemble47), the same
import cost folded into stage B's rows mirror
(1,141, identical to 1058's). All LP/frontier
solves are pure algebra on persisted arrays.

## Files
`results/`: p1059_registration.md,
p1059_controls.json, p1059_assembly_rows.npz,
p1059_assembly.npz, p1059_lp.json,
p1059_frontier.json, p1059_spend.jsonl, this memo,
p1059_verdict.md. `work/`: p1059_lib.py,
p1059_controls.py, p1059_stageB.py,
p1059_analysis.py, p1059_jac_partial.npz (25/25).
Spend: **6,177 / 8,000**. No ledger append.
