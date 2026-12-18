# Phase 1042 — THE FINITE-MOTION WINDOW: MEMO

Charge: ledger entry 2111 (1041's M2), a stage-0
kill-test under the Intake-62 discipline.
Registration: results/p1042_registration.md
(written before any deciding computation).
Machinery: 1037/1041's window form copied with
phase paths (work/p1042_lib.py, p1042_engine.py,
p1042_windows.py — caps 25,000 / 50 / 5,000), the
banked analytic Jacobian (1028's J_an, assemble_J
and coeffs), 1039's exact-family genus adapted
(work/p1042_family.py), 1041's margin-first LP
machinery adapted to the re-posed targets
(work/p1042_kill.py). Formulation: the registered
successive-linearisation max-min LP (scipy
linprog / HiGHS) from the finitely-sourced start.

## Stage 0 — entry controls (3,358 screens)

(a) W-B joint sigma floor 0.0003247627038351908,
rel diff 0.0. (b) Stacked hard-scale floor
6.904789296069733e-05, rel diff 0.0. (c) The warm
verify field-for-field (bad 15, eom_bad 14,
scale_bad, worst margin −96,329.33042951353 at
r = 4.694196271567792, max EOM ratio
1.0000000000000002, the seven scale ratios);
assemble_J vs banked J_AN at max diff 0.0; hinge
census: all 25 span points Type-I at warm.
(d) 1039's knot-31 family attaining point re-read:
scale 3.110110225023107 (reldiff 0.0), |E_sigma|
= 6.94e-18, E_phi/E_psi ratios 2.47e-11 /
3.74e-17. ALL PASS.

## Stage 1 — attainability at 32 / 34

Genus: 1039's, verbatim in form (sig2 solved from
A*sig1 + B*sig2 + 2*C*sig1^2 = 0 at every sample;
verified through point_read at every sample).
Reference jets: the W-B warm state's jets at the
knot. Tier-2 reference branch per the
registration's rule: at BOTH knots the warm
reference carries E_phi at ratio
1.0000000000000002 (over the 1e-3 bar), so the
phi projection target was 0.0 ('zero' branch);
E_psi sat at bar (3.0e-10 / 2.3e-13), 'raw'
branch. Consequence: tier 1's slice (non-sigma
jets frozen at the reference) is inadmissible as
a whole at both knots (its family max, 0.2953 /
0.2952, carries the reference's own E_phi
violation); the attained levels come from the
projected tiers.

KNOT 32 (361 reads): tier 2 admissible max
2.8080731903354033 (100 draws + ascent <= 40);
tier 2b (seeded at tier 2's admissible best,
I-1042-1) 2.908417074155281. ATTAINED
2.908417074155281 = 0.569166 of posed
5.109961001546097. Attaining point: E ratios
[7.5e-17, 3.9e-13, 2.8e-15], |E_sigma|
1.7e-16.
KNOT 34 (lean finish, I-1042-2): tier 1 grid
0.2951773106955481 (inadmissible, as above);
tier 2 draws (no ascent) 2.4539350886511366;
tier 2b (<= 25 reads) 2.538282532639539.
ATTAINED 2.538282532639539 = 0.499497 of posed
5.081681640585908, at REDUCED depth (grading on
the face of p1042_family_k34.json). Attaining
point: E ratios [8.1e-17, 2.3e-13, 1.5e-15].

Note on the tracked maxima: the family script's
max |E_sigma| over ALL reads (3.106e-03 at knot
32) is attained by the (non-family) reference
read — the warm jets are not family-constrained.
Every family-constructed sample solves sig2 from
the closed form; the attaining points verify at
|E_sigma| <= 1.7e-16 through point_read, and
stage 2 re-verified all three sourced points
independently (next section).

## Stage 2 — sourcing + the re-posed window (527 screens)

Sourced jets = the attaining points (1039's
banked tier-2b point for knot 31; stage 1's for
32/34). The registration's independent stop-at-
level ascent was not re-run: the tiers are the
registered finite-motion genus (grid + draws +
pattern ascent over each knot's own jet box on
the exact family), and the cap after I-1042-1/2
did not carry a second ascent; the disclosed
fallback was used. Re-reads: all three sourced
points sit exactly at their attained levels
(scale − level = 0.0), |E_sigma| <= 1.7e-16,
E_phi/E_psi at bar — on_surface_at_bar True at
all three.

Re-posed scale rows: {31: 3.110110225023107,
32: 2.908417074155281, 34: 2.538282532639539};
knot 33 unchanged (5.081681640585908); dust caps
unchanged. Assembled window state
(p1042_window_sourced.npz) verifies under the
re-posed targets: bad 18, eom_bad 15, scale_bad
FALSE (ratios: 31/32/34 exactly 1.0, 33
1.0003656505538405), worst margin
−327,571.5181075166 at r = 4.698385094224999,
max EOM ratio 1.0000000000000002. The full
25-point record is in p1042_sourced_window.json.

## Stage 3 — the LP from the sourced start (5,991 screens)

