# PHASE 1033 — THE CONSTRAINED SOLVE — MEMO

Charge: ledger entry 2101 (1031's reopening
condition (i)). Pose the same joint system to a
constrained solver with the scale rows as hard
equalities. Registered cap for this phase:
400,000 screens / 200 audits / 25,000 refined.
Verdict: **S2 — THE SOLVE STALLS WITH THE
CONSTRAINT ANATOMY** (see p1033_verdict.md).
Final spend: **333,267 screens, 0 audits,
0 refined** (83.3% of the screen cap),
append-only file p1033_spend.jsonl, mirrored
after every stage, cap guard inside the
iteration loop throughout (the callback mirrors
and the sweep mirrors at 46-point intervals).

## SS0 — Inheritance and formulation

Registration: p1033_registration.md (work/ and
results/). 1031's pose verbatim (517 variables,
185 points, JET_BOUNDS, the SS1 family targets:
solved loads {6: 6.537619971127869, 8:
6.041364765906933, 33: 5.081681640585908};
derived smoothed {5: 6.537619971127869, 7:
6.284596005031781, 31: 5.138397736051676, 32:
5.109961001546097, 34: 5.081681640585908}).
Physics through p1033_lib/provider/engine
(1031's, phase paths changed; caps 400,000).
Analytic Jacobian: 1028's verified instrument
(banked coefficients). Amendment A1's floor
convention (max(Esc, 1e-4·(1+scale)) at ALL
points) applies to every frozen denominator.

SOLVER: scipy 1.18.1 trust-constr (registration
SS2's justification: native equality/inequality
nonlinear constraints, sparse Jacobians,
multipliers). The SLSQP fallback was not needed
— trust-constr never raised on formulation
grounds. Objective: the proximity form
0.5·||0.001·(Z−ZREF)/WIDTH||² (1031's proximity
rows moved into the objective; exact diagonal
gradient/Hessian). Constraints, denominators
frozen at each run's start: C1 EOM
|E/den0| ≤ 1e-3 (555 rows, analytic Jacobian);
C2 scale equalities at the 8 non-dust knots
(FD Jacobian, the provider's method); C3 dust
inequalities scale ≤ 2·cap (39 rows, FD,
half-limit active convention); C4 hinge margins
≥ 0 (185 rows, FD at active points — the
provider's hinge-row method with the registered
vacuum exclusion). Deciding reads (verify,
banking) always through the lineage path live.

Measured at registration: one 185-point sweep
= 2,145 screens / ~19 s wall; at warm start A
the margin active set is 30 points (151 points
are exactly-vacuum, h = 0 at scale ≤ 1e-4).

## SS1 — Entry controls (all PASS, exact)

Run 2026-12-17, results in p1033_stage0.json
(spend 5,420 screens):

- (a) Analytic global σ floor at the warm
  start: 5.88897819397971e-11, max floored
  ratio 5.4569682106375694e-07 — exact.
- (b) μ=0 attained E_σ maxabs
  2.852859829089993e-08, max floored ratio
  5.102349029412972e-09 — exact.
- (c) Warm start A reproduced through this
  phase's verify_global: n_bad 33, worst
  margin −183973.62616022385 at
  r = 4.298385094225001, smoothed scales
  {5: 0.0, 7: 0.05796949069270771, 31: 0.0,
  32: 0.12081160015153453, 34:
  0.12079666682991606} — all inside the
  registered tolerances of the charged values
  {0.0, 0.058, 0.0, 0.121, 0.121}. Diagnostics:
  hmarg<0 at 30 points, no non-vacuum point in
  the FT band, 151 exactly-vacuum points,
  Type-I everywhere at A.

## The runs

Per-iteration staged banks under results/banks/
(A_start, A_it1…A_it9; B_start, B_it1…B_it6),
each with its full global verify.

**Run A** (start = bank A_gn_t1; soft budget
stop at cumulative 175,000; maxiter 25; wall
1,618 s): it1 verify-identical to the start.
it2 (trust radius 7.00) stepped out of the
basin: bad 185, eom_bad 185, dust scales
sourced everywhere (ratios ~35–676 at the flat
knots, knot 9 at 367,804×). its 3–9 crawled:
worst margin −180,502.0 (it3), −178,947.9
(it4), −178,074.6 (it5), −177,579.7 (it6),
−177,269.0 (it7), −176,862.4 (it8), −175,524.0
(it9) — n_bad 185 throughout, best-by-verify
A_start throughout.
Ended BUDGET_STOP at it9 (the callback's guard
at cumulative 175k; final cumulative after the
run's closing mirrors 184,818).

**Run B** (start = μ=0 state; start verify
bad 184, eom_bad 33, worst −183,966.5,
matching 1031's chain-B start record; soft
budget stop at cumulative 285,000; maxiter 15;
wall 1,071 s): it1 the start; it2 out of the
basin (bad 185); its 3–6 the worst-margin
crawl (−180,494.8 → −179,052.9 → −178,333.3 →
−177,891.5), best-by-verify B_start throughout.
Ended BUDGET_STOP at it6 (final cumulative
304,150).

Neither run banked; the SS4 acceptance was not
run; no member exists to re-enter Gate-69.

## SS5 — The stall anatomy

Full record: p1033_anatomy.json (spend 29,117
screens). At A_it9 / B_it6, per-set residuals
(the solver's own frozen-denominator form):

- C1 (EOM): A — 362/555 rows over the bar,
  max |E/den0| 2,323.38, violation RMS 444.18.
  B — 299/555 over, max 552.72, RMS 50.83.
  (Both stall states are far off-equation —
  they are not near-misses; the runs' starts,
  at 31–33 bad points, remain the closest
  states seen.)
- C2 (scale equalities, residual = ratio − 1):
  A — smoothed {5: −0.9521, 7: −0.9334, 31:
  −0.9542, 32: −0.9256, 34: −0.9239}; loads
  {6: +0.0466, 8: +0.1048, 33: +0.0299}.
  B — smoothed {5: −0.9673, 7: −0.9564, 31:
  −0.9673, 32: −0.9397, 34: −0.9398}; loads
  {6: +0.00021, 8: +0.00103, 33: +0.00012}
  (B kept the loads at target while sourcing
  nothing at the smoothed knots).
- C3 (dust): all 39 rows violated at both
  stalls (max +0.2425 (A) / +0.2165 (B)
  absolute — the it2 step sourced ~0.2 of
  scale at every dust knot and the crawl never
  removed it).
- C4 (margins): A — 135/185 points negative,
  min −175,523.99, violation RMS 28,699.79.
  B — 112/185, min −177,891.47, RMS 29,078.13.

Linearised joint feasibility at the stalls
(violated/active stack: C2's 8 + violated C1
rows + violated C3 rows + the 60
most-violated C4 rows; margin truncation
disclosed as I-1033-2): A — 469 rows, rank
385, singular values 1.05e-7…1.0e9; the
min-norm correction has norm 3,681.84 and
leaves residual norm 2.013 against a
right-hand side of norm 390,499.61 (per-set
post-correction residual RMS: C1 0.104 vs rhs
RMS 549.99; C2 0.00061 vs 0.7427; C3 0.0160 vs
0.0408; C4 0.0426 vs 50,395.18). With the
correction clipped to ±0.5·WIDTH (209
components at the clip) the residual norm is
1.78e8 — the formal correction is unreachable
at any physical step size. B — 406 rows, rank
339, SV 8.26e-8…9.4e8; correction norm
1,584.35, residual 2.406 vs rhs 395,507.17
(per-set: C1 0.122 vs 69.25; C2 0.398 vs
0.7544 — the one set the B correction does
not fully clear even unclipped; C3 0.0313 vs
0.0358; C4 0.0248 vs 51,059.52); clipped
residual 4.41e7 (158 components at the clip).

KKT (substitute leg, I-1033-1): least-squares
multipliers on the same stacks —
stationarity defect 9.45e-7 (A) / 6.61e-8 (B);
objective gradient norms 1.73e-6 / 3.24e-7;
per-set |v| maxima ≤ 1.6e-4 (A) / 1.4e-4 (B).
Reported as weak evidence on the verdict's
face: with the objective flat, near-stationarity
is near-automatic and no multiplier balance
carries force.

## Incidents

**I-1033-1 (no solver multipliers).** Both runs
ended on the registered budget stop, raised
inside the solver callback; scipy's minimize
therefore returned no result object, and
trust-constr's Lagrange multipliers were never
produced for either run. SS5(ii) was discharged
with the registered substitute (least-squares
multipliers on the violated/active stack, with
the stationarity defect), and the verdict
carries that leg as weak evidence. The final
iterates themselves were banked by the callback
before the stop (A_it9, B_it6), so SS5(i) and
SS5(iii) are complete.

**I-1033-2 (anatomy margin truncation).** The
linearised stack uses the 60 most-violated
margin rows per run (of 135 (A) / 112 (B)
violated), under the anatomy soft budget. The
truncation loads the largest violations first;
the linearised read is thereby, if anything,
generous to feasibility. The per-set residual
table (all 185 margin values) is unaffected.

**I-1033-3 (the it2 step, on the face).** In
both runs the solver's first moving step left
the start basin on every verify clause and no
later iterate recovered the start's rank; the
runs are therefore evidence about the joint
system's local geometry around the basins, not
a close approach that narrowly missed. The
starts remain the best states of the phase.

Also on the record: run A's stage-0-to-run
accounting — stage 0: 5,420; run A: 179,398
(cumulative 184,818 at its close); run B:
119,332 (cumulative 304,150); anatomy: 29,117;
**total 333,267 of 400,000**; audits 0 of 200;
refined 0 of 25,000. The 45k acceptance reserve
was held unspent (no bank). No VM restart
interrupted this phase; every stage resumed
from the append-only spend file and the staged
banks as designed.

## The result

No state reached the SS4 banking criterion. The
full stall anatomy, the formulation-vs-system
separation, and the priced successors
(by-construction start (ii); the (7,8)/cluster-B
windows (iii)) are in p1033_verdict.md (S2).
Banks: 17 staged banks under results/banks/
with the append-only index.jsonl; run records
p1033_runA.json / p1033_runB.json; the anatomy
in p1033_anatomy.json. NO ledger append made.
