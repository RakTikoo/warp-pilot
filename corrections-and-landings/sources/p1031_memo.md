# PHASE 1031 — THE GLOBAL CHAIN — MEMO

Charge: ledger entry 2098 (1028's priced successor).
Run the global chain programme in 1026's SS2 form
through 1028's verified analytic Jacobian: the joint
LM solve over all 47 knots (517 columns), warm-started
from 1028's family states, carrying gate and per-stage
acceptance in the lineage's form. Registered cap for
this phase only: 850,000 screens / 200 audits /
25,000 refined. Verdict: **G2 — THE CHAIN STALLS**
(see p1031_verdict.md). Final spend: **547,922
screens, 0 audits, 1 refined** (64.5% of the screen
cap), append-only file p1031_spend.jsonl, mirrored
after every stage, cap guard inside the iteration
loop throughout.

## SS0 — Inheritance

1028's instrument taken as banked: the analytic
Jacobian (phase1028/results/p1028_jac_an.npz, coeffs
p1028_coeffs.npz), the family states (p1028_states.npz),
the E_σ closed form and its gates G1–G4. 1026's
window-scale record stands; its global-floor claim
stays withdrawn (entry 2098). The 185 lineage points
(46 intervals × {midpoint + 2 irrational offsets} +
47 knots) in p1028_jac.PTS order, asserted identical
to the engine's window_points order at import.

## SS1 — The pose and the posed targets

Family config: member SREQ with the smoothed knots
{5, 7, 31, 32, 34} promoted to equality targets
derived from 1028's μ=0 family state. Posed load
targets T* = {6: 6.537619971127869, 8:
6.041364765906933, 33: 5.081681640585908}; derived
smoothed targets {5: 6.537619971127869, 7:
6.284596005031781, 31: 5.138397736051676, 32:
5.109961001546097, 34: 5.081681640585908}. Disclosed
at registration: the μ=0 state's own scales at the
smoothed knots are {5: 4.85e-13, 7: 0.0541, 31:
2.18e-15, 32: 0.1194, 34: 0.1194} — posed, not
sourced; sourcing them was the chain's scale-row
work.

## SS2 — Entry controls (all PASS)

Run 2026-12-17, results in p1031_stage0.json:

- (a) Analytic global σ floor at the warm start:
  5.88897819397971e-11, max floored ratio
  5.4569682106375694e-07 — exact.
- (b) μ=0 attained E_σ maxabs 2.852859829089993e-08,
  max floored ratio 5.102349029412972e-09 — exact.
- (c) Analytic window floors: (5,6)
  0.12669639761852736, (5,6,7) 6.157892628348677,
  (4,5,6,7) 6.1550265144576315 — all diff 0.0.
- (d) State control: audit42 0 flagged at diff 0.0;
  off-knot 45 bad of 230, set-identical; worst
  −237255.60036712268 mp-reproduced at diff 0.0;
  knot 7 SS1 = 6.291626878682982 exactly.
- (e) Family states: Z_inf = warm start at maxdiff
  0.0; μ=0 load scales = T* exactly; smoothed scales
  near zero as disclosed.
- (f) Provider residual == engine.rows — PASSED at
  max diff 0.0 pre-amendment; stands post-amendment
  in the amended form of Amendment A1 (below).
- (g) Provider Jacobian spot check (hinge + scale
  rows, knots 6 and 33, independent point-level FD):
  max violation 8.50e-04 ≤ the registered 1e-2 —
  PASS. (Scope-amended pre-run to hinge + scale
  rows; the EOM block is 1028's verified
  instrument. Control (f)'s tolerance was likewise
  amended pre-run to the relative form.)

Stage-0 spend: 37,400 screens.

## Incidents

**I-1031-1 (trial non-finiteness).** Chain A's first
joint_t1 iteration crashed: a λ-trial state drove
the SET non-finite and the margins' eig inside
read_at raised LinAlgError. Repair: the driver
treats an un-evaluable trial as a rejected trial
and falls through the λ ladder; a non-finite trial
merit is likewise rejected. Deciding reads only
ever run on accepted, finite trials. No deciding
read was affected.

**I-1031-2 (the infinite Jacobian; registration
Amendment A1).** The stall that followed was
diagnosed (diag1/diag2/diag3, stage0b; ~50k screens,
all charged): the provider Jacobian at the warm
start contained entries ~1e300 — the engine's knot
denominator form max(Esc, 1e-300) divides the raw
analytic Jacobian at flat knot points where a
sector's Esc vanishes identically while its raw
Jacobian does not (χ at the flat far knots), so
JTJ = inf and every LM step was garbage. Two
repairs, registered as Amendment A1 before any
chain re-ran:
1. freeze_ctx denominators carry the A3 floor
   max(Esc, 1e-4·(1+scale)) at ALL points (1028's
   own instrument convention). Footprint at the
   warm start (diag3, corrected interleaved layout):
   exactly 7 knot EOM rows sit below the floor with
   E ≠ 0, all ψ-sector at doorway knots
   (r 4.2906–4.3083, 4.6781–4.6958), where
   E_psi ~ 1e-11…1e-14 and Esc_psi ~ 1e-11…1e-13 —
   the engine's raw rows there (±50.5…50.8) are
   ratios of roundoff quantities; the floored
   provider reads them at their honest size
   (≤ 1.01e-05) and equals 100·E/floor exactly.
   Only 4 of the 7 exceed control (f)'s tolerance;
   the provider EOM block equals the directly
   computed floored form exactly and the
   hinge/scale/proximity blocks equal engine.rows
   at diff 0.0. Control (f) stands in that amended
   form. The deciding verify (live denominators)
   was never touched.
2. The driver's LM step is computed by lstsq on the
   Marquardt-augmented system instead of the normal
   equations (same step in exact arithmetic; the
   _lm_solve semantics — λ ladder (1e-4…10), clip
   ±0.5·WIDTH, bounds clip, merit acceptance
   (1−1e-12), keep-best by verify rank then merit —
   unchanged). JTJ's diagonal at the warm start
   spans 0.334…5.04e21 (the top is knot 9's dust
   scale row); the normal equations lose the step
   at that conditioning. Post-repair the provider
   Jacobian is finite everywhere it was evaluated
   (a finiteness guard now raises otherwise).
Also on the record: diag3's first run misclassified
the differing rows through the tier-2 contiguous
layout (the true layout interleaves hinge rows per
point); the corrected rerun above is the record.
A VM restart killed chain A inside gn_t2; it
resumed from the stage banks with no loss (the
restart discipline worked as designed).

## SS3/SS4 — The programme as run

Provider: one read_at sweep over the 185 points;
residual in engine row order (per point 3 EOM rows
[+ 2 hinge rows at tier ≥ 2], then 47 scale rows,
then 517 proximity rows) against denominators frozen
at stage start; EOM Jacobian analytic (1028's
assemble_J with banked coefficients), hinge rows by
point-level FD at active points only, scale rows by
point-level FD in the knot's own jets, proximity
exact. All deciding floor reads through the analytic
Jacobian; FD reads are the registered hinge/scale
model rows only.

- **Chain A (warm start).** joint_t1: stalled at
  iteration 1 under the pre-amendment provider
  (I-1031-2; not re-run — joint_t2 ⊇ its rows and
  ran amended). joint_t2 (amended): it1 accepted
  (frozen merit 1.35455e15 → 1.15654e15), it2
  stalled. gn_t1: it1 accepted stage-locally, it2
  stalled. gn_t2: it1 accepted stage-locally, it2
  stalled. Chain end spend 301,532. Best bank
  A_joint_t2_it1 / progress best A_gn_t1 — verify
  identical to the warm start (diag4).
- **Singles** (from the global best; implicated
  knots by re-implemented verify clauses; gate-safe
  order, load knots last; kept only if the global
  verify rank does not worsen): knots
  [9, 10, 35, 5, 7, 31, 32, 34, 6, 8, 33] — every
  window already at its GN stall (several windows
  accepted internal steps; none changed the global
  state). All KEPT trivially; global verify unmoved.
  Cost ~131k.
- **Chain B (μ=0 start).** Start verify: bad=184,
  eom_bad=33, scale_bad=True, worst margin
  −183,966.5, merit 1.34297e15. joint_t1: it1
  accepted (→ 1.22455e15), it2 stalled. joint_t2:
  it1 accepted stage-locally, it2 stalled. End
  spend 546,266. B's GN stages then stopped by the
  coordinator on the plateau evidence (priced in
  the verdict); B_joint_t2's end bank is the
  chain's record.
- **Chain C: not run.** Its registered start rule
  (best of A/B if it strictly dominates the μ=0.01
  start's rank, else μ=0.01) resolves to chain A's
  best — a continuation on the plateau already
  characterised from 15 stage ends (4 joint stages,
  11 singles). Priced at ~200k in the verdict's
  remainder.

## The result

No state reached the SS5 banking criterion (global
verify CLEAN at full width under the family config
AND carrying_ok). The SS6 acceptance was not run;
no member exists to re-enter Gate-69. The full
plateau anatomy, the load-trade reading, the unrun
remainder and the reopening conditions are in
p1031_verdict.md (G2).

Banks: 39 stage banks under results/banks/ with the
append-only index.jsonl; progress in
p1031_progress.json (global_best = A_gn_t1,
banked = False, singles_done = True). Chain logs:
chainA*.log, chainB.log, singles.log.

## Spend ledger (screens)

stage 0 controls 37,400 · diagnostics (I-1031-1/2:
diag1–4, stage0b) ~49,500 · chain A 214,132
(301,532 cumulative) · singles ~131,000 (439,776
cumulative) · chain B joint stages ~106,500 ·
B_gn_t1 partial ~1,700 · **total 547,922 of
850,000** · audits 0 of 200 · refined 1 of 25,000.