Assembly at the sourced start (analytic EOM
Jacobian, A1-frozen denominators; provider-FD
scale rows; FD margin rows through the Hermite
chain): all 25 span points Type-I; m0 worst
−327,571.5; e0 maxabs 1.0000000000000002; s0 =
{31: 3.110110225023107, 32: 2.908417074155281,
33: 5.08353976029223, 34: 2.538282532639539}.
Saved at p1042_assembly_sourced.npz.

The LP: equality sense INFEASIBLE; band fallback
INFEASIBLE; the frontier grid (eps in {1e-3...
1e-1} at equality scales; delta in {2e-3, 1e-2,
5e-2} at eps = 1e-3) — status 2 in all eight
entries. No step was ever posed; no duals exist
(an infeasible LP has none); the continuation
never ran. The phase pivoted to the decomposition
the charge's N3 form requires (pure algebra on
the saved assembly, no counter):

- scales-only: FEASIBLE at rho = 0.5 and at full
  bounds. EOM-only: INFEASIBLE at both. Joint:
  infeasible at both.
- Per-knot reachability (re-posed rows): needs
  {31: 0.0, 32: 0.0, 34: 0.0, 33: −0.00186}; all
  feasible alone; ||g|| = {31: 2.231, 32: 2.118,
  33: 10.730, 34: 1.982} (warm's unsourced knots
  read 0.134 / 0.276 / 0.275 in 1041).
- EOM anatomy (work/p1042_eom_anatomy.py,
  p1042_eom_anatomy.json): 45/75 rows over bar;
  Chebyshev floor within the box 0.2837708191560284
  at rho = 0.5 AND at full bounds; by sector —
  phi 0.0, psi 0.0, sigma 0.2837708191560284; by
  point class — knot points 0.0, interval points
  0.28376202372346887; every individual worst
  point's floor is 0.0 (the kill is joint, in the
  interval sigma rows).

Verdict N3 (p1042_verdict.md): the LP dies
again; the killing rows are the interval E_sigma
rows, jointly; the degeneracy account is refined
(scales cured exactly as predicted; per-knot
on-surface exactness does not join).

## Incidents

- **I-1042-1 (tier-2b seed rule + duplicate
  spend):** at knot 32 the tier-2b seed as first
  written (tier 1's incumbent) is inadmissible —
  tier 1's slice inherits the warm reference's
  own E_phi violation (ratio 1.0000000000000002
  at knots 32 and 34 alike). The seed rule was
  amended to the best ADMISSIBLE incumbent (tier
  2's point when tier 1 is inadmissible), and
  tier 2b was made to track its own admissible
  best. The crashed first knot-32 run had spent
  2,864 stage-1 screens with no dump; the re-run
  (deterministic) reproduced its tiers and
  completed. Duplicate spend disclosed; it is
  the direct cause of I-1042-2's tightness.
- **I-1042-2 (stage-1 subcap kills at knot 34;
  lean finish):** the stage-1 guiding subcap
  guard (9,000) killed knot 34's first run during
  tier 2's ascent at stage-1 = 9,078, before any
  dump; raising the (guiding) subcap to 12,000
  and re-running died at the same place at
  12,041 — the duplicate knot-32 spend plus two
  deterministic knot-34 reproductions had eaten
  the stage. Knot 34 was finished LEAN
  (work/p1042_family34.py: full tier-1 grid,
  refinement <= 20, tier-2 draws only, tier-2b
  <= 25, dump after EVERY tier): attained
  2.538282532639539 at reduced depth, graded on
  its face. The 25,000 hard cap was never
  approached by any single run's guard failure
  — the phase total is 24,790, inside it.
- **I-1042-3 (sourcing fallback):** stage 2 used
  the attaining points as the sourced jets
  without an independent stop-at-level ascent
  (the registration's disclosed fallback),
  because the cap after I-1042-1/2 did not carry
  the second ascent. The sourced points are
  finite-motion products of the registered genus
  and re-verify exactly at their levels; no
  deciding read is affected (the LP's start is
  the assembled state either way).

## Spend

Stage 0: 3,358. Stage 1: 14,914 (knot 32:
6,115 net incl. the crashed run's 2,864; knot
34: 5,935 incl. two guard-killed reproductions;
stage totals from the append-only file).
Stage 2: 527. Stage 3: 5,991 (assembly counter
+ the 2,035 manual iteration charge + the start
record; the decomposition and EOM anatomy are
algebra on saved arrays, counter 0). Total
24,790 / 25,000 screens, 0 audits, 0 refined —
inside the hard cap. Mirrors at sweep
granularity throughout, the guard reading the
cumulative file BEFORE the sweep it guards
(the stage-1 guards fired exactly so; no
mirror-before-guard lag occurred).

## Deliverables

p1042_registration.md · p1042_stage0.json ·
p1042_family_k32.json · p1042_family_k34.json ·
p1042_sourced_window.json ·
p1042_window_sourced.npz ·
p1042_assembly_sourced.npz · p1042_kill.json ·
p1042_kill_partial.json · p1042_eom_anatomy.json ·
p1042_spend.jsonl · p1042_verdict.md · this memo.
Banks: none. No ledger append made.
