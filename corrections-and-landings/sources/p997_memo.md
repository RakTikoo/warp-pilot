# PHASE 997 — ANCHOR JET-PATH THREADING: MEMO

**Verdict: D2 — THE THREADING IS BOUNDED** (at the registered
Level-1 scope). No consistent jet path exists inside the anchor
island over the extended span at any rung of the ladder. The
anchor does not carry; no member banks; Gate-70 does not arise;
charge step 2 (remaining zones, assembly) does not arise.
Spend: **171,887 screens / 52 refined / 0 audits** against caps
200,000 / 20,000 / 200. Registration and amendments:
`phase997/work/p997_registration.md` (E-997-1…6, amendments
2a–2g). Path record: `phase997/results/p997_path_anchor.json`.

## 1. Entry controls (E-997-1) — all pass

- **EC-1** 991's stage-1 anchor feasibility at R_NUC
  (24.2156185899) and 24.500973929 reproduced through the lineage
  route exactly (same code path, diff 0.0).
- **EC-2** The governing true-frame re-read of the same perts:
  both feasible at target — worst margins 0.549 / 0.933, worst
  true-frame D3n 1.116 / 0.702. The island points 991 found are
  real in the true frame.
- **EC-3** 991's v6 baseline reproduced exactly from the banked
  136 writes: comb 10,670 bad points, sample needy 58/78.
- **EC-4** Frame cross-check at 984's island pert: f64 true-frame
  D3 equals mp true-frame D3 to all printed digits (642.5735 at
  β=1.0; 559.6130 at β=1.25), and f64 lineage D3 equals the mp
  hybrid (1209.2074; 1163.6365). Each frame is self-consistent
  across precisions; the two frames differ materially from each
  other, as the amendment warned.

## 2. Frame amendment (entry 2055) — application

Every deciding Type-I/D3 read in this phase went through
phase993's rebuilt TRUE adapted frame (`_frame_mp_true`);
EC-margin reads through wa stand; lineage D3 appears only as
the companion `D3_hybrid`. Optimisation-loop reads used the
identical f64 physics with aggregate charging (p962's screens
are ceil(cumulative points/100), so totals are identical);
all verification and deciding reads used the standard
per-call path.

**FLAGGED FOR 998's RE-AUDIT** (as charged): 991's exposed
lineage-frame D3 reads — its stage-1 per-beta `min_d3` values
in `p991_front_jets.json` and v6's needy flags / optimisation
history in `p991_design_anchor.json`. Their margin and wa
Type-I legs stand; the D3 magnitudes at wrapped points do not.
(Noted for the parent: 998 has since landed T1, entry 2057 —
no deciding read moves; the flagged items are design-stage
quantities, not deciding reads, and nothing in this phase's
verdict rests on them — 997's own EC-2 re-read the two control
perts in the true frame before designing.)

## 3. What was tried (the formulation trail)

