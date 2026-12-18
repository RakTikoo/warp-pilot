# Phase 1074 — THE BRANCH POINT — memo

VERDICT: P2. The branch structure is DECIDED and named:
NEITHER a fold nor an exchange — the followed branch
crosses the jets-0 branch point ALONE, at uniform step
scale, and neither the ascent sheet nor the reflection
sheet meets it inside the window. The branch-exchange
1071 measured is confined to the min-margin function's
attaining branch (the cusp), exactly the registered
NEITHER outcome. The second branch carries nothing
better on true reads. One finding rides along, on the
FOLLOWED branch's far side: the t = −0.3 state true-reads
at 0 undefined legs with floor_proper −0.00481 — the
best proper floor at 0 undefined legs in the ZONE-G
record — but floor_D_finite −1.49e-07 regresses against
the bank, so it is a TRADE, not a beat, and is not banked
as a replacement.

## Entry controls (all reproduction class)

- EC-1: jets-0 singularity reproduced exactly —
  sigma_min = 0.0 (exact), rank 9/12, zero columns
  [0, 1, 2], row counts match 1071 (187 = 10 + 105 + 72,
  6 gradient-unavailable exclusions).
- EC-2: the ray sigma_min profile at 1071's 14 t values,
  diff 0.0 at every value (same code path, cmp_read).
- EC-3: 1065's banked true read at X_1065 reproduced
  digit-exact (floor_proper −1.1818589409791715,
  floor_D_finite −9.016580530224403e-09, 0 undefined
  legs; 183 refined).
- EC-4: PASS — every foreign spend file byte-identical
  before and after the phase (md5-checked at close).
- V-A: the (y, t) assembly algebra verified exactly
  (orthonormality 1.1e-16, t(X_1065) = 1.0389131923666963
  reproduced).

## Incidents (on the face)

- I-1074-1: the registered pose — the branch as the KKT
  curve of Phi = 1/2||R||^2 — was misconceived for this
  system, and the phase's own calibration proves it
  (results/p1074_calibration.json). The fixed-t corrector
  at t = 1 failed from both registered seeds (defects
  0.211 / 4.01e-04 against the 1e-06 bar; the first
  wandered 2.5 x ||X_BEST||; its endpoints were not
  persisted — the pre-amendment record is preserved as
  p1074_continuation_preamend.json). The banked states
  are NOT stationary points of Phi: delta(X_BEST) = 1.631,
  delta(X_1065) = 1.693, cost 3.30e16 / 3.63e16 — they
  are lex-best TRF trial states of a hinged residual whose
  point-row scalings (s_pt down to 1e-08 at the gap) make
  Phi's stationary curve a different curve from the
  branch the banked states live on. Amendment A1
  (registered after the calibration, BEFORE any deciding
  read) re-posed the branch in the lineage's own terms:
  the branch state at t is the lex-best state a fixed-t
  TRF corrector on R visits from a warm start — the
  procedure that produced the banked states. The deciding
  reads and caps were untouched.
- I-1074-2: track B's X_TERM seed is unreachable by the
  registered corrector — X_TERM's hyperplane coordinates
  are ||y|| ~ 1e4 against the |y| <= 50 bounds (the sheet
  lives at ||x|| ~ O(1) normalised, the branch at ~1e-04);
  scipy refused the seed after 47 charged screens. A
  coordinate-scale fact, not evidence about that sheet.
  Amendment A1's registered fallback ran instead: the
  reflection seed S1 at track A's smallest positive t.

## The continuation in order (Amendment A1 form)

Corrector: fixed-t TRF on R in hyperplane coordinates,
analytic Jacobian, max_nfev 10, lex-best of history.
Spend per state ~480 screens. Surrogate summaries below
(f64/AD assembly); true reads are the deciding reads,
further down.

TRACK A DESCENT (seeded at X_BEST, warm-started down):
  t=+1.00  undef 0   floor_fin −0.020282  floor_D −1.42e-06
  t=+0.70  undef 10  floor_fin −2.44e-09  floor_D −2.44e-09
  t=+0.45  undef 10  floor_fin −8.83e-07  floor_D −8.83e-07
  t=+0.25  undef 0   floor_fin −0.010890  floor_D −3.93e-08
  t=+0.10  undef 6   floor_fin −0.005318  floor_D −2.19e-08
  t=−0.10  undef 10  floor_fin −1.58e-06  floor_D −1.58e-06
  t=−0.30  undef 0   floor_fin −0.004805  floor_D −1.49e-07
  t=−0.50  undef 6   floor_fin −0.000392  floor_D −2.77e-08
All states sit at ||x|| ~ 1.3–1.7e-04, ~1.4e-04 off
their ray points. Step distances between consecutive
states: 9.38e-05, 8.38e-05, 1.27e-04, 2.64e-05, 4.01e-05,
6.66e-05, 5.22e-05 — one scale throughout.

TRACK A ASCENT (from the −0.5 state, the fold check):
  t=−0.10  undef 0  floor_fin −0.022526
  t=+0.25  undef 0  floor_fin −0.043162
  t=+0.70  undef 8  floor_fin −0.029123
