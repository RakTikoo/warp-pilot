# Phase 1261 — the weight-homotopy at r = 2.7156185899: K2 FAIL

The branch breaks at its first step. The last landed point is the
registered start itself (w = 0, Phase 1241's banked DEV-closed
endpoint), and every positive step failed — at dw = 0.05, 0.025,
0.0125, 0.00625 and at the halving floor 0.003125 — on a solver
that demonstrably steps (66 refined and 13 iterations per
attempt, zero linear-solve failures after the I-1261-2 repair).
The obstruction is not the E_phi ramp itself: at the DEV-closed
endpoint the E_psi row is saturated, and it pins the weighted
max row at every iteration of every attempt, so no step can
reach the weighted bars at any w > 0. The radius's trade-off is
a fold in weight space as well as a barrier in r (1256) and a
failure of point solves (1241). It rests as the realisation
record's single named exception, its obstruction now
characterised in three mechanism families. No third mechanism
is implied.

## Novelty control (before any solve)

Verified on the record, banked in `p1261_plan.json`:

- **vs 1256 (continuation in r):** a different parameter — the
  E_phi row weight at the fixed target radius, against 1256's
  radius continuation toward this radius from both sides
  (B27L broke 0.0346 short from below, B27U 0.1000 from above;
  entry 2459).
- **vs 1214 (frontier tracing):** a different address and object
  (the realisation radius of the 982 member on the mp GN/LM
  route, against the valley knot 24.218 of BRED3-HDN-4 at
  β = 0 on the corrected f64 read in the solve_strong genus); a
  different weighted object (the single E_phi row, all other
  rows at deciding weights, against 1214's μ on the whole EOM
  clause); a different purpose (a homotopy to a cure at the
  deciding weight w = 1, against a frontier census over
  μ ∈ [0, 100]).
- **I-1261-1 (wording correction):** the registration's phrase
  "no branch tracking" for 1214 is imprecise against 1214's own
  memo, which calls Arm T "frozen-Jacobian continuation" and
  banks z_warm chains. The correction is recorded; the
  operative distinctions above stand, and the mechanism as
  posed here — a single-row weight homotopy to the deciding
  point on the mp route at this radius — is unused.

## Entry controls

Both controls were classified at registration time in
`p1261_plan.json`, per the standing entry-controls rule
(A-1166-1 / I-1256-1):

- **EC-STACK (record):** python 3.12.3 / mpmath 1.3.0 /
  numpy 2.5.5 / scipy 1.18.1 — identical to 1241's banked
  EC-STACK; dps 40 iterate, dps 50 deciding.
- **EC-STEP (REPRODUCTION, bar diff 0.0): PASS.** The dps-50
  read at the banked random-0.1 endpoint through the route
  that banked it reproduces `p1241_radius_2.7156185899.json`'s
  rows_dps50 / summary_dps50 at diff 0.0 on every component:
  DEV 1.1263916020677308e-07, E_over_sc [0.871828009702994,
  0.49999999997291306, 0.2906505555458577].
