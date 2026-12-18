# Phase 1061 memo — THE CLASSIFICATION GAP AT THE GAP

Charge: ledger entry 2131. Stage-0 kill-test under the
Intake-62 discipline. Registration:
`p1061_registration.md` + Amendment A1 (registered after
stage 1's P1/P2, before any stage-2 spend).
Spend: on file 49 screens / 1,269 refined; RECONSTRUCTED
true totals 2,856 screens / 1,269 refined (incident
I-1061-2) against caps 12,000 screens / 2,000 refined —
within caps in substance.

## Entry controls (stage 0) — ALL PASS

EC-A production maxima at diff 0.0. EC-B true read at
jets-0 reproduces the baseline exactly (floor_proper
-inf, 10 undefined m-legs, floor_D_finite
-1.139584316949514e-21, floor_m_finite None). EC-C true
read at x_best reproduces 1056's banked best state
exactly (4 undefined legs, floor_D_finite
-4.854131058357666e-10, floor_m_finite
-0.7271690664541441). EC-D the surrogate certificate at
x_best reads 0 undefined legs (floor -1.1263840063491073)
— the disagreement EC-C/EC-D counts is the phase's
subject. Banked: `p1061_stage0.json`.

## Stage 1 — the gap, measured

The divergent set at t = 1 is SEVEN points, all at
r = 2.66 (the row's outer sample edge):
th in {7pi/20, 2pi/5, 9pi/20, pi/2, 11pi/20, 3pi/5,
13pi/20} — the r = 2.66 sample points of the four
equatorial cells. Along the ray x(t) = t*x_best, per
point (bisection brackets <= 0.002 in t; the record is
`p1061_gap.json`, full reads `p1061_stage1.json`):

- The MP classification is a WINDOW: Type-I exactly on
  (t_mp_lo, t_mp_hi), with t_mp_lo = 4.883e-04 (all
  seven points) and t_mp_hi = 0.6045 (pi/2) to 0.9048
  (the edge points), symmetric about pi/2. The mp flag
  agrees with the D3n_mp sign at EVERY paired read
  (209 paired reads in P1/P2/P4 plus all bisection
  records; 0 violations): in the deciding route,
  Type-I <=> D3n > 0 at these points.
- The F64 FLAG flips at t_f64_lo = 1.953e-05 (all
  seven) and NEVER flips back on [0, 2] — while its own
  D3n recrosses zero at t_d3n_f64_hi = 0.6045..1.0781,
  just past the mp edge. THE SURROGATE'S FLAG IS NOT
  ITS OWN DISCRIMINANT CRITERION: at hairline
  |D3n| <~ 1e-10 the flag and the criterion part ways,
  and the flag is the wrong one against the deciding
  route. This is the precise mechanism of 1056's
  "the surrogate cannot see its own decidability
  boundary".
- The disagreement band containing the banked state is
  [t_mp_hi, >= 2.0]: measured extent >= 1.095..1.396
  direction units = 0.608..0.775 physical sigma-j2
  units (t*x_best's sigma-j2 = 0.5553267710636608) —
  wider than the whole jets-0 -> banked-state distance.
  A second, small disagreement sliver sits at the lower
  edge: [1.953e-05, 4.883e-04] (the flag flips 25x
  before the mp window opens).
- The routes do NOT disagree about the tensor: D3n
  agrees everywhere to E_D3n = max |D3n_f64 - D3n_mp|
  = 3.0348747023616457e-11 over the 209 paired reads
  (attained at (2.66, 7pi/20), t = 2.0: -7.359e-11 vs
  -1.039e-10; the disagreement grows with |D3n|,
  ~30-40% relative at the largest values, ~1e-12
  absolute near the crossings).
- mm*(p) = mm_f64(p, t_mp_hi(p)) in [-0.1110, -0.0883]
  (pi/2: -0.08831765535897271): the f64 margin level at
  the window's binding edge.
- Neighbourhood (P4): the offsets (r +/- 0.0025,
  th +/- pi/40) at t = 1 and t = t_mp_hi are in
  `p1061_stage1.json`; the pattern is the centre
  points' own (the r = 2.66 edge carries the
  divergence; the r-offsets toward the row interior
  read with the window open at t_mp_hi).

Stage-2 target (Amendment A1): T_D3n = 10 * E_D3n
= 3.0348747023616457e-10 on D3n_f64 at the seven points.

## Stage 2 — the solve with room: it cannot hold

Pose (registration S5 as re-posed by A1): 1056's
ZoneProblem rows verbatim (R1 cell-leg hinges, R2'
point-margin rows, R3 no-trade guards) + one hinge row
per divergent point, r = min(0, (D3n_pt - T_D3n)/T_D3n),
Jacobian from the AD chain (d3nd; FD nowhere). One
start at x_best, TRF, max_nfev 60 (58 evals used,
status 3 / xtol). Veering points counted per eval:
177 of 183 at the start, 25..177 along the trajectory.

Trajectory anatomy. The start's surrogate cost is
3.30e16, dominated by the inherited R2' scaling
(s_pt = F = 1e-8 at baseline-undefined points: a
defined point with margin -0.146 contributes
~1e14 to the cost; a point that goes UNDEFINED
contributes the sentinel's 0.5). The least-squares
landscape therefore pays ~14 orders of magnitude for
flipping points undefined over holding them defined —
and TRF took the payment: from eval 1 onward every
evaluated state reads 8..10 undefined legs ON THE
SURROGATE ITSELF, and the run thrashed in a flat basin
(cost ~2.2e7, evals 13..57 near-identical). The D3n
target rows (residuals O(1)) sit 7+ orders below the
landscape's dominant terms and cannot steer against
them.

The targets ARE reachable at the points in isolation:
evals 7 and 8 satisfy all seven (surrogate D3n
+3.9e-10..+8.4e-10 >= T_D3n, min excess +1.96e-10) —
but only in states whose surrogate certificate reads
10 undefined legs. No evaluated state satisfied the
targets with the surrogate's undefined count at 0.

TRUE READS (that_mp987) dispose, three candidates:
- best_lex = the start state x_best itself: 4
  undefined legs, floor_D_finite
  -4.854131058357666e-10, floor_m_finite
  -0.7271690664541441 — 1056's banked record,
  re-confirmed digit-exact.
- terminal: 10 undefined legs, floor_D_finite
  -5.7976541329398124e-09, floor_m_finite None.
- best_target (eval 7): 10 undefined legs,
  floor_D_finite -1.2850269188226062e-09,
  floor_m_finite None.
Every non-start candidate REGRESSES on the true read
(10 undefined vs the start's 4; D floors worse). No
state is banked; floor_proper is finite nowhere.

The gap's size vs the attainable margins, stated
plainly: along the ray, D3n at the divergent points
peaks at ~+4e-12 — the room target 3.03e-10 is ~75x
beyond the ray. Off-ray the target is attainable at
the seven points, but the motion that buys it spends
the zone's other points' margins wholesale (eval 7's
jets move dm/dS to ~5e-5 normalised, a different
corner of the box), and the m-legs collapse with
them. Classification-with-room at the equatorial
points and defined m-legs across the row are, for
this solve system, a trade — and the system's own
scaling makes the wrong side of the trade downhill.

## Incidents

- I-1061-1: the first stage-1 P3 attempt was
  SIGTERM'd at ~24 min; its in-memory fine grid was
  lost (P1/P2 were banked and not re-run). Repaired
  by the Amendment-A1 resume: light builders,
  per-point checkpoints, flip-neighbourhood grids.
  No deciding read was lost; the measurement content
  is unchanged.
- I-1061-2 (bookkeeping): p1056_ad.zone_point_duals
  hard-points the lineage tracker's SPEND_PATH at
  phase1056's spend file, so stage 2's 59 AD
  evaluations (59 x 4,758 = 280,722 f64 points =
  2,807 screens) were charged to phase1056's file, not
  this phase's. The in-solve ceiling guard, reading
  this phase's file, was blind to that stream. The
  reconstructed phase totals (2,856 screens /
  1,269 refined) are within both caps with wide
  margin; the correction is mirrored on the spend
  log's face. Phase1056's file carries the +2,807;
  it is documented here, not silently repaired.

## Successor, priced and NOT run

A re-posed solve — the definedness rows carried as
hard constraints (or a lexicographic two-stage form:
first restore surrogate-defined legs with margins
inside the agreement window, then D3n room), with
the sentinel cliff removed — is a new registration,
priced at ~one stage-2-scale run by this phase's
rates (~3,000 screens + ~600 refined). Not charged
here. Nothing in this phase changes 982's standing
or Gate-69's refusal.
