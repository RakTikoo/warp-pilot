# Phase 1045 — THE FULL-SPAN MOTION: MEMO

Charge: ledger entry 2114 (1044's L3), a
STAGE-0 KILL-TEST under the Intake-62
discipline, staged (stage B only on the gate's
pass). Registration: results/
p1045_registration.md. Machinery: 1044's window
form copied with phase paths and the 35,000 cap
(work/p1045_lib.py, p1045_engine.py,
p1045_windows.py); the gate machinery
generalised to the six-knot motion
(work/p1045_joint.py — the deciding functions
are 1044's verbatim: sig2_of, knot_z, scale_at,
probe_grads, correct_knot, the sweep core, the
exact-numerator Model; the pattern search is
generalised to 12 coordinates with the
registered filter injected; the model point set
covers intervals 29..34 per the registration);
the LP anatomy (work/p1045_diag.py); 1041's
margin-first LP via 1044's adaptation
(work/p1045_kill.py — never run, gate failed).

## Stage 0 — entry controls (779 screens)

(a) The 0.95x stall state (p1044_best_095.npz)
through this phase's sweep, engine at SREQ_L:
max interval sigma 0.5002041248239516 (exact);
top point r = 4.661093140805042, signed
numerator -7.201635794796518, live denominator
14.397393858619532 (both exact). (b) The repay
capacity at 0.95x on the bank's Z0:
0.1770329635243435 (exact; all five components
interior). (c) The sourced verify at SREQ_REP,
field-for-field: bad 18, eom_bad 15, scale_bad
FALSE, worst margin -327,571.5181075166 at
r = 4.698385094224999, max EOM ratio
1.0000000000000002, ratios {29: 0, 30: 0,
31: 1.0, 32: 1.0, 33: 1.0003656505538405,
34: 1.0, 35: 0}. ALL PASS.

## Stage A — the gate (12,839 screens)

Z*: the bank's Z with z[10] slaved at the six
motion knots — slaving jumps {30: 0, 31: 0,
32: 0, 33: 5.281152625560837e-07, 34: 0,
35: 0}; HELD33 = 5.083539811898248 (knot 33's
scale in Z* through the corrector's read);
levels {31: 2.9546047137719516, 32:
2.908417074155281, 33: HELD33, 34:
2.538282532639539}; dust caps {30:
2.4621969218459916e-06, 35:
2.705736903201525e-06}. Z*'s true record:
interval sigma 0.5002041248239516, max knot
EOM 2.465252306637953e-11, worst margin
-327,483.8891270985, bad 18, scale_bad FALSE.
Top-5: [30] 4.661093 (num -7.201635794796518,
den 14.397393858619532, 0.5002041248239516);
[33] 4.694196 (13.162846676320012,
26.316112975536804, 0.5001820249273159);
[30] 4.658296 (-5.70269477488792,
11.4026673627763, 0.5001193662374308);
[30] 4.655635 (-2.6977117701104265,
5.3948240269815715, 0.5000555637437183);
[33] 4.692267 (-17.86185036736454,
35.74480138990662, 0.4997048430211239).

ROUNDS (model floor / corrector resids at
31, 32, 33, 34 / true floor / extent):
R1 0.500204124879 (10,466 evals; restarts at
6.99e7 / 1.67e7) / -2e-12, -1.2e-11, -5.3e-11,
-1.4e-11 / 0.500204124824 / 0.02500.
R2 0.500204124879 (1,773) / -2e-12, +8.9e-10,
+2.2e-9, -5.9e-10 / 0.500204124824 / 0.02218.
R3 0.500204124879 (1,501) / as R2 /
0.500204124824 / 0.02218.
R4 0.500204124879 (1,484) / -2e-12, +8.9e-10,
+2.2e-9, +2.3e-11 / 0.500204124824 / 0.02218.
The model objective never improved on the
start value in any round; the accepted moves
were tie-break-only (the 1e-9 mean-square
term), the reference converged after round 1,
and rounds 2-4 are near-replicates (R2/R3
corrector residuals agree digit-for-digit).
The true floor is digit-identical at every
incumbent (full precision in p1045_stageA
.json). The drifted incumbents read n_bad 19
(worst margin -327,484.25) against the start's
18 — one margin point spent by the tie-break
drift; margins are not a gate row and no
incumbent was banked; disclosed here. The
frontier is the single extent-0 entry;
p1045_best_fullspan.npz banks Z* itself as
the best state.

THE UNFILTERED DIAGNOSTIC (from Z*, no filter,
no corrector): model floor 0.500204124880422
(9,601 evals, 75 sweeps), true floor
0.5002041248239516, extent 0.02443 from Z*.
Its top-5: [30] 4.661093 (-7.201635794796518,
14.397393858619532, 0.5002041248239516);
[30] 4.658296 (-5.70269477488792,
11.4026673627763, 0.5001193662374308);
[30] 4.655635 (-2.6977117701104265,
5.3948240269815715, 0.5000555637437183);
[34] 4.697444 (-16.290479882177276,
69.38715008997075, 0.23477661009357279);
[31] 4.669597 (8.158143487949928,
34.94232708331351, 0.23347453272068416).
Every non-[30] point fell to <= 0.2348 while
[30]'s triple is digit-identical to Z*'s. The
released outcome's rows: scale ratios {31:
0.9999999999994509, 32: 1.0000426493575325,
33: 1.0001788411801584, 34: 1.0000487626989476,
35: 146.8765184600772} — knot 35's scale
1.9870460810559546e-4 against its cap
2.705736903201525e-06 (scale_bad TRUE in the
released outcome, by design of the release;
recorded in p1045_unfiltered.npz, not banked
as a candidate).

## The LP anatomy (500 screens; p1045_diag.py)

Central-FD gradients (closed form) of the 18
interval numerators wrt the 12 motion
coordinates at Z*; LP: minimise t s.t.
|num_j + g_j.dv| <= t.den_j (den at Z*'s live
values), |dv| <= rho. All-points floors:
rho 0.01 -> 0.41018782574338386; rho 0.05 ->
0.05030621400884184; rho 0.25 ->
1.6024137181491472e-05. Interval [30] only,
knots 30/31's coordinates: rho 0.01 ->
0.3107579685561177; rho 0.05 -> 0.0; rho 0.25
-> 0.0. All points, knots 30/31 only: rho
0.05 and 0.25 -> 0.500182024927316 (interval
[33]'s point, untouched by those coordinates).
Tracked point (r = 4.661093140805042, num
-7.201635794796518) gradient by coordinate:
k30_z8 +22795.37601368853, k30_z9
+79.4504383665462, k31_z8 -22780.972742163733,
k31_z9 +254.65126956891737, all others 0.0
(the point's numerator depends only on its
bracketing knots, as it must). Numerator
gradient norms across the 18 points run
1.6e2-4.9e2 at the midpoint-offset points and
3.1e4-2.6e5 at the irrational-offset points —
the numerators are steep in the motion
coordinates nearly everywhere; the plateau is
an equalisation phenomenon, and the LP's
floors are first-order statements inside a
small validity radius (both disclosures on
the verdict's face). The diag's 500 screens
are its one true sweep of Z*; the LP itself
is algebra on the closed form.

## Stage B — NOT RUN

The gate failed; per the staged charge the
margin LP spent 0. p1045_kill.py stands ready
if a future start ever passes this gate.
1037's margin trade remains untested — stated
plainly: the LP's premise (a jointly sourced
AND interval-clean start) has now failed on
five distinct anatomies in this window
(1041's degeneracy, 1042's interval joining,
1043's corner, 1044's ratio plateau, 1045's
move-set stall at the plateau), each narrower
than the last, and the trade question is
exactly as open as it was, for want of the
start.

## Incidents

None. No amendment was needed; no run crashed;
no deciding read was repeated. Two record
notes stand on the face above (the drifted
incumbents' n_bad 19; rounds 2-4 as
near-replicates of round 1) and one design
disclosure (the unfiltered outcome's released
dust row at knot 35).

## Spend

Stage 0: 779. Stage A: 12,839 (Z* sweep,
4 rounds of probes/searches/correctors/
sweeps, the unfiltered diagnostic). LP
anatomy: 500. Stage B: 0. Total on the
append-only file 14,118 / 35,000 screens,
0 audits, 0 refined — inside the hard cap;
mirrors at sweep granularity, the guard
reading the cumulative file inside the loop
and before the sweep it guards, throughout
(stage-B reserve unspent, as the discipline
intends).

## Deliverables

p1045_registration.md · p1045_stage0.json ·
p1045_stageA.json · p1045_frontier.json ·
p1045_diag.json · p1045_best_fullspan.npz ·
p1045_unfiltered.npz · p1045_spend.jsonl ·
p1045_verdict.md · this memo. No ledger
append made.
