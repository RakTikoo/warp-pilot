# PHASE 1035 — THE SOURCED START — MEMO

Charge: ledger entry 2103 (1031's reopening
condition (ii), posed by 1033's S2).
Construct a start with the smoothed knots'
scales at the posed targets BY CONSTRUCTION,
then solve from inside the scale-feasible
set. Registered cap: 300,000 screens /
200 audits / 20,000 refined.
Verdict: **T3 — THE START CANNOT BE
CONSTRUCTED** (at the attained search
depth; see p1035_verdict.md for the graded
per-knot anatomy). Final spend: **286,480
screens, 0 audits, 0 refined** (95.5% of
cap) — of which **147,000 is disclosed
ESTIMATED reconciliation** for unmirrored
reads (I-1035-2/-4/-5); the counter-mirrored
spend is 139,480. The spend file is
append-only, mirrored after every stage;
the in-loop guard was active in the copied
1033 machinery throughout, and the two
reconciliation classes are the disclosed
exception (killed processes cannot mirror).

## SS1 — Entry controls (all PASS, exact)

p1035_stage0.json + p1035_ctrl_d.json
(spend 20,191 — identical to 1033's stage-0
+ a control-(d) anatomy reproduction):
(a) analytic global σ floor
5.88897819397971e-11, ratio
5.4569682106375694e-07 — exact;
(b) μ=0 E_σ 2.852859829089993e-08, ratio
5.102349029412972e-09 — exact;
(c) warm A: n_bad 33, worst
−183973.62616022385 at 4.298385094225001,
smoothed scales {5: 0.0, 7: 0.05797,
31: 0.0, 32: 0.12081, 34: 0.12080} — exact;
(d) 1033's A_it9 anatomy headline through
this phase's copied SS5 path (Problem
frozen at A_gn_t1, the banked A_it9 bank
copied in as a reference): correction norm
3681.839577423673, residual
2.0132586962233043, rhs 390,499.60535532015,
clipped residual 178,041,987.49 — all to
the banked digits.

## SS2 — The construction: method as run

The registered method (per-knot algebraic
sourcing via least_squares on the hinge
form) was replaced in stages, each
replacement measured and disclosed
(I-1035-1/-3/-4/-5). The method that
produced the deciding records:

1. **Attainability (scale alone).** A
   shared bank of 240 random jet vectors
   evaluated at knot 5 (the scale function
   is weakly radius-dependent across the
   five knots — the same jets read within
   ~0.03 at all five radii in the
   diagnostics), top candidates polished by
   projected GN ascent on jets 5..10.
   Attained maxima: 5.3775 (knots 5, 7 —
   12-iteration ascent), 5.376 (31, 32, 34).
   Separately, v2's deep 40-iteration
   ascent at knot 5 attained **6.5692**.
2. **Segment bisection** base → max point
   to scale == target (ran at 31/32/34,
   where the maximum clears the target).
3. **Coupled solve.** Damped min-norm GN:
   {scale, E_σ} jointly on jets 5..10
   (the σ sector carries both rows —
   measured: E_σ and the scale share jets
   5,6,7), then {E_φ, E_ψ} on jets 0..4,
   ≤ 3 rounds; success checked through
   point_read at the registered tolerances.
4. **Deciding polish.** One full
   least_squares run at knot 31 from the
   coupled stall point (residuals
   [(scale−s)/s, E_0/den0, E_1/den0,
   E_2/den0], den0 frozen A1-floored,
   max_nfev 60; 6,302 screens).

## The records

- Knots 31/32/34 (p1035_sourced_start.json,
  construct4b): coupled stalls at scale
  ratios 0.62388 / 0.62737 / 0.63082, E_σ
  live ratios 0.30262 / 0.30266 / 0.30271,
  E_φ ≤ 2.5e-11, E_ψ ≈ 0 — one compromise
  point across radii. Knot 31 polish
  (p1035_k31_polish.json): ratio 0.66314,
  E_σ 0.28434, E_φ 0.10988, E_ψ 1.46e-4 —
  not sourced.
- Knot 5 (construct v2 record): scale max
  6.5692 vs target 6.53762; coupled
  alternation attained ratio 0.53058,
  E_σ 0.78045, min margin −4.575.
- Knot 7: shallow record only (max
  5.3775 at 12 iterations vs target
  6.28460); the deep ascent was not run.
  UNDECIDED at depth (verdict, graded).
- The assembled "start" (Z_src) is the
  base state A unchanged (no knot was
  replaced): its verify is warm A's record
  (bad 33, eom_bad 31, scale_bad True,
  worst −183973.62616022385) and its
  per-set form is in p1035_sourced_start
  .json. It is banked as S_start for the
  record; it is NOT a sourced start and
  was not presented to the solver.

