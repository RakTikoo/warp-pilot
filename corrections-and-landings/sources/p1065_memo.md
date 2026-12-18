# Phase 1065 memo — THE SIGNED SIGNAL

Charged at ledger entry 2135 as a stage-0 kill-test
under the Intake-62 discipline (cap 8,000 screens +
1,200 refined). Registration:
`p1065_registration.md` (with Amendment A1). Records:
`p1065_stage0.json` (entry controls),
`p1065_signal.json` (stage-0 verification + the
assessment block), `p1065_solve.json` (stage-1
trajectories and true reads), `p1065_spec_ZONE-G.json`
(the banked covering spec). Verdict: **S1** —
`p1065_verdict.md`.

## 1. What was asked

1064 left ZONE-G split: x_best's region carries 4
undefined legs; the region where the seven equatorial
points satisfy D3n_mp ~ +0.14 carries 10 undefined
legs elsewhere; and in 1064's formulation the two
regions are joined by no first-order path (zero live
rows of 213 at the feasible states; objective
gradient exactly 0.0 — an undefined leg has no
derivative under any pricing). 1061's measurement
supplied the candidate cure: the mp classification
flag tracks the sign of D3n at every paired read.
This phase verified that signed signal as a smooth
function of the covering jets at all 183 zone points
(stage 0), then posed the zone-wide solve on it from
both regions (stage 1). Kill question unchanged:
floor_proper FINITE at ZONE-G on a true read.

## 2. Entry controls (p1065_stage0.json)

- EC-A: 1056's production maxima reproduced through
  the inherited path, max diff 0.0 (sigma j2
  10557.95517146704; da j2 191339.43120727213; dm j2
  36937.139474468075; dS j2 4182.395574262968).
- EC-B: x_best's true read reproduced exactly:
  4 undefined legs, floor_D_finite
  -4.854131058357666e-10, floor_m_finite
  -0.7271690664541441, floor_proper -inf.
- EC-C: 1064's terminal state reproduced exactly:
  10 undefined legs, floor_D_finite
  -0.11511608336132698, floor_m_finite None; the
  seven points' D3n_mp =
  [0.14477020534859097, 0.14208125790013082,
  0.14051936063311382, 0.14001096880585237,
  0.14051936063308862, 0.14208125790011053,
  0.1447702053486507] — the banked range
  +0.14001096880585237...+0.1447702053486507.
- EC-D: E_D3n = 3.0348747023616457e-11 recomputed
  exactly from 1061's banked gap record;
  T_D3n = 3.0348747023616457e-10.
- EC-E: passes as amended (Amendment A1 / I-1065-1,
  §6). Substance verified directly: the phase1056,
  phase1061 and phase1064 spend files are
  byte-identical (md5) before and after the controls
  — and again at phase close — and this phase's file
  advanced by exactly the EC charges (373 refined =
  183 + 183 + 7).

## 3. Stage 0 — the signal verified (p1065_signal.json)

The signal is identified exactly: D3n, 962's
normalised cubic discriminant of the adapted block,
the object `zone_point_duals` returns (with its exact
AD jet-gradient) at every touched point — defined by
the chain at points whose margin leg is undefined
(0.0 only at an exactly-vacuum point, s = 0; -1.0 at
a singular chain state; neither occurs in this zone).

Registered states span both regions and the segment:
jets-0, x_best, 1064's first-feasible state, 1064's
terminal state, segment t = 0.25/0.5/0.75 (plus the
profile t = 0.1...0.9).

- V1 finiteness: D3n finite at all 183 points at all
  7 registered states, the 8 further segment states
  and all 18 FD perturbation states; no state
  singular.
- V2 vacuum census: 0 vac points at every registered
  state. The signal has no convention-flat points in
  this zone.
- V3 f64 sign agreement: 0 disagreements at jets-0,
  x_f1, x_term and the segment states. At x_best,
  11 disagreements, all with |D3n| <=
  1.959470957425683e-11 <= E_D3n — the f64
  flag-vs-criterion hairline split of 1061; the mp
  route sides with the criterion there (V4).