Ascent states do NOT match descent states at common t
(distances 1.02e-04 / 1.13e-04 / 1.38e-04 against the
0.05·||X_BEST|| = 3.05e-06 match bar): the ascent follows
a different corrector sheet. It shows no jump either.

TRACK B' — THE REFLECTION SHEET (fallback, I-1074-2):
  t=+0.10  undef 0  floor_fin −0.006689
           (distance to track A at t=0.1: 2.99e-04 —
           distinct, ~4,900x the distinctness bar)
  t=−0.10  undef 8  floor_fin −0.000171

## The structure decision (registered criteria, applied)

- TURN (fold): requires a jump on the descent plus
  hysteresis recovery. NO defined jump exists on either
  sweep — every step sits at the sweep's own scale (the
  only criterion exceedances are the first steps, where
  the 10x-median bar has no prior steps to calibrate
  against; reported on the record's face, not counted,
  and the first descent step is unremarkable per unit
  Delta-t). The descent crossed t = 0 and reached
  t = −0.5 without a jump or a failure: a fold on the
  followed branch would have forced one or the other.
  TURN excluded.
- EXCHANGE: requires the tracks to MEET inside
  |t| <= 0.15 below both bars (0.02 x separation =
  5.97e-06, and 0.05·||X_BEST|| = 3.05e-06). Measured
  window distances: 2.99e-04 (t = +0.1), 2.74e-04
  (t = −0.1) — 45–98x OUTSIDE the bars, far outside the
  registered factor-3 grey band. EXCHANGE excluded.
- NEITHER stands: two further sheets (ascent, reflection)
  exist on both sides of the branch point, but no sheet
  meets or folds with the followed branch in the swept
  range. What exchanges at jets-0 is only the min-margin
  function's attaining branch — 1071's cusp (arms in
  exact 2:1 ratio, both negative) — a property of the
  margin function's branch structure, not of the
  construction's solution branch. Strength: decided at
  the resolution of the lineage's corrector sheets
  (lex-best-of-short-TRF states); the deciding reads
  below are true reads and do not depend on that
  resolution.

## True reads (that_mp987; the deciding reads)

Bank (1065): 0 undefined, floor_proper
−1.1818589409791715, floor_D_finite −9.016580530224403e-09.

  R1  desc t=+0.45   undef 10  proper −inf
                     D −8.83e-07            no
  R2  desc t=+0.10   undef 6   proper −inf
                     D −2.19e-08            no
  R3  desc t=−0.50   undef 6   proper −inf
                     D −2.77e-08            no
  R4  B'   t=−0.10   undef 8   proper −inf
                     D −6.95e-08            no
      (the second branch's best by surrogate — it
      carries nothing: 8 undefined legs, −inf proper)
  R5  desc t=−0.30   undef 0   proper −0.004805295558645248
                     D −1.4935087263584642e-07
                     n_certified 0          TRADE

R5 in full: the state is on the FOLLOWED branch's far
side (t = −0.3, the sigma-reversed side of the branch
point), reached by walking the branch through jets-0.
Its proper floor beats the bank's by 1.177 (about 246x
closer to zero) and is the best floor_proper at
0 undefined legs yet true-read at ZONE-G; its D floor
regresses ~16.6x against the bank's. Per the registered
bank test that is a TRADE, not a clean beat; per the
pure-Pareto banking discipline (1067) it does NOT
displace 1065's bank. It is exported as a record under
results/p1074_spec_ZONE-G_branch.json. Its surrogate and
true floors agree to ~1.5e-10 — at this state the
surrogate was faithful. Nothing here is certified: the
D floor is still negative, n_certified = 0.

## Spend

10,468 / 12,000 screens; 1,098 / 1,500 refined. Within
caps. Split: stage 0 714/183; pre-amendment start
attempts 2,474/0; calibration 238/0; descent 4,282/0;
ascent 1,571/0; X_TERM seed refusal 47/0; reflection
sheet 1,142/0; true reads 0/915.

## What this closes, and what it prices

CLOSED by this phase: the fold and exchange forms of
the gap line's branch question. The jets-0 singularity
is a branch point of the MARGIN FUNCTION (the cusp),
not of the construction's solution branch; the branch
passes through it smoothly at corrector resolution, and
the neighbouring sheets neither merge with it nor cross
it inside the window. Under P2 the gap line's remaining
genera stay the joint pose (1073, running) and the
continuous carrier.

PRICED, NOT CHARGED (for the parent): the far-side
state R5 is the closest joint approach in the record —
both floors within reach of zero at one state
(proper −0.0048, D −1.49e-07, 0 undefined). A stage-0
construction seeded AT R5's state, holding the proper
floor while lifting the D leg (the flatness-pose /
joint-pose machinery aimed at the far-side address),
prices at the 1065/1069 scale: ~8,000–12,000 screens +
~1,200 refined. Whether it displaces the joint pose or
runs after it is the parent's call.
