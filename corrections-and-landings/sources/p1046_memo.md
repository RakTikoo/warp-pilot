# Phase 1046 — THE LP-GUIDED JOINT MOTION: MEMO

Charge: ledger entry 2115 (1045's S4), a
STAGE-0 KILL-TEST under the Intake-62 discipline,
STAGED: stage B (the margin LP) spends only on
stage A's gate pass. Registration:
results/p1046_registration.md. Machinery: 1045's
window form copied with phase paths and the
30,000 cap (work/p1046_lib.py, p1046_engine.py,
p1046_windows.py, p1046_joint.py — the deciding
functions are 1045's verbatim); the LP assembly
(work/p1046_lp.py — 1045 diag's exact-numerator
assembly, with the motion form's registered
guards); the motion driver (work/
p1046_motion.py); 1041's margin-first LP via
1045's adaptation (work/p1046_kill.py); the
sector anatomy (work/p1046_sector.py, pure
algebra on the saved assembly).

## Stage 0 — entry controls (734 screens)

(a) Z* from p1045_best_fullspan.npz, true sweep
at SREQ_L: interval floor 0.5002041248239516
(exact); top point = tracked point
r = 4.661093140805042, numerator
-7.201635794796518, live denominator
14.397393858619532 (both exact); Z* rebuilt
from 1044's banked stall state by the z[10]
slaving at max abs diff 0.0; HELD33 recomputed
through scale_at = 5.083539811898248 (exact).
(b) The LP anatomy through this phase's own LP
assembly in its pure form, digit-exact:
0.41018782574338386 (rho = 0.01),
0.05030621400884184 (rho = 0.05),
1.6024137181491472e-05 (rho = 0.25).
(c) The sourced verify at SREQ_REP,
field-for-field: bad 18, eom_bad 15, scale_bad
FALSE, worst margin -327,571.5181075166 at
r = 4.698385094224999, max EOM ratio
1.0000000000000002, ratios {29: 0, 30: 0,
31: 1.0, 32: 1.0, 33: 1.0003656505538405,
34: 1.0, 35: 0}. ALL PASS.

## Stage A — the LP-guided joint motion
(2,336 screens)

Z*'s start record: interval sigma
0.5002041248239516, max knot EOM
2.465252306637953e-11, worst margin
-327,483.8891270985, bad 18, scale_bad FALSE.

ITERATION 1 (rho = 0.25, first trial): the LP
(frozen denominators at Z*'s live values, the
dust rows and the jet-bound box as registered)
proposes floor 0.00024189392144227447 with
dv_max 0.06100956778688786 — a step well inside
the trust radius, concentrated where the
anatomy said it must be. The corrector restores
all four scale rows (residuals: 31: -2.78e-10,
32: -5.0e-12, 33: -1.47e-10, 34: -3.7e-11; all
ok). THE TRUE SWEEP READS 0.001139519082926831
— ACCEPTED, a 439x improvement on the plateau.
The true floor lands 4.7x above the LP's
frozen-denominator floor: the denominators did
move under the step, but they did NOT fall in
proportion (1044's co-motion does not bite the
joint step — the step changes the sigma SHAPE
across interval [30] instead of reducing the
span's sigma content; extent 0.05084). Knot
EOM 2.465252306637953e-11, scale_bad FALSE,
dust scales 6.38e-12 (knot 30) / 1.352e-6
(knot 35, cap 2.706e-6).

ITERATION 2 (rho = 0.25, first trial): the LP
at the new state proposes floor 0.0 with
dv_max 8.86494726652467e-05 — a small finishing
step. Corrector residuals <= 2.3e-10 at all
four knots. THE TRUE SWEEP READS
3.660843208375362e-06 — ACCEPTED. GATE CHECK:
interval E_sigma <= 1e-3 at every interval
point (max 3.66e-6, 273x under bar); max knot
EOM 2.465252306637953e-11 <= 1e-3; scale ratios
at 31/32/34 in the verify band, knot 33 within
2e-3 x HELD33, scale_bad FALSE; the corrector
at tolerance at all four held knots. GATE
PASS. The state is banked as
p1046_window_joint.npz / p1046_window_sourced
.npz. Its full window_verify record (all
sectors, margins included): n_bad 22, eom_bad
15, scale_bad FALSE, worst margin
-327,485.04480332066 at r = 4.698385094224999,
max EOM ratio 1.0000000000000002. The 15
eom_bad points are the interval E_phi rows —
NOT gate rows under the lineage's registered
gate read (interval E_sigma + knot-point EOM +
scales, 1043-1045 form, unchanged by this
charge); they are stage B's posed problem, and
they are named here so "jointly-clean" is never
read past the gate's own definition. The
motion record (per iteration: rho, LP floor,
corrector residuals, true floor, accept) is
p1046_motion.json; the frontier is the three
points (0.500204 at extent 0; 0.00113952 at
0.05084; 3.66084e-06 at 0.05089, gate).

Total stage A: two iterations, two trials, zero
rejections, zero trust-radius shrinkages. The
plateau that four pattern-search rounds, the
unfiltered search, and five anatomies could not
move fell to two LP-guided joint steps — 1045's
diagnosis (a move-set stall at an equalised
triple, not a representation floor) is
confirmed by construction.

## Stage B — the margin LP (5,991 screens)

From the banked jointly-clean state (1041's
machinery in 1045's adaptation; knot 33 posed
at HELD33 per the carried registered
adaptation). The start's normalised record:
nu = 1000.0000000000002, carried entirely by
nu_eom (the interval phi rows at ratio
1.0000000000000002); nu_scale 2.23e-08 (the
start sits ON its scale rows, to the
corrector's tolerance); nu_dust 5.49e-06;
worst hinge margin -327,485.04480332066; all
25 span points Type-I. Assembly: e0_maxabs
1.0000000000000002; the scale rows read
{31: 2.954604713768251, 32: 2.908417074122478,
33: 5.083539812125255, 34: 2.538282532659749}
against targets within 3.3e-11.

THE LP IS INFEASIBLE AT THE START IN EVERY
REGISTERED SENSE: the equality-scale LP
(status 2), the band fallback (status 2), and
the whole frontier grid — eps to 1e-1 in the
equality sense, delta to 5e-2 in the band sense
— every cell status 2. No step was ever posed;
with t free the margin rows cannot
infeasibilise an LP, so the failure is entirely
in the hard rows, and the registered
shadow-price verification could not run (an
infeasible LP has no duals — disclosed, as in
1041).

THE DECOMPOSITION (the kill machinery's, at
rho = 0.5 and at full bounds): EOM-ONLY
FEASIBLE (status 0 at both); SCALES-ONLY
FEASIBLE (status 0 at both; per-knot needs
~1e-10, gradients healthy ||g|| = 2.17 / 2.11 /
10.73 / 1.98 at knots 31/32/33/34 — no trace of
1041's degeneracy at this start); JOINT
INFEASIBLE (status 2 at both).

THE SECTOR ANATOMY (pure algebra on the saved
assembly, p1046_sector.json) NAMES THE ROW
SET: {E_phi rows} + {scales} INFEASIBLE at
rho = 0.5 and at full bounds; {E_psi} +
{scales} feasible; {E_sigma} + {scales}
feasible. Dropping any SINGLE scale row (31,
32, 33 or 34) leaves the joint system
infeasible — the binder is the phi sector
against the scale system as a whole, not one
row. The joint system stays infeasible even
with the EOM band relaxed to eps = 0.3 (300x
bar) at both box sizes. At the start the phi
sector reads max |e0| = 1.0000000000000002 at
r = 4.6843685899 (interval [32]) with 15 of 25
points over bar; psi reads max 0.5003314118677373
at r = 4.655635469344279, 15 over bar; sigma
reads max 3.660843208375362e-06, 0 over bar
(stage A's work). All 15 over-bar phi points
are interval points (the knot-point phi rows
sit at 2.47e-11 under the gate's knot read).

So the margin LP's premise has now failed on a
SIXTH distinct anatomy — and the first one
measured from a genuinely jointly-clean start:
the gate's clean set (interval sigma, knot EOM,
scales) and the LP's hard set (all-sector EOM,
scales) differ exactly by the interval phi/psi
rows, and within those, phi alone binds against
the scales at linear order. 1037's margin trade
remains neither confirmed nor refuted: it is
reachable only from a start that is jointly
clean in ALL sectors, which no phase has yet
banked. What this phase's stage B establishes
is at linear order from this start (the LP's
first linearisation) — by 1041's own lesson,
linear-order infeasibility of a hard system
from a basin is a statement about the
formulation from that basin, not a proof that
no full-bar window state exists; the phi rows
are jointly feasible with the scales released
(EOM-only, status 0), and their finite-motion
behaviour is unmeasured here.

THE SUCCESSOR THE ANATOMY PRICES (stated, not
run): the LP-guided joint motion of stage A,
posed on the interval phi rows (and psi, which
is jointly feasible but 500x over bar) with the
same corrector/trust-radius/true-sweep
discipline — a motion whose gate is the
all-sector interval read — to bank an
all-sector-clean start; the margin LP then
runs from it unchanged. Stage A's machinery
transfers directly (the numerators of the phi
sector are the same Hermite chain's other
component; the LP assembly is sector-generic).

## Incidents

None. No run crashed, no deciding read was
repeated, no amendment was needed. Two
disclosures stand on the face above: the
shadow-price verification could not run (an
infeasible LP has no duals), and the gate's
"jointly-clean" is the registered gate read —
the banked state carries interval phi/psi over
bar, named in stage A's record and decided as
stage B's anatomy.

## Spend

Stage 0: 734. Stage A: 2,336 (the start sweep,
2 iterations x (dust probes + corrector + one
true sweep)). Stage B: 5,991 (the start reads,
one assembly at the 2,035 lineage charge plus
its counter reads, the LP + frontier algebra,
the decomposition). Sector anatomy: 0 (pure
algebra on the saved assembly). Total on the
append-only file 9,061 / 30,000 screens,
0 audits, 0 refined — inside the hard cap; the
guard read the cumulative file inside the
iteration loop and before every sweep,
throughout.

## Deliverables

p1046_registration.md · p1046_stage0.json ·
p1046_motion.json (the per-iteration motion
record) · p1046_stageA.json ·
p1046_best_motion.npz · p1046_window_joint.npz
· p1046_window_sourced.npz (the banked
jointly-clean state) · p1046_kill.json ·
p1046_kill_partial.json ·
p1046_assembly_joint.npz · p1046_sector.json ·
p1046_spend.jsonl · p1046_verdict.md · this
memo. No ledger append made.
