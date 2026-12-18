# Phase 1064 — DEFINEDNESS AS HARD CONSTRAINTS: memo

Charged at ledger entry 2134 as the re-pose 1061 priced
(~3,000 screens + ~600 refined): re-run the ZONE-G solve
from 1056's banked x_best with the seven equatorial
points' definedness carried as HARD constraints (D3n
sign — the deciding criterion per 1061 — never the f64
flag), the sentinel pricing repaired, the room target
D3n >= T_D3n = 3.0348747023616457e-10 posed as residuals
above the hard floor, 1056's certificate residuals and
1053's no-trade guards as before, analytic Jacobian
throughout, true reads (that_mp987) deciding.

SPEND: 2,764 / 6,000 screens, 746 / 1,200 refined.
Foreign spend files (1056, 1061) byte-identical before
and after every stage (EC-E, md5-verified).

## Entry controls (stage 0 — all reproduced exactly)

EC-A production maxima diff 0.0. EC-B jets-0 true read:
10 undefined legs, floor_D_finite
-1.139584316949514e-21, floor_m_finite None. EC-C
x_best true read: 4 undefined legs, floor_D_finite
-4.854131058357666e-10, floor_m_finite
-0.7271690664541441, floor_proper -inf. EC-D surrogate
at x_best: 0 undefined legs. EC-E the I-1061-2 tracker
repair verified (p1056_lib.SPEND_CUR rebound to this
phase's file at import; the foreign files never moved;
this phase's file advanced by exactly the EC charges).

## The audit (before the first solve evaluation)

ALGEBRAIC: the inherited system's inversion is
structural, not incidental — ALL 183 R2' point-row
scales sit at s_pt = F = 1e-8 (the jets-0 baseline is
degenerate: |mm0| < F at every point), and both R1 leg
scales are 1e-8, so any defined row prices at
0.5*(margin/1e-8)^2 against the undefined sentinel's
0.5. The repaired pricing (registration S4: undefined
-> residual -K_CLIP = -100; defined rows clipped below
at -100) makes every row's defined cost <= 0.5*K^2 =
its undefined cost, by construction.

NUMERIC (8 audit states, both systems assembled from
the same AD vals): the inherited system shows an
inversion at EVERY state (worst defined-row cost up to
6.34e15 at x_best vs the sentinel's 0.5; x_best's
inherited total cost 3.296852714647775e16, exactly
1061's stage-2 start cost). The repaired system: ZERO
property violations at all 8 states. 1061's evals 2, 4,
7, 8 and its terminal state all satisfy the seven hard
constraints on the surrogate (evals 7/8 meet the room
targets too) — while carrying 44–162 undefined rows:
the constraints alone were always attainable; the joint
demand is the question.

GEOMETRY at x_best: 5 of 7 constraints violated
(D3n from -1.96e-11 to +1.57e-12); constraint Jacobian
row norms 0.27–0.56 (healthy); the linearised system
J_c d >= -c(x_best) is FEASIBLE within |d|_inf <= 0.05
(HiGHS LP; the corner step predicts min D3n +0.018).
The constraint set is locally consistent at the start.

## The solve (trust-constr, 41 evaluations)

Eval 0 = x_best (repaired cost 965,009; 0 undefined
legs; min constraint -1.959e-11). The barrier's first
feasibility step (|dx|_inf = 0.71) landed at eval 1
with D3n = +1.029..+1.073 at the seven points —
constraints satisfied with ~9 orders of room, targets
exceeded — at the price of all 10 m-legs undefined
(103/183 Type-I points). Eval 2 stepped to min D3n
+0.14001, surrogate floor_finite -0.115116. Evals 2–40
then FROZE: 39 distinct points, successive |dx|_inf
<= 3.5e-13, every recorded quantity identical; the
solver terminated on its evaluation limit (nit 100,
nfev 45). No evaluated state was a candidate (the
candidate discipline — constraints satisfied AND 0
undefined surrogate legs — was never met jointly).

## The anatomy (Amendment A1; row census + true reads)

ROW CENSUS at eval 1 and at the terminal state: ZERO
live rows in both. Every one of the 213 base rows is
undefined (R1-m: all 10 cells; R2': 80–82 rows),
clipped (R1-D 10, R2' 101–103, R3 10), and the target
rows are inactive (targets met). The repaired
objective's gradient is EXACTLY 0.0 at both states.
This is the mechanism, measured: (i) an undefined leg
is a flag event — under ANY pricing its row carries no
derivative, because the quantity does not exist there;
(ii) the clip that cures the sentinel inversion
flattens every row failing by more than K_CLIP = 100
scale units, and in the feasible region every defined
row fails by more than that (scales are 1e-8, margins
are ~0.1); (iii) the barrier's feasibility step left
the thin live band around x_best entirely. Between the
leg-defined shell (x_best: 0 undefined legs, finite D
floor -4.85e-10) and the seven-point-feasible region
there is no first-order path in this formulation.

TRUE READS of the two trial states (I-1056-3 — facts
about the states; no candidacy claimed):

- Terminal state (eval 40): zone — 10 undefined legs,
  floor_proper -inf, floor_D_finite
  -0.11511608336132698, floor_m_finite None. The seven
  points on the deciding route: ALL Type-I, D3n_mp
  +0.14001096880585237 .. +0.1447702053486507 (f64 read
  +0.14001..+0.14477 — the routes agree; the room
  target T_D3n is exceeded by a factor ~4.6e8).
- First feasible state (eval 1): zone — 10 undefined
  legs, floor_proper -inf, floor_D_finite
  -0.6425458222550142, floor_m_finite None. The seven
  points at mp: ALL Type-I, D3n_mp +1.0287243911944577
  .. +1.0734673435673376.

So the hard constraints did exactly what they were
posed to do, and the deciding route confirms it: at
the seven points, definedness is no longer traded —
it held, untraded, from the first feasible evaluation
to termination, with room ~8–9 orders beyond the
target. The kill question is nevertheless answered NO:
the price of that region is the zone's other legs —
all 10 m-legs undefined at every constraint-satisfying
state found — and the repaired objective is provably
blind there (gradient exactly zero), so the solve
cannot walk back. The gap between the two regimes is
not a pricing defect anymore; it is the landscape:
leg-definedness lives in a thin shell around the
start, seven-point room lives in a fat region away
from it, and a first-order method with the certificate
residuals as its only legs-signal cannot cross the
plateau between them.

## Incidents

I-1064-1 (solver invocation; attempt 1 preserved as
p1064_solve_attempt1.json): the solve script first
passed hess='bfgs' (string) to trust-constr, which
scipy 1.18 rejects — the registration's smoke test had
used the BFGS() instance form. The registered switch
rule fired on the error and SLSQP, after a single
evaluation at x_best, declared "Inequality constraints
incompatible" — against the audit LP's proof that the
linearised system is feasible at x_best within
|d|_inf <= 0.05; the plausible mechanism is SLSQP's QP
scaling (target-row gradients ~1e9 from the 1/T_D3N
scaling against constraint values ~1e-11). SLSQP's
verdict stands recorded and was not retried. The
primary solver was then run in its smoke-tested form
(BFGS() instance). Cost of attempt 1: 95 screens,
0 refined. No formulation quantity changed.

I-1064-2 (termination character): trust-constr's stop
("maximum number of function evaluations exceeded",
nit 100 / nfev 45) occurred while crawling at
|dx|_inf <= 3.5e-13 on an exactly flat objective —
a patience limit at a stationary point of the repaired
system, not convergence toward a certificate. The
terminal state is reported as a trial state throughout.

## What this decides and what it leaves

DECIDED: (1) The sentinel pathology is curable and
cured — the audit's no-inversion property holds by
construction and numerically at all 8 audit states,
and the hard-constraint form holds the seven points'
definedness on the DECIDING route (Type-I at mp with
D3n +0.14 at the terminal state). (2) The constraint
set at the seven points is consistent — three ways
(LP at x_best; 40 consecutive feasible evaluations;
mp confirmation). (3) The joint state (seven-point
room + zone legs defined) was not reached, and the
obstruction is now located precisely: gradient
blindness on the plateau (zero live rows), not
pricing and not constraint inconsistency.

NOT DECIDED: whether a joint state exists at all at
ZONE-G. A method that could cross the plateau would
need a legs-signal that exists where margins do not —
e.g. steering on D3n-like signed quantities for ALL
zone points (the m-leg analogue of the D3n device:
1056's A2 veering anatomy says the eigenvalue branches
themselves are the obstruction) or a homotopy that
never leaves the live band (feasibility restored in
small steps from inside the shell, priced in advance
at well above this phase's cap). Neither is charged
here; both are priced directions for the parent, not
runs of this phase.

Nothing here changes 982's standing or Gate-69's
refusal. No ledger append by this phase.
