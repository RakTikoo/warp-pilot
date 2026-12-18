# Phase 1054 — memo

THE FULL CONSTRUCTION: interval sigma
posed at construction in the cluster-B
window (knots 29..35), as one joint
system with phi on its null line, psi
at its unique zero, and 1051's posed
carrying content. Verdict: **V3** —
the joint system is inconsistent as
posed; the anatomy is the verdict
file's. This memo carries the record:
controls, the system, the attempts,
the deciding sweep, the incidents,
the spend.

## Entry controls (824 screens, all
pass — p1054_stage0.json)

(a) 1051's construction sweep
reproduced through sweep47 field-for-
field at diff 0.0 (interval E_sigma
0.9967585646309681, E_phi
3.9226807970262207e-11, E_psi 0.0,
knot rows 8.268390662985281e-12,
scale_bad FALSE, worst margin
−26179.642468988004, per-knot scales
exact). (b) The pass-0 level holds at
diff 0.0 (resids −6.9e-11 / −1.1e-10 /
−5.4e-10 / +5.6e-12). (c) 1052's
exchange pair at rel diff 0.0 (free
t* 0.2844360338003242, dv_max
0.2178347787211388; equality t*
0.9768969273399369, dv_max
0.003994702506928788). (d) The
closed-form interval numerators vs
the true sweep: max abs diff 5.82e-11
— the construction's sigma rows ARE
the true rows. (e) The bracket
identity exact; the analytic bracket
Jacobian vs central FD at rel err
2.62e-06. The GN Jacobian (analytic
numerators + FD scale rows) was
verified separately against FD:
max rel err 8.49e-08.

## The construction system
(p1054_construction.json)

Unknowns x = (z[8], z[9]) x knots
29..35 = 14; z[10] slaved by
sig2_of(k, s1) = −(A s1 + 2C s1²)/B
(the knotwise E_sigma identity — knot
E_sigma vanishes identically for any
sigma jets, so the construction's
sigma unknowns are exactly the
interval rows' unknowns). Rows: the
18 interval brackets B_t = A·sp1 +
B·sp2 + 2C·sp1² (sp the quintic-
Hermite interval values at the
registered interior points; the true
numerator is exp(−2 sp0)·B_t, control
(d)); the 4 held scale rows as TRUE
pointwise scales (never linearised);
the 3 dust rows as TRUE scales under
the exact penalty max(0, s/cap − 1)²
— the quadratic dust anatomy (1047/
1052) is carried exactly, by
construction of the residual. Levels
(1051's posed): {31: 0.5778957914760705,
32: 0.5764150385495745, 33:
4.8293628213153985, 34: 0.5898}; dust
caps (2x the SREQ dust values):
{29: 2.4138557767447943e-06, 30:
2.4621969218459916e-06, 35:
2.705736903201525e-06}. Provenance of
the substituted sectors: phi on
1048's null line, psi at 1050's
unique zero, chi/sigma content posed
per phase1051/results/
p1051_provenance.json.

Rank/nullity: slaved bracket Jacobian
at the construction state 18x14, rank
13, nullity 1 (sv 6.369e+05 …
3.341e-11); free-z[10] form 25x21,
rank 20, nullity 1 (sv … 4.086e-12) —
phi's exact numbers. At the bracket
point: rank 12 at rel tol 1e-8; the
exact null direction (5.6e-11) is the
constant-sigma line; one further
direction is very flat (1.381e-03).

## Stage A run 1 — the GN form
(Amendment A1; run log
/tmp/p1054_stageA.log)

Brackets-only anatomy: from the
construction seed, least_squares
converges exactly (cost 4.23e-25,
max |B| 4.63e-13, 194 evals) to the
constant profile (every knot at
(z[8], z[9]) = (−0.134632, 0)); from
1046's seed, exactly (cost 1.41e-40,
max |B| 1.31e-20, 5 evals) to the zero
profile. Both points' held residuals:
(−0.14294, −0.14309, ~0, −0.14472) —
the same scale content (the branch
invariance). The joint GN loop
(gate-unit residuals, analytic + FD
Jacobian, box-clipped LM): from the
S2 bracket point, iteration 1, no
step accepted (start ||r|| 0.4278;
candidate key (1, 1.475e-17,
0.14472)); from the construction
state, iteration 1, no step accepted
(||r|| 2.8799; key (1, 0.99676,
5.4e-10)); from the S1 bracket point,
the same (key (1, 4.09e-09, 0.14472));
from the linearised point S3, five
accepted steps from a wild start
(||r|| 1.08e+06) to ||r|| 912.6, then
no step accepted (key (3, 18.61,
0.09948)). No candidate met the
verify condition; no verify sweep
ran in run 1.