## SS3 / SS4 — not run, on the face

The solve from inside (SS3) did not run:
its premise — a start with C2 satisfied at
the smoothed knots — was not constructed.
The SS4 anatomy re-read did not run: there
is no solve stall to anatomise; the
construction stalls carry their own
per-knot anatomy (verdict). The acceptance
reserve was never touched (no bank).

## Spend anatomy (the honest table)

Counter-mirrored, by stage: stage 0 +
control (d) 20,191; construction v2
(knot 5 complete) 28,605; construction v3
(five shallow knots) 19,990; construction
v4 (bank + knot 5) 12,693; construction
v4b (bank + five knots + assembly) ~57,400;
knot-31 polish 6,302. Subtotal ≈ 145,200
(the file's mirrored total is 139,480
before the polish line; small differences
are the killed tails' mirrored fragments).
ESTIMATED reconciliation lines (booked
with notes on the spend file): 125,000
(the killed first least_squares attempt,
~764 s wall, plus all diagnostic probes —
the attainability/timing/sparsity runs,
~10.8k point reads at the lineage 11.6
screens/read), 13,000 (v2 killed during
knot 7), 3,000 (v3 killed in assembly),
6,000 (v4 killed during knot 7). Total
estimated: 147,000. **Final: 286,480 of
300,000.** The construction programme as
re-run cleanly (controls + v4b + polish)
costs ~85k; the remaining ~200k was the
price of the method replacements and the
killed attempts, and is reported as such.

## Incidents

**I-1035-1 (the registered solver form
replaced).** The SS2 least_squares hinge
form was measured impractical at knot 5:
150 nfev in 133 s reaching scale ratio
0.487, with the frozen-floor E rows'
Jacobian conditioning at ~1e4:1 against
the scale row (den0 = 1e-4 at the flat
knot). Replaced by the decoupled/coupled
GN forms (same equations, same success
criteria, deciding reads unchanged).

**I-1035-2 (killed attempt; unmirrored
spend).** The first construction process
was killed at ~13 min (no knot completed;
no mirror had fired — mirrors were per
completed knot in that script, a design
error against the in-loop rule). Its
reads, and all subsequent diagnostic
probes' reads, were booked as a disclosed
125,000-screen ESTIMATE line. Later
scripts mirror per knot/stage as
registered.

**I-1035-3 (v2's alternation failure —
the σ coupling).** v2's E-fix on jets 0..4
could not hold E_σ: E_σ and the scale
share jets 5,6,7 (measured in the FD
Jacobians), so the phases fought; knot 5
ended at ratio 0.531 / E_σ 0.780. v3/v4
solve {scale, E_σ} jointly on jets 5..10.

**I-1035-4 (ascent depth; two more killed
runs).** v3's cheap ascent (2 starts × 20)
found only 0.8–3.0 local maxima — the
scale landscape is rugged and the ascent
is start- and depth-sensitive (v2, 5
starts × 40: 6.5692 at knot 5; random
sampling: 5.73; v4b, bank + 12 iterations:
5.3775). All scale-max figures in this
record are LOWER bounds at their stated
depths; the verdict's knot-5 ceiling
figure is v2's deep record, and knot 7 is
graded undecided for exactly this reason.
v3 and v4 were killed mid-run when their
anatomy was already decided (v3: all five
knots shallow-failed; v4: the jets-0..4
substitution collapsed the scale,
I-1035-5); their unmirrored tails were
booked as estimates (3,000 / 6,000).

**I-1035-5 (the product coupling).** v4's
candidate preparation substituted the base
knot's jets 0..4 into the bank candidates
and the scale collapsed (5.11 → ≤0.71):
the scale's dependence on jets 0..4 is a
product coupling, invisible in the stall
point's first-order Jacobian (where it
read exactly 0) but decisive globally.
Candidates thereafter used as-is.

## The result

No sourced start; the solve from inside
never ran; no member; Gate-69 not posed.
The per-knot anatomy, the graded T3, and
the named reopening (an E_σ-exact
parametrised construction — 1028's closed
form E_σ = exp(−2σ0)·[A σ1 + B σ2 +
2C σ1²] used as a parametrisation of the
σ triple, so E_σ = 0 holds identically
while the scale is sourced in the
remaining freedom; priced at roughly one
construction programme of the v4b form,
~60k screens, plus the solve's ~120–180k)
are in p1035_verdict.md. Banks: S_start
(= base A, for the record) and the copied
reference bank A_it9 under results/banks/;
run records p1035_sourced_start.json,
p1035_k31_polish.json, p1035_stage0.json,
p1035_ctrl_d.json; logs construct*.log.
NO ledger append made.
