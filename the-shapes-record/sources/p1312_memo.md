# Phase 1312 — The tiled host's realisation, solver-strengthened: the distinguishing test

**Verdict: BETWEEN BARS — PARTIAL. 1 of 30 points solved under the strengthened
protocol (class B 1/10; classes A and C 0/10). Stage 1 did not fire — its
registered condition (no point solves) was not met, and its 700-refined
reserve was not spent.**

## What this phase was for

Phase 1307 posed 1231's banked sector system (ξ-NMC scalar φ, minimal scalar
ψ, χ deformation, σ wrap — the banked system's live sectors) against the
tiled host's demanded stress at its 30 hardest points and solved none: every
fit stalled, and the pose could not distinguish "no pointwise solution
exists for this sector set" from "the banked solver stalls first" (its
Jacobian is computed once and then only Broyden-updated). Phase 1312 is the
distinguishing test: the same 30 points, the same bars, a strengthened
solver protocol — and, conditionally, a span/rank read if the stall
reproduced identically.

## Entry controls (all passed before any pose)

- **EC-STACK**: code-stack versions identical to 1295's banked record.
- **EC-1307a**: 1307's EC-1231 replayed identically, compared at diff 0.0
  against `p1307_entry_controls.json` — pass.
- **EC-1295**: 30 verbatim re-reads against 1295's banked rows at diff 0.0 —
  pass, 0 mismatches.
- **EC-1307b**: passed 30/30 **as amended by incident I-1312-1** (below):
  per point, the rebuilt host context's validation equals 1307's banked
  validation at diff 0.0 and the rows_full extra at the banked float64 best z
  equals 1307's banked record at diff 0.0; the deciding summary reproduces
  within a worst relative diff of 1.744e-12 (tolerance 1e-9, ≥ 6 orders
  below the deciding bars).

## Stage 0 — protocol as stated in the plan before solving