- **EC-BANKED (REPRODUCTION, bar diff 0.0): PASS.** The
  campaign solver replayed from the banked random-0.1 z_start
  at its campaign budget (220) reproduces z_best
  componentwise, summary_dps40, rows_dps50 and summary_dps50,
  all at diff 0.0. (The replay's internal continuation stages
  escalate the E_phi row weight ×4 → ×256 inside the solver,
  as in the campaign; that is 1241's machinery, not this
  phase's homotopy.)

## The homotopy

Schedule (stated in `p1261_plan.json` before running):
dw0 = 0.05, halving on a failed step, floor 0.003125,
grow-back ×2 to 0.05 after a landed step, exact final step to
w = 1; per-step budget 200 refined; a step lands when its
dps-50 read meets the weighted bars at the target w
(DEV ≤ 3.0e-05; max(w·|E_phi|, |E_psi|, |E_sigma|) ≤ 1.0e-03).
Per-step records are banked in `p1261_branch.jsonl`.

| attempt | w target | dw | landed | best DEV (dps 50) | best E_phi / E_psi / E_sigma | refined |
|---|---|---|---|---|---|---|
| 0 (start) | 0.0 | — | (anchor) | 1.126e-07 | 0.871828 / 0.499999999973 / 0.290651 | 0 |
| 1 | 0.05 | 0.05 | no | 1.049e-07 | 0.871828 / 0.499999999973 / 0.290651 | 66 |
| 2 | 0.025 | 0.025 | no | 1.049e-07 | 0.871828 / 0.499999999973 / 0.290651 | 66 |
| 3 | 0.0125 | 0.0125 | no | 1.049e-07 | 0.871828 / 0.499999999973 / 0.290651 | 66 |
| 4 | 0.00625 | 0.00625 | no | 1.049e-07 | 0.871828 / 0.499999999973 / 0.290651 | 66 |
| 5 | 0.003125 | 0.003125 (floor) | no | 1.049e-07 | 0.871828 / 0.499999999973 / 0.290651 | 66 |

**Break:** w_last_landed = 0.0; the next step would need
dw = 0.0015625 < the floor.

### Anatomy of the break

- The five attempts are **one failure seen at five step
  sizes**: the weighted objective differs across them only in
  the phi row's weight, and the phi row never binds the max.
  At every iteration of every attempt the weighted max row is
  **0.499999999973 — the E_psi row**.
- The endpoint sits on an **E_psi plateau**. The diagnosis
  (I-1261-2) measured the endpoint's Jacobian directly: the
  E_psi row is ~9.2e-16 in every direction, and the psi2
  direction (z[4] ≈ 1.006e14, the component that carries the
  DEV closure) moves no row at all (~4.2e-31). E_psi/sc is
  pinned at 0.49999999997291306 — half scale — in a
  neighbourhood of the only DEV-closed point known at this
  radius.
- The branch's steps do move, but only inside the responsive
  subspace: they polish DEV by ~7–10% (1.126e-07 → 1.016e-07
  at dps 40 in the trace; best dps-50 read 1.049e-07) while
  E_phi (0.871828), E_psi (0.499999999973) and E_sigma
  (0.290651) do not move in any shown digit. A step that
  trades toward E_phi cannot register as an improvement while
  the psi row caps the weighted max, and the psi row itself
  has no local gradient to follow.
- So the weight-space picture is stronger than a DEV↔E_phi
  fold: leaving the endpoint along ANY path of
  weighted-bar-satisfying points requires E_psi ≤ 1.0e-03 at
  once, and the psi row is locally constant at 0.5 around the
  DEV-closed point. Combined with 1241's record (E-closed
  points at this radius leave DEV at 0.0746) and 1256's
  (continuation in r breaks from both sides), the two clauses'
  good regions at this radius are separated in every
  parameterisation tried.

## Incidents

- **I-1261-1** — novelty-wording correction (above), banked
  in the plan before any solve.
- **I-1261-2** — machinery. Run 1's five attempts each spent
  13 refined and returned the start point: the solver never
  iterated. Cause: at the endpoint the normal matrix has
  A[4,4] ≈ 1.8e-61 against entries ~1e19, and Phase 1241's
  damping floor is absolute (λ·max(A_ii, 1e-30)), leaving the
  damped pivot ~1e-52 relative — mpmath's lu_solve raised
  "numerically singular" on every try. The campaign solver
  never hit this because it *arrived* at the endpoint through
  Broyden updates and never took a fresh damped step from it.
  Run 1's attempts and its BREAK record are **withdrawn as
  machinery-invalid** (file preserved as
  `p1261_branch_invalid_run1.jsonl`; its charges stand).
  Repair, banked in `p1261_plan_addendum.json` before the
  re-run: inside `solve_weighted` only, the damping floor is
  scale-relative (λ·max(A_ii, 1e-12 · max_j A_jj)); the GN/LM
  form is otherwise unchanged, and Phase 1241's `solve` is
  untouched (EC-BANKED's diff-0.0 reproduction is on the
  unmodified mirror). Run 2 shows lu_fail = 0 throughout.
- **I-1261-3** — record correction: the addendum's first
  draft misstated the diagnosis charge as 85 refined; the
  spend file's exact figure is 16, corrected in the addendum
  itself.

## Spend

Totals {0 audits / 0 screens / 533 refined} against caps
{40 / 400,000 / 8,000}. By stage: entry controls 114,
diagnosis 16, homotopy 403 (run 1: 65 attempts + 4 context;
run 2: 4 context + 330 attempts). The cap guard read the
cumulative spend file inside every charge loop; no guard
fired.

## What remains

Nothing on this radius inside the registered mechanism
families: point solves (1241), continuation in r (1256) and
the weight-homotopy (this phase) have all decided it. No cure
landed, so no joined-profile or audit-debt re-read was owed;
the realisation record's standing is unchanged — DEV clean at
all 1,636 knots (1248), the field-equation clause open at
exactly this one radius, audit debt 4 / nonresidue 0 — and
the formation objection stands discharged at K1p strength.
Any further attack on 2.7156185899 needs a genuinely new
mechanism, uncharged.

Scope: no member standing moves; the continuum refusal and
every gate are untouched. BREP and 982's member remain NOT
FTL-legal.
