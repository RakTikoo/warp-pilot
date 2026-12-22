# Phase 1294 — Memo: the field-level solve on the outer block

**Verdict: K2 FAIL** (limb 1). No field-level solution near the host
was reached. The direct Newton stalled at |F|_inf = 5.68e-2; the
stated λ-continuation converged exactly at λ = 0.25 but stalled at
λ = 0.5 on a Hamiltonian-residual plateau of 6.24e-5 (momentum
residuals solved to 2.5e-9), never reaching the full priced source.
The Jacobian condition at the best point reached is **8.44e24** —
reported as the obstruction, per the registered bar. The best field
reached also sits outside the stated neighbourhood (dist up to
0.755 vs the 0.25 bound) and fails the audit at all 37 read points.

## Entry controls — all pass

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, matches.
- **Spline machinery** (the plan's stated validation): nodal values
  reproduced exactly; C²/C¹ jumps across nodes 3.1e-26 at the
  1e-30 probe offset; agreement with scipy's not-a-knot
  CubicSpline in float 6.7e-10 ≤ 1e-9.
- **EC-1284**: 1284's primary solves at all ten block points
  reproduced at **diff 0.0** on every compared field (c strings
  identical, residual_evals equal, final_residual / jac_cond /
  distance / audit diffs all 0.0), using 1284's exact source
  construction (adm rho_dem + certificate rho_A float, per
  I-1291-1).
- **EC-1291**: 1291's joined field rebuilt through its verbatim
  route (banked choices, all t = −0.01) and read at the 10 block
  points and 27 probes — reproduced at **diff 0.0** on the
  compared float fields (stronger than the stated 1e-9 bar);
  census exact: block 10/10 pass, probes 9/27, midpoints 0/9,
  quarter points 9/18, with the sawtooth anatomy intact.

## The pose, as stated in the plan before solving

19 collocation points — 1284's ten block radii plus the nine
interval midpoints (1291's frac-0.5 probe radii). Unknowns: the
nodal **values** of the four radial fields (Ψ, W₁, W₂, W₃) at the
collocation points, 76 in total; each field is the C² cubic
spline (not-a-knot) through its values, so the first and second
radial jets at every point are the interpolant's — free, and
pinned nowhere (the exact defect 1291's anatomy named in the
centred pose: every member's first jet was 0 at its own radius).
Equations: 1281's physical-form York–Lichnerowicz residuals
(H, M_x, M_y, M_z) imposed **simultaneously at all 19 points**
against 1271's priced source (block nodes: rho_src = rho_dem +
certificate rho_A, J_src = J_dem; midpoints: rho_A linearly
interpolated between the bracketing block nodes, J_dem extracted
exactly). Solver: damped Newton at dps 50, Jacobian assembled
from per-point central-FD Jacobians in the 12 radial jet numbers
composed with the exact spline derivative maps; tolerance
|F|_inf ≤ 1e-24; primary start = 1284's t = −0.01 member values
(midpoints interpolated); stated fallback = λ-continuation in
the certificate amplitude, λ ∈ {0.25, 0.5, 0.75, 1.0}, from the
trivial field (Ψ ≡ 1, W ≡ 0 — the exact λ = 0 solution).
Neighbourhood bound dist ≤ 0.25 (1281's measure).

## Solve outcome

- **Direct attempt: STALL.** |F|_inf 26.784 → 1.0156 → 0.08875 →
  0.07495 → 0.05829 → 0.05683 → 0.05682 → 0.05677, with the
  accepted damping collapsing (1/16, 1/256, 1/512); iteration 8
  found no acceptable step in 12 halvings. The member-value
  start is not on a Newton-reachable branch of the field system.
- **λ = 0.25: CONVERGED** in 5 iterations, textbook quadratic,
  all full steps (… → 1.459e-4 → 3.016e-8 → 5.434e-15 →
  1.759e-28). The machinery demonstrably solves this collocation
  system where a near-host branch exists — the same Jacobian
  assembly, the same spline maps.
- **λ = 0.5: STALL** at the 10-iteration cap. One full step
  (2.4719 → 9.243e-5), then a damping-limited crawl (1/32…1/16)
  to **6.245e-5**, decreasing ~1.5% per iteration. The residual
  at the best point is entirely Hamiltonian-carried:
  F_H_max = 6.245e-5, F_M_max = 2.53e-9 — the momentum
  constraints are solved; the Hamiltonian constraint is not.
- λ = 0.75 and λ = 1.0 were not reached (the stated ladder
  stops at the failed stage).
- **Jacobian condition (inf-norm) at the best point reached:
  8.44e24.** The crawl direction is a near-null direction of
  this Jacobian: it carries the field far (dist from host
  0.034…0.755 across the block, outside the stated 0.25
  neighbourhood at 7 of 10 block points) while barely moving
  the residual (block-point distances 0.270, 0.165, 0.065,
  0.034, 0.134, 0.238, 0.349, 0.470, 0.604, 0.755 — outside
  the 0.25 bound at 5 of 10). The internal pose check is
  exact: max |trK − τ| = 6.7e-61.

## Reads of the best field reached

The banked field is the λ = 0.5 stage's final iterate — it
satisfies the constraints against the λ = 0.5-scaled source
only, so its audit is anatomy, not the audit of a solution:

- Block points **0/10 pass**; probes **0/27** (midpoints 0/9,
  quarters 0/18).
- **Type-I at all 37 points; D3n healthy everywhere**
  (0.00148…0.01909); min_margin negative at all 37 points
  (−0.0622…−0.0266, block values −0.0272 at P44 deepening
  monotonically to −0.0622 at P53).
- Implied source vs the **full** priced source: rho_dev max
  0.0984, rms 0.0854; J_dev max 6.6e-5. The rho deviation is
  ≈ 0.5·rho_A along the block — exactly the signature of the
  λ = 0.5 source the field actually satisfies.

## Spend

{0 audits / 13,680 screens / 208 refined} vs caps
{40 / 120,000 / 6,000}. One append-only spend file
(`p1294_spend.jsonl`), verified as this phase's own before
first charge; the cap guard read the cumulative file inside
the loop on every charge path including per-call library
charges (point-residuals counted by an in-driver counter and
charged in blocks; Jacobian assemblies charged at their actual
456 point-residuals); projection guards before every assembly
and stage; never breached.

## Incidents

- **I-1294-1** (machinery, pre-charge, repaired): mpmath 1.3.0's
  `lu_solve` rejects a matrix RHS — the new Spline constructor
  crashed before any charged evaluation (EC-STACK had passed
  and was banked). Repaired by column-wise solves. The first
  spline selfcheck also used white-noise nodal values, whose
  F′′′ ~ 1e12 on this grid made its jump/scipy bars scale-bound
  rather than defect-bound; repaired with a stated smooth test
  field, after which the check passes. No deciding read
  affected.
- **I-1294-2** (accounting, disclosed): the EC-1291 comparison
  crashed on the first non-Type-I probe (min_margin is None on
  both sides). That probe's 2 refined were charged but
  unbanked, and charged a second time when the resumable
  driver re-ran it after the None-safe repair — a 2-refined
  double charge, inside caps. All EC-1291 comparisons then
  reproduced at diff 0.0.
- **I-1294-3** (execution, recovered): the original solve
  process died mid-iteration (λ = 0.5 it8) with its
  block-buffered stdout lost. Per-iteration state banking
  preserved the it7 iterate; a resume driver completed the
  stated strategy from it (the resumed residual reproduced the
  banked value exactly, 6.363949e-05, verifying the
  reconstruction), with the direct and λ = 0.25 histories
  recovered from the live state file and the spend record;
  provenance is noted in `p1294_solution.json`. No charge was
  lost or duplicated.

## What remains

On this family — spline fields on the 19-point collocation
grid, 1281's posing, 1271's source — the constraint system's
host branch is verified to λ = 0.25 of the priced source and
does not continue to λ = 1 under the stated solver. The
obstruction is quantified, not just observed: Jacobian
condition 8.44e24 at the best point, an H-only residual
plateau at 6.24e-5, and a near-null crawl direction that moves
the field (dist → 0.755) without moving the residual. **Not
decided:** whether the branch folds (a turning point between
λ = 0.25 and 0.5) or terminates otherwise — distinguishing
those needs a pseudo-arclength / branch-tracking pose, not
posed here; a finer collocation grid or a different field
basis is likewise a different pose. 1284's inner band,
∇ᵃT_ab = 0, other angles and other betas remain unposed. The
front rests on the 1284 map, the 1291 anatomy, and this
record.

Scope, as registered: one radial stretch of one slice
(θ = π/2, β = 1.0) of the smooth host at sampled strength.
Nothing here is a member or a continuum statement. **BREP and
982's member remain NOT FTL-legal at every outcome.**