- V4 mp sign agreement: at x_best, all 183 points
  read: 0 sign violations outside the hairline band;
  0 mp-tracking violations (sign(D3n_mp) = typeI at
  all 183); max |D3n_f64 - D3n_mp| =
  3.836173040684233e-12; mp Type-I at 168/183 points,
  and the 15 non-Type-I points are exactly those with
  D3n_mp <= 0, all hairline (|D3n_mp| <= 1.96e-11).
  At x_term (97 paired reads): 0 violations of either
  kind; max |diff| 9.76294617510698e-07 (Q2).
- V5 smoothness (FD vs the exact AD gradient): at
  x_term the registered standard is met in full —
  100% of live points within relative 1e-3 in all
  three probed directions, and at the 82
  margin-undefined points the max relative difference
  is <= 2.1e-4: the gradient is verified exactly
  where the margin does not exist. At x_best, FD
  along sigma-j2 agrees (max rel 4.7e-4 at the seven);
  along the segment direction and dm-j0 it does not
  reach the standard at eps 1e-6/1e-7, with the max
  absolute difference shrinking ~eps^2 per decade
  (3.24 -> 0.0385; 0.909 -> 0.0150) — FD truncation
  under extreme curvature at a hairline state, not a
  wrong gradient (Q1). Gradient norms at the seven
  points: 0.27...0.56 at x_best; ~2.15e3 at x_term.
- V6 segment profile: min D3n(t) falls monotonically
  from -1.959e-11 (t = 0) to -9.780e-03 (t = 1);
  points below 0 rise 11 -> 82. The straight segment
  does NOT connect the regions on the signal; it
  descends into the valley immediately. No jump
  anywhere on the profile: the signal is continuous
  across the inter-region space.

Stage-0 verdict: PASS, qualified Q1 (FD cannot verify
the AD gradient at x_best in the stiff directions;
the same machinery verifies exactly at x_term and at
generic states per 1056's V-AD-2, and exact residual
evaluations arbitrated every solver step) and Q2
(the route discrepancy is state-dependent; the room
target certifies the mp sign only where the local
discrepancy is smaller — all stage-1 claims were
therefore decided by true reads, as charged). A
further measured fact: max |D3n| at jets-0 is
1.27e-22, so the registered signal weights degenerate
to w_k = T_D3n for all 183 points — at the baseline
the whole zone's signal sits fifteen orders below the
room target.

## 4. Stage 1 — the zone-wide solve (p1065_solve.json)

Formulation as registered: 183 unclipped signal hinge
rows min(0, (D3n_k - T_D3n)/T_D3n) with analytic
Jacobians, plus 1064's repaired certificate assembly
(213 rows) as guards; TRF, bounds [-1, 1]^12,
x_scale 1.0, tolerances 1e-12, 40 evaluations per
start; the cap guard read the cumulative spend file
before every evaluation. Conditional start C did not
run: its registered trigger (an interior segment
point maximising min D3n) does not exist on the
monotone profile of V6.

