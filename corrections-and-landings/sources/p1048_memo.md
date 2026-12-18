# Phase 1048 — THE BY-CONSTRUCTION PHI SOLVE: MEMO

Charged at ledger entry 2117 (1047's H3), a
STAGE-0 KILL-TEST under the Intake-62
discipline, STAGED (stage B spends only on a
stage-A joint pass). Registration:
p1048_registration.md (+ Amendment A1).

## Entry controls — ALL PASS (1,000 screens)

(a) 1046's banked state through this phase's
sweep47, field-for-field: interval E_sigma
3.660843208375362e-06; max knot ratio
2.465252306637953e-11; scale_bad FALSE;
interval E_phi 1.0000000000000002; interval
E_psi 0.5003314118677373; worst hinge margin
-327,485.04480332066. (b)(i) The phi rows'
exact linearity through this phase's own
assembly (p1048_phi.build_M): M against the
sweep's true numerators at all 25 window
points, G1 max violation 1.41e-08; FD of
1047's closed-form numerators against M's
columns, max reldiff 2.68e-07. (b)(ii) The
reachable-range floor at rho = 1.0 through
this phase's floor_lp: 0.6666561281796562
(interval rows) / 0.6666567193089711
(interval + knot rows; the second equals
1047's D1 eom_only_rho1.0 through 1047's own
solve_lp_all to all digits) — WITH THE
DISCLOSED DEVIATION of Amendment A1: 1047's
banked 0.6666257855034406 is unreproduced to
its last digits (|delta| <= 3.1e-5 against
both clean senses; provenance an unrecorded
variant in 1047's I-1047-1 throwaway
diagnostics), and the value 0.6666077503992456
first taken for the interval-only sense is
diagnosed as 1047's sector-run artefact —
its den substitution (den = 1.0 at an exactly-
zero numerator) loosens that row by exactly
10^4 (verified: the sector LP's optimum reads
true ratio 6666.077503992455 = 10^4 x its t).
(c) THE NULL-SPACE CERTIFICATE: rank(M) = 20;
singular values end (1.00017, 0.08530,
3.2e-11); |M v| = 5.1e-11 for the unit null
vector; the min-norm point on the line is
in-box with max |M x| = 4.0e-10. The
construction system M x = 0 (18 interval rows
+ 7 knot rows, 21 phi jets at knots 29..35)
is CONSISTENT, with a one-dimensional
solution line — the span's on-equation phi
profile sampled at the knots (per-knot jets
near-constant: phi0 -0.3649..-0.3687, phi1
-0.0605..-0.0644, phi2 -0.0652..-0.0648).

## Stage A — the construction

THE POSE: the banked state's phi jets at
knots 29..35 replaced by the null line's,
x = t . v. CONSTRUCTION VALUES, stated as
such: at knots 31-34 the phi jets move from
their banked box-edge values (phi0 = 3.0 /
-2.960273 / 1.807578 / 2.738895) to the
on-equation profile's (~+0.0008 at t*); every
posed value stays inside the lineage jet
bounds — no bound was widened. Sigma, psi,
chi are not posed.

THE T-RULE (registered): the dust (non-held)
knots' violation factor grows QUADRATICALLY
in t (0.080 / 0.321 / 0.722 / 1.284 / 2.889 /
5.136 / 11.557 at t_LS x 0.25..3.0 — the
SET-norm scale's quadratic response, 1047's
dust lesson in the phi sector); the held
knots' pre-corrector load is 0.9627 at EVERY
t (t-independent — see the anatomy). t* =
t_LS x 0.25 = -0.0021201881710807995
(violation 0.080, the grid minimiser).

THE CORRECTOR (verbatim, up to 3 passes):
knot 33 RESTORED on pass 0 (final resid
1.3e-11); knots 31/32/34 FAILED all passes,
stalling at resids -2.3466 / -2.3017 /
-1.9109 (passes 1-2 move the resid by
< 0.005 — a reachable-limit fixed point, not
slow convergence).

THE DECIDING READ (one true sweep, live
denominators, on the corrected posed state):
interval E_phi 3.9226807970262207e-11 — AT
BAR BY SEVEN ORDERS; max knot ratio
8.268390662985281e-12 (banked-or-better);
interval E_psi 0.5003314118677373 (EXACTLY
banked — untouched, as the decoupling
promises); interval E_sigma
0.9967618196964089 (WRECKED — banked
3.660843208375362e-06); scale_bad TRUE
(held scales 0.6083 / 0.6068 / 0.6274 against
levels 2.9546 / 2.9084 / 2.5383; knot 33 at
5.083539811910946 vs HELD33, exact; dust
knots at 0.146-0.161 of their SREQ — inside
their caps, the t-rule's doing); worst hinge
margin -26,243.53797858032 at
r = 4.697444362855157 (12.5x BETTER than
banked); n_bad 24, all_typeI TRUE. THE JOINT
PASS FAILS on three clauses: sigma
banked-or-better, scale_bad, corrector/
held-tolerance. Stage B never ran (0 spent,
as staged). 1037's margin trade remains
untested.

## The coupling anatomy (p1048_diag.py)

D1 — THE PRE-CORRECTOR SWEEP (the posed
state at t*, before the corrector): phi
3.275854666246456e-11 (the construction's
own read — phi is at bar before any
correction, and the corrector cannot touch
it; its post-corrector 3.9e-11 differs only
through denominators). Sigma floor
0.01088694313582018 pre-corrector: THE POSE
ALONE COSTS SIGMA A FACTOR ~2,973, THROUGH
THE DENOMINATOR — the pose does not touch a
single sigma jet, so every interval sigma
numerator is the banked one; what fell is
the floored denominator den = max(sc_sig,
1e-4 (1 + scale_pt)): the interval points'
scales were carried by the phi sector's
stress-energy and collapse with it. THE
CORRECTOR THEN COSTS A FURTHER ~91x
(0.0109 -> 0.9968): hunting the held scales
through z[8], z[9], it breaks the banked
interval sigma cancellation (worst points
in intervals 33/34) — 1047's sigma-spending
mechanism, this time through the corrector.
Pre-corrector worst margin -4,329.09 (the
pose improves margins 75x; the corrector's
scale hunt gives back 6x of it).

D2 — THE CARRYING SHARES (the SET diagonal
parts at the held knots, banked -> posed):
knot 31: scale 2.9546 = xi 2.8634 (97%) +
chi 0.1247 + minscalar 0.0180; posed, xi ->
1.95e-07 and the scale is 0.1133. Knot 32:
xi 2.8129 (97%) of 2.9084; posed scale
0.1084. Knot 34: xi 2.3977 (94%) of 2.5383;
posed scale 0.1683. Knot 33: xi 3.1480 (62%)
+ chi 1.9842 (39%) of 5.0835; posed scale
1.9842 (chi alone). THE BANKED SCALE LEVELS
WERE PHI-SOURCED: an on-equation phi in this
span is nearly stress-free (T_xi ~ 2e-07),
so posing box_p = A deletes the content the
1042 scale rows were sourced from. THE
CORRECTOR's REPLACEMENT CAPACITY: at knot
33 chi grows 1.9842 -> 5.0835 and covers the
deficit EXACTLY; at knots 31/32/34 chi
saturates at 0.4499 / 0.4495 / 0.4494 and
sigma adds ~0.1786 — a combined ~0.61-0.63
against the needed 2.95 / 2.91 / 2.54. The
corrector's stall is a carrying-capacity
fact about the chi/sigma sectors at those
knots, measured part by part.

THE STATEMENT AT ITS EXACT STRENGTH: (1)
The phi obstruction of 1046/1047 is SOLVED,
by construction, exactly: box_p = A holds at
all 25 window points (algebraic residual
4.0e-10; true-sweep interval floor
3.9e-11), with psi untouched, knot rows
improved, dust knots in their caps and
margins 12.5x better than banked. (2) In
this window, {phi on-equation} and {scales
at the 1042 levels} are JOINTLY
UNATTAINABLE from the banked chi/sigma
content: the levels were sourced from a phi
profile that was never on-equation, and the
sectors that remain cannot carry them at
knots 31/32/34 (they can at 33). The binder
is no longer a row system at all — it is
which sector's stress-energy the scale
levels were built on. (3) What this prices
for a successor (stated, not run): the
scale levels must be posed from the
on-equation construction's own carrying
content (attainability-posed targets, the
1039/1042 lesson applied to levels rather
than knots) — or carrying content must be
added in a sector that neither breaks the
phi rows nor spends sigma — before the
margin LP's premise (a jointly-clean start
at THESE levels) can be met. Whether the
margin trade binds at RE-POSED levels is a
different, cheaper question than the one
1041-1047 chased.

## Spend

5,560 / 25,000 screens on the append-only
file (stage 0: 1,000; stage A construction:
3,956; diagnostics: 604), 0 audits, 0
refined; stage B: 0. Incidents: none. The
Amendment A1 control diagnosis (the sector-
run denominator artefact) is on the
registration's face. No ledger append made.

## Deliverables

p1048_registration.md (+ Amendment A1) ·
p1048_stage0.json · p1048_construct.json ·
p1048_diag.json · p1048_constructed.npz
(the posed + corrected state — NOT banked
as a window; the joint pass failed) ·
p1048_spend.jsonl · this memo ·
p1048_verdict.md.