## Stage A run 2 — the homotopy form
(Amendment A2; p1054_homotopy.json)

Continuation in theta from the S2
bracket point, the scale targets
interpolating from the point's own
residuals to the levels. theta = 0
converged trivially (max numerator
ratio 1.475e-17). The theta = 0.25
step (least_squares, trf, analytic +
FD Jacobian, 30 evals) FAILED: the
returned point's max numerator ratio
0.7448756932806949 with max
|S − target| 0.034621846228847813 —
the scales moved ~0.001 of the
0.0358 asked while the brackets blew:
the solver slid back along the
manifold. That step cost 6,651 file
screens; the abort guard (7,900,
Amendment A2) fired on the flushed
total (11,175) and the ladder stopped
— recorded as a budget abort, not a
stall at the delta-theta floor; the
theta = 0.25 failure itself is the
path evidence.

## The linearised anatomy at the
bracket point (p1054_stageA.json)

Scale Jacobian rows (true scales,
FD): each held knot's gradient is a
single entry — its own z[9] at
+0.0360 / +0.0360 / +0.0359 (knots
31/32/34); knot 33: −0.0022 on its
z[8], +0.0226 on its z[9]. Along the
exact null (constant) direction the
repayment is (−1.5e-07, −1.5e-07,
+8.3e-04, −1.4e-07); the best
box-clipped linearised repayment
inside the null space is 0.000000
(floor 0.14472225105627098 = the
deficit); inside the null + flat pair,
0.001399 (floor 0.143323). The
deficit at 31/32/34 is the sigma
share of the levels (1051 D1's parts
at knot 31: chi 0.4350 / sigma 0.1775;
the manifold scale 0.43496 is the
chi-only content); knot 33's level is
chi-carried and its manifold scale
meets it (resid −1.40e-05).

## The deciding sweep
(p1054_stageA.json)

The constructed state (the S2 bracket
point's full jet state) on sweep47:
interval E_phi 3.9226807970262207e-11,
E_psi 0.0 exactly, E_sigma
1.3609840559804908e-17, max knot EOM
8.268390662985281e-12, eom_bad 0,
n_bad 16 (all margin points),
all_typeI TRUE, worst margin
−8549.610806167128, dust scales
{1.9372265940092626e-07,
1.9442814725536522e-07,
1.9796177424971477e-07} in caps,
scale_bad TRUE, held scales
{0.43495639238742134,
0.43332680064931095,
4.829348808934456, 0.44507773815716245},
joint_pass FALSE on exactly
{scale_bad_false, held_at_tolerance}.

## Incidents

I-1054-1 (accounting, owned): stage-A
design scouting ran in throwaway
processes whose p994 counter reads
were never mirrored (an estimated
11,600–17,000 screens, reconstructed
from read counts at the measured unit
costs: 9.2 screens per pointwise
read, 498 per sweep). Charged against
the cap at the conservative bound
17,000 under Amendment A1 (registered
before stage A ran); the phase
proceeded under a reduced file cap of
13,000. The scouting informed design
only; every deciding read was
re-taken inside the drivers under
the guard. Its design findings that
the drivers confirmed: the rank/
nullity numbers, the constant-branch
solution, the branch's scale
invariance (the 41-step walk), and
the raw-unit joint solve's weighting
artefact.

I-1054-2 (bookkeeping): run 1's final
JSON dump crashed on a numpy array in
a candidate record after the state
npz was banked and every deciding
read mirrored; no deciding read was
lost (run 1's numbers stand in its
log and are quoted above); the
homotopy driver re-derived the
anatomy points' records under the
guard, and the final records were
written by p1054_final.py with the
array stripped.

## Fallback and stage B

The chi-inside-the-LP fallback (stage
A2) did NOT run: its registered
iteration guard (no new iteration
past cumulative file 10,500) was
already passed when the stage-A
attempts ended (file 11,175 at the
homotopy abort; 11,873 final). The
genus remains untested, not killed.
Stage B (the margin LP) did not run:
no gate pass. Its machinery stands
copied under phase1054/work/stageB/
with TOTAL_HARD at the file cap,
ready for the successor charge.

## Deliverables

p1054_registration.md (with
Amendments A1, A2), p1054_stage0.json
+ states, p1054_stageA.json (the
linearised anatomy + the deciding
sweep), p1054_homotopy.json,
p1054_construction.json (the system
record), p1054_stageA_state.npz (the
constructed state, BANKED flag
False), p1054_spend.jsonl. Work
modules under phase1054/work/
(p1054_sigma.py: the construction
system; p1054_stage0.py; p1054_stageA
.py; p1054_stageA_homotopy.py;
p1054_final.py; the copied 1052
engine/joint/windows/LP modules;
stageB/: 1041's margin-LP machinery).
No ledger append (absolute).