Same 30 points, contexts, rows and deciding bars as 1307 (deciding:
dev_rel ≤ 3e-5 AND max E_over_sc ≤ 1e-3 at dps 50; acceptance 3e-6 / 1e-4
reported; regularity = 1307's test verbatim; degenerate endpoints never
count). Starts in fixed order: **R1** fresh-Jacobian restart from the banked
1307 stalled z; **R2** a second fresh-Jacobian restart from R1's final z;
**X3** the banked z with the χ triple ×3; **S** the host-σ start,
unconditional (1307's 10× progress gate dropped); **X10** χ ×10,
opportunistic. Stop-on-solve with an immediate reporting block. Budget:
stage-0 ceiling 7,300 refined (8000 cap − 700 stage-1 reserve), per-point
fair-share allowances with rollover, later-start reservations, per-start
iteration caps derived before each start.

## Stage 0 — results

**The banked solver's stall was largely the solver.** Fresh Jacobians
improved dev_rel at **30 of 30 points**, by factors of 2.4 to 1.6×10⁵. The
second restart (R2) produced the best data at 29 of 30 points.

- **Solved: B r = 24.2096** (class B, β = 0.1363) — dev_rel **2.067e-06**
  (under even the acceptance bar 3e-6), EOM max **4.363e-05** (acceptance
  level), data **REGULAR** (max|z| ≈ 27.4, Jacobian cond 9.5e5). At this
  point a pointwise solution of the banked sector system **exists**, and
  1307's failure there was the stale Broyden Jacobian. Sector loads at the
  solution: χ 0.522 × λ (the load-bearer, as in 1307's anatomy), σ 0.068,
  φ/ψ ~ 0.
- **Class A** (β = 1.0 grid): 0/10 solved; dev_rel 9.12e-05 … 2.10e-01
  (1307: 0.332 … 0.767). Six points sit at 9.1e-05 … 1.3e-04 — only
  ~3–4.4× above the DEV bar; all 10 bests regular.
- **Class B** (β = 0.1363 census): 1/10 solved; the rest 2.36e-04 …
  8.32e-01 (1307: 0.327 … 2.032). The worst is the right-edge point
  r = 24.235 (dev 0.83, cond ~5e12, the phase's only non-regular best) —
  it resists every start in both phases and stands as a named remainder.
- **Class C** (saddles): 0/10 solved; dev_rel 8.77e-03 … 2.40e-01
  (1307: 0.343 … 0.904); all bests regular.
- EOM rows are at their deciding bar at 12/30 bests — at those points DEV
  alone binds. The χ-heavy starts (X3, X10) never won a point; the σ start
  won only the pathological r = 24.235. No degenerate endpoints (0
  degenerate hits); 13 starts were skipped on the budget rule, 3 on
  stop-on-solve. R2's trace was still descending at its iteration cut at
  7/30 points — those floors are budget floors, not measured stalls.

## Stage 1 — did not fire

The registration fires stage 1 (the span/rank read) **only if stage 0
completes with 0/30 solved**. One point solved, so stage 1 did not run and
the 700-refined reserve is unspent. Consequence, stated plainly: **the
span/rank question for the 29 unsolved points is not decided by this
phase.** Their strengthened-solver floors are measured; whether they are
span facts or deeper basin facts remains open.

## Verdict against the registered bars

- **K1p — NOT MET.** It requires solutions at all 30 points with regular
  data. 1/30 solved, so no full realisation pose is priced as the
  successor on K1p's terms.
- **K2 — NOT MET.** It requires failure at a stated class under the
  strengthened protocol **with the stage-1 read banked**. A point solved,
  stage 1 did not run, and no structural obstruction is named by this
  phase.
- **Between the bars — the registered outcome.** Partial solves reported
  as measured, split by class: **A 0/10, B 1/10, C 0/10**, with the
  distinguishing question answered where the protocol reached: at
  r = 24.2096 the obstruction was the solver, and the same mechanism
  moved every other point by up to five orders of magnitude.

## Successor pricing basis (not charged by this phase)

A restart-chain continuation — further fresh-Jacobian restarts from
1312's banked best z's — is the natural successor form. Measured basis:
per-restart cost 19–26 refined at max_iter 6–8; 8 points within ×10 of
the DEV bar; R2 still descending at cut at 7 points. Scoped to the 8
near-bar + 7 still-descending points at max_iter 60: worst case
15 × (13 + 12×60) = 10,995 refined, expected far below at measured
per-iteration costs. The r = 24.235 point needs its own idea, not more
restarts.

## Spend

{0 audits / 0 screens / 7,178 refined} against caps {40 / 120,000 /
8,000}: entry controls 505 (incl. 14 diagnostic), stage 0 6,673, stage 1
0 (not fired). Cap guard read the cumulative spend file on every charge
path; no cap approached.

## Incidents

- **I-1312-1** — EC-1307b as originally stated failed (1/30 at diff 0.0)
  before any pose. Diagnosis (14 refined, charged, the I-1307-2
  precedent): 1307's deciding read evaluated the fit's full-precision
  mpf z (dps-40 fit output) at dps 50; only the float64 rounding of that
  z was banked, so the banked summ50 is not reproducible at diff 0.0
  from the stored record in principle. The stored-record limbs
  (context validation, rows_full extra — the path 1307's own reporting
  used) reproduce at diff 0.0 exactly; the summary reproduces to
  1.744e-12 worst relative. The control was amended on the record to
  that form and passed 30/30. No 1312 deciding read depends on
  reproducing 1307's summ50; stage 0 starts from the banked float64 z —
  the same z 1307's reporting used.
- **I-1312-2** — the stage-0 driver was killed by a service restart
  after 6 points banked; it resumed from the banked records. One
  host_context charge (6 refined, A r = 24.17825) appears twice in the
  spend file — charged by the killed process before its point record
  banked, and again on resume. Conservative direction; disclosed here.

## Scope

A scoping pose at sampled points on a test host. The one pointwise
solution is not a field, a construction, or a member; the unsolved
points' floors are statements about this sector system at these points
under this protocol. Live sectors only; no negative energy, no quantum
supplies. BREP and 982's member remain NOT FTL-legal at every outcome.