Registered collocation (506 knot unknowns; consistency rows;
W''' hinge constraints; β-continuation; margin deepening),
amended as the diagnostics demanded:

- **PL-pool init** (registered): measurably far outside the
  island (3,117/5,152 stage-A rows active; worst margin −2.503
  at β=0). Replaced (E-997-2a).
- **Continuation threading init** (E-997-2a): predictor–corrector
  march from the banked seed — **19/46 knots threaded feasibly**
  (full ladder, 26 dirs), 27 breaks. Its jet columns show the
  threading mechanism directly: on the left span the corrector
  found da2 sawtoothing at ±10.7 (the only way to keep da1 in
  range while da2 does the island's work).
- **Consistency projection dropped** (E-997-2b): the projection
  is consistency-exact but destroys island membership (worst
  margin −328.1 after projection vs −4.6 in the thread).
- **Boundary taper rows** (E-997-2c), **depth-seeking targets**
  (E-997-2d: hinge-only polish rode the walls — the seed knot's
  D3n fell 1.13 → 0.008 under it), **exact-consistency
  parameterisation** (E-997-2e: 191 unknowns, trapezoid
  integration — consistency holds at 5.6e-16 identically),
  **raw-margin optimiser residual** (E-997-2f: the Type-I fold
  is a zero-gradient plateau; wa's raw margins are NaN exactly
  at non-Type-I points, so the residual uses raw margins where
  finite and −1 + min(d3n, 0) where not), **solver box widened**
  (E-997-2g: the exact-consistency fit violates 991's search
  box in five components — a first derivative's range is a
  consequence of the second-derivative path, not a choice).
- **Solvers**: scipy TRF in three parameterisations (knot,
  integrated, Chebyshev-spectral M=7 and M=14), plus a
  hand-rolled LM with a gamma-metric trust region (built after
  measuring that every damped GN step at the stall increases
  the true cost — the linear model fails at |s| ≈ 7 in θ
  units; Jacobians FD-verified exact throughout).

Every formulation stalls infeasible at the same wall.

## 4. The anatomy (the D2 substance)

Final deciding-grade verification (knots + Hermite midpoints,
26 dirs, full ladder, true frame) of the three best consistent
paths: worst margins **−1.900 / −1.000 / −1.574**, min D3n
**−0.630 / −0.0013 / −1.533**, with **895 / 887 / 740 of 910**
(radius, rung) pairs failing. At the spectral endpoint the
mid-span knots (19–43) sit at worst margins −0.001…−0.07 with
|d3n| ~ 1e-6 — the path rides the Type-I boundary along the
whole span; the worst pockets are the right tail (knots
38–45). The failure is present at β=0: it is not a speed
effect.

**Mechanism.** Per-radius island depth lives on
ODE-inconsistent spike jets — sustained (da2, dm2, ds2) ≈
(+45, +63, +125) with first derivatives ≈ 0 (991's stage-1
family; EC-2-verified deep in the true frame: D3n 0.70–1.13).
The trapezoid identity forbids a function from sustaining
them: first derivatives must integrate second derivatives, so
a sustained +45 in da2 drives da1 through any feasible range
within a few knots, and the sawtooth that keeps da1 bounded
passes through jets where the island's cross-section has
collapsed. On the consistency manifold, the island is a
near-degenerate ridge (d3n ≈ 0), not the fat tube it is
pointwise (993). **This is the distinction from 991**: 991
failed to interpolate scattered island samples; 997 posed the
function-space problem directly and the consistent-path
problem itself is infeasible at this scope.

**Counter-evidence, on the record**: the corrector's 19
pairwise-feasible knots show local feasibility is not empty.
The obstruction is global assembly. A method that assembles
those knots into a verified consistent path reopens the
phase (priced in §7).

## 5. D2 protocol (E-997-5) — arm by arm

- **W''' ×10 relaxation**: endpoint *identical* to the
  unrelaxed run (cost 477.77, worst −1.9). W''' is not the
  binding family. SURVIVES.
- **Two independent initialisations**: three used (PL pool;
  continuation thread; 991 stage-1 island branch — the last
  starts closest, cost0 704, and still stalls at worst −1.0,
  d3n −0.0013). SURVIVES.
- **M\* lowered to F_T**: stalls sit at margins −1.0…−1.9,
  two decades above any floor in [5e-8, 0.05]; the hinge
  geometry at the stall is floor-insensitive. SURVIVES IN
  SUBSTANCE.
- **Knot refinement h→h/2**: attempted three times, each
  INVALID on init ill-posedness (incidents I-997-2/3/4 —
  Hermite transfer of the sawtooth jet field overshoots to
  da2 ±4900 territory; the lstsq through the refined
  integration map is ill-conditioned, fit deviation 281;
  the PL-V2 transfer exposes that the thread's own σ jets
  are not an approximate jet field — its dsg2 integrates to
  dsg1 −66.8). Refinement in substance was executed in the
  spectral discretisation (M 7→14): optimiser cost fell
  (478→273) while verification worsened (−3.749, −11.97).
  No feasible path at finer resolution. SURVIVES IN
  SUBSTANCE, with the literal knot-form arm recorded as
  attempted-and-invalid rather than silently absent.

## 6. Incidents (on the face)

- **I-997-1** First thread-init run (no per-knot
  checkpointing) was lost to a 2,400 s timeout after ~2 knots;
  the rewritten version checkpoints every knot. The first
  A,B,C polish run was later lost to a service restart
  (~1,930 screens of in-flight stage-A work; banked stages
  unaffected). Both are process losses, named here.
- **I-997-2** h/2 arm, lstsq init: fit deviation 281,
  integrated da2 to ±4,900; stage ran from cost0 ~1e123 —
  invalid, excluded from evidence.
- **I-997-3** h/2 arm, Hermite read-off init: midpoint
  second derivatives of the sawtooth thread overshoot;
  integrated da1 to 10.58 — invalid, excluded.
- **I-997-4** h/2 arm, PL-V2 init: integrated dsg1 to −66.8,
  dsg0 to −25.7 (the thread's σ inconsistency at full
  strength); stage ran from cost0 ~3e48 — invalid, excluded.
- The E-997-2b projection measurement (−328.1) is recorded
  with its amendment; it was caught by diagnostic before any
  deciding run used the projected path.

## 7. Receipts, scope, and what remains

- **Phase 996 (entry 2056) receipt**: noted — the threaded
  writes share the HD-at-speed genus. The σ″-scale quantity
  this formulation tracks is the path's **dsg2** component,
  rate-bounded by the registered W''' constraint (1e3).
  Realised values: thread max |dsg2| = 90.0 (at the pert-box
  edge); the fitted consistent path's dsg2 range is
  (−79.85, +15.44). No acceptance change was made.
- **Scope of the bound**: the ANCHOR zone's Level-1 jet-path
  problem, extended span [23.5936, 25.2626], full ladder,
  registered floors. band_left, cf_17p4, doorway, band_right
  and deep were NOT threaded — their 991 stage-1 jet
  feasibility stands untouched, and no threading bound is
  claimed for them. β_op remains 1.0 (984's bound, entry
  2047); 997 closes the at-speed design route at its first
  zone, it does not move the front.
- **Reopening condition / priced remainder**: a continuation
  march run natively at K=91 (no grid transfer) ≈ 50k
  screens, or β-homotopy threading from a β≤1 solution.
  If the anchor ever carries, the remaining zones price at
  991's rates (threading 40–60k screens; certificates +
  assembly ~9k refined + ~15k screens) — untested here.
- **No member record** is banked; there is nothing for
  Gate-70. NO ledger append by this phase (verdict delivered
  to the parent only).