Start A (x_best), 37 evaluations, ftol stop. The
combined objective is dominated in value by the
certificate rows (~9.65e5 vs signal ~91), and the
walk mostly wandered the hairline band (several
states with min D3n ~ -3.1e-13 and 8 undefined
surrogate legs — worse than the start on the legs).
But at evaluation 8 it visited the state that
matters: min D3n = +9.701671509576424e-15, all 183
points D3n > 0 (141 still below T_D3n), 0 undefined
surrogate legs, surrogate floor_D_finite
-9.009294265402512e-09, at ~3e-05 normalised distance
from x_best (largest components: sigma-j2
5.53e-05 vs x_best's 5.26e-05; dm-j1 6.80e-06).

Start B (1064 terminal), 40 evaluations, budget stop
(status max_nfev; the walk was still at the
frontier). A clean climb: min D3n -9.78e-03 ->
-7.65e-04 (eval 1) -> a shelf at ~-3.8e-06 (evals
~16-32, 40 points below 0, 6-8 undefined legs) ->
the endgame cascade (evals 33-39): below-0 count
30 -> 14 -> 8 -> 4 -> 0, undefined legs 6 -> 4 -> 2
-> 0, min D3n -2.62e-06 -> -4.56e-07 -> -3.18e-08 ->
-2.12e-08 -> +3.0226190997605744e-10 at evaluation
38 (argmin point 174; 2 points below T_D3n), holding
+2.9965e-10 at evaluation 39. The terminal region's
state moved far (dm block -0.0104/-0.0921/-0.0147;
sigma-j1 -0.0215): a different part of jet space
from both starts.

Candidate accounting: strictly, 0 candidates — no
evaluated state reached min D3n >= T_D3n on the AD
chain (B's best missed by 1.2e-12, 0.4%). Per the
registration, true reads then disposed on the
best-of-start states, in order.

True reads (that_mp987, deciding):

- best of A: n_undefined_cell_legs 0;
  floor_proper -1.1818589409791715 (FINITE);
  floor_D_finite -9.016580530224403e-09;
  floor_m_finite -1.1818589409791715; n_certified 0.
  BANKED (p1065_spec_ZONE-G.json).
- best of B: n_undefined_cell_legs 0;
  floor_proper -339.81074040848137 (FINITE);
  floor_D_finite -0.004689331215048087;
  floor_m_finite -339.81074040848137; n_certified 0.

## 5. Reading of the result

The plateau anatomy of 1064 is explained and cured
at once: the solver was blind because the
classification enters the certificate only through
defined/undefined legs, which carry no derivative.
D3n — the signed quantity underneath the
classification — is defined, smooth and
sign-faithful at every zone point, including every
point whose leg is undefined, and its gradient is
large exactly where the fight is (norms ~2.2e3 at
the seven points in the terminal region). Posed as
the objective, it reconnects the landscape: from the
terminal region the solver walked seven orders of
magnitude in min D3n and out of the valley the
straight segment falls into; from x_best a small
step closed the classification at all 183 points.

What S1 does not say: no cell is certified
(n_certified = 0). At the banked state the D floor
is -9.02e-09 against F = 1e-08 — finite, and within
a factor 0.90 of F in magnitude, but negative: the
variation bound still exceeds the hairline sampled
D3n margins. The proper floor is m-set at -1.18.
ZONE-G's remaining problem is now of the ordinary
genus — margin depth on defined legs — the same
genus as everywhere else on the member; the special
decidability obstruction at the gap addresses is
gone. The natural successor (not this phase's
charge): margin fattening at ZONE-G from the banked
state, with the signal rows retained in the pose so
the classification cannot silently re-close, and
the D floor driven from -9.02e-09 through F.

## 6. Incidents

- I-1065-1 (registration check defect): EC-E's
  registered pass condition included "own totals
  screens >= 1", copied from 1064's EC-E, whose
  control set contained a charged f64 surrogate read.
  This phase's EC-A..EC-D contain no f64-charged
  operation (true reads charge refined only), so
  screens correctly read 0 and the sub-condition
  failed while EC-E's substance — foreign files
  byte-identical, own file advanced by exactly the
  EC charges — held completely. Corrected by
  Amendment A1 to the registration; the charged
  control reads were not re-run (a re-run would
  double-charge 373 refined against identical
  values). EC-A..EC-D reproduced exactly, so the
  comparison was never voided.
- I-1065-2 (crashed first run): the signal script's
  first run charged one problem-build evaluation
  (4,758 f64 points, ~48 screens) and then died on a
  theta-key ulp mismatch when locating the seven
  points (pi-multiple thetas vs cell-geometry thetas
  differ in the last ulp). Fixed with 1064's
  rounded-key (12-decimal) matching; the re-run's
  results are the record. No deciding read affected;
  the orphaned charge is inside the reported totals.

## 7. Spend

| stage | screens | refined |
|---|---|---|
| entry controls | 0 | 373 |
| stage-0 signal (incl. I-1065-2) | 1,571 | 280 |
| stage-1 solve + true reads | 3,711 | 366 |
| **total** | **5,282 / 8,000** | **1,019 / 1,200** |

Foreign spend files (1056/1061/1064) byte-identical
at phase close (md5 f7a50513cf4948d87d13e23c0d612d74 /
056d496afb0e4a2862ee75f94ea007f2 /
933c2fb21e2c850b40b463222cc12650). No ledger append
was made by this phase. Nothing here changes 982's
standing or Gate-69's refusal.
