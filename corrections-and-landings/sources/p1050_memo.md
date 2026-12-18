# Phase 1050 — THE LEVELS RE-POSED FROM THE
CLEAN CONSTRUCTION: MEMO

Charged at ledger entry 2119 (1048's P3), a
STAGE-0 KILL-TEST under the Intake-62
discipline, STAGED (stage B spends only on a
stage-A joint pass). Registration:
p1050_registration.md (+ Amendment A1).

## Entry controls — ALL PASS (4,753 screens)

(a) 1046's banked state through this phase's
sweep47, field-for-field: interval E_sigma
3.660843208375362e-06; max knot ratio
2.465252306637953e-11; scale_bad FALSE;
interval E_phi 1.0000000000000002; interval
E_psi 0.5003314118677373; worst hinge margin
-327,485.04480332066. (b) 1048's construction
reproduced through this phase's paths: the
t-rule scan selects t* = -0.0021201881710807995
(t_LS = -0.008480752684323198, the x0.25 grid
point); the posed phi jets match
p1048_construct.json's to <= 1e-12; the
corrector against the OLD levels reproduces
1048's resids (-2.346293354323456 /
-2.3016644019978343 / +1.269739868803299e-11 /
-1.9108705890507016 at knots 31/32/33/34,
knot 33 ok); THE CORRECTED STATE IS
BIT-IDENTICAL TO 1048's BANKED CONSTRUCTED
STATE (max abs diff 0.0), and its resweep
reproduces 1048's deciding sweep
field-for-field (E_phi 3.9226807970262207e-11,
knot 8.268390662985281e-12, E_psi
0.5003314118677373, E_sigma 0.9967618196964089,
scale_bad TRUE, worst margin
-26,243.53797858032, held scales 0.6083113594484953
/ 0.6067526721574469 / 5.083539811910946 /
0.6274119435888371 — the attained reads).
(c) The carrying shares (1048's D2 form):
banked xi shares 0.9691428251823867 /
0.96714223465883 / 0.9446032501868599 /
0.6192541942771848 at knots 31/32/34/33
(97/97/94/62%); the posed scales
0.1133351487455723 / 0.10843821549109478 /
1.9842004720423319 / 0.16828993622106872 with
xi norms ~2e-7. (d) The psi certificate:
M_psi (25x14 over knots 29..35) built two
independent ways agrees EXACTLY (diff 0.0);
rank 14, nullity 0, smallest singular value
1.00098; M_psi at the banked jets max
|num| = 162.66659549581013. THE PSI SYSTEM's
UNIQUE EXACT SOLUTION IS x = 0.
Incident I-1050-2 / Amendment A1: the first
stage-0 attempt passed (a) and (b) and
stopped at the mispriced 3,000 sub-guard
before (c) at cumulative 4,181 (the verbatim
corrector costs 837 screens per stalled
knot, not the ~120/pass estimate); the
sub-budget was re-registered at 6,000 total
and (c)/(d) ran under a completion driver.
Stage-0 total 4,753.

## The levels (provenance)

Attained (clean, stage-0-verified): {31:
0.6083113594484953, 32: 0.6067526721574469,
33: 5.083539811910946, 34: 0.6274119435888371}.
Registered rule L_k = 0.95 x attained_k:
{31: 0.5778957914760705, 32:
0.5764150385495745, 33: 4.8293628213153985,
34: 0.5960413464093952}; headroom 0.03042 /
0.03034 / 0.25418 / 0.03137. SREQ_R = SREQ_L
with the held knots at the re-posed levels
(p1050_levels.json carries the full record).
Every scale read below is against SREQ_R;
nothing is quoted against the old 1042
levels as targets.

## Stage A — what held, what refused

THE POSES: phi on 1048's null line at t*
(asserted against the stage-0 record to
1e-12); psi posed at its unique exact
solution, Z[k, 3:5] = 0 at knots 29..35
(the banked psi jets removed were nonzero
only at 31/32/34). Scales after both poses,
pre-corrector: {31: 0.12466445238498806, 32:
0.11461674841672631, 33: 1.9842004720423319,
34: 0.19166114866139336} (dust knots at
~1.94e-07, inside caps).

THE CORRECTOR AT THE RE-POSED LEVELS
(verbatim, 3 fresh passes per knot): knot
33 restored EXACTLY (pass 0, resid
2.97e-11; final scale 4.829362821345117,
ratio 1.0000000000061537). KNOTS 31/32/34
FAILED ALL PASSES, stalling at resids
-0.2595 / -0.1873 / -0.2793 — scales
0.31837610841515007 / 0.38908849942222656 /
0.31674825803849926 against levels 0.5779 /
0.5764 / 0.5960. The passes' increments
decay geometrically (knot 31: +0.153,
+0.033, +0.008) — a fixed point of the
iteration, not slow convergence.

THE INTERIM/DECIDING SWEEP (identical; the
motion changed nothing): interval E_phi
3.275854666246456e-11 (AT BAR, seven orders
under); interval E_psi 0.0 EXACTLY (AT
BAR — the construction's own read); max
knot ratio 8.268390662985281e-12 (AT BAR);
dust knots inside caps; worst hinge margin
-8,760.525380623418 at r = 4.697444362855157
(37x better than banked; margins are
carried, not gated, in stage A). FAILED
CLAUSES: interval E_sigma 0.8907097771895355;
scale_bad TRUE (held ratios 0.5509 / 0.6750
/ 0.5314 at 31/32/34); held knots not at
tolerance. THE JOINT PASS FAILS.

THE SIGMA MOTION (step 5): one iteration,
four trials — THE LP PROPOSED CLEANLY at
every trial (floors 0.2114 / 0.2206 / 0.2252
/ 0.2858 at rho = 0.25 / 0.125 / 0.0625 /
0.03125) AND EVERY TRIAL WAS
CORRECTOR-REJECTED: after each LP step the
corrector returned to the same stall resids
(-0.2595 / -0.165..-0.181 / -0.2788 at
31/32/34; knot 33 exact throughout). The
motion never took a deciding sweep. The
sigma rows were never the binder in stage
A — the corrector was.

## The anatomy (p1050_diag.py — diagnostic,
not a deciding read)

D1 — THE PARTS AT THE STALL. At knots
31/32/34 the stalled state's content is
chi-only: chi part norms 0.31838 / 0.37010 /
0.31674 (against 1048's corrected 0.44991 /
0.44954 / 0.44941 — chi's saturation), sigma
part norms 3.5e-05 / 0.02939 / 0.00047
(against 0.17863 / 0.17852 / 0.17838),
minscalar 0.0 by the pose, xi ~2e-7. THE
SCALE AT THE STALL IS THE CHI PART ALONE:
the corrector grew chi partway and never
engaged the sigma channel (z[8], z[9]) whose
growth supplied the second half of 1048's
fixed point.

D2 — NOT THE PSI POSE. The corrector from
the phi-posed state WITHOUT the psi pose,
targeting the same re-posed levels, stalls
at 0.307667710298927 / 0.4854516305188452 /
0.29293606219712526 — also below every
level. The psi pose is acquitted: the stall
belongs to the corrector's path at these
targets, with or without psi.

D3(i) — THE STALL IS A FIXED POINT OF THE
ITERATION FROM THE POSED START. Targeting
the ATTAINED values themselves (0.6083 /
0.6274) from the psi-posed state, the
corrector stalls at 0.3183730804778829 /
0.31693719498148654 — the stage-A fixed
point to ~2e-4. From a cold start the
verbatim corrector cannot re-reach even
the fixed point it itself banked in 1048:
1048's hunt ran at resids ~-2.84 (toward
the old levels 2.95/2.91/2.54), and its
min-norm steps were proportionally large,
driving chi to saturation and forcing the
sigma channel open; at the re-posed
levels' resids (~-0.45) the same iteration
creeps and fixes at chi-only ~0.32-0.39.
THE ATTAINED READ IS A PROPERTY OF THE
PATH THAT ATTAINED IT, NOT OF THE STATE
ALONE — and a level posed at 0.95x of a
path-dependent fixed point is not thereby
holdable by the same corrector from a cold
start.

D3(ii) — THE CONTENT IS SUFFICIENT; ONE
KNOT's LEVEL IS NOT. With the chi/sigma
content already grown (the stage-0 fixed
point's jets) and psi zeroed, the scales
read 0.5952332378675121 / 0.5947995501127497
at knots 31/34 BEFORE any corrector motion:
knot 31's re-posed level is then held
EXACTLY by the corrector (pass 0, resid
-6.9e-11). Knot 34 sits at 0.59480 —
0.00124 BELOW L34 = 0.5960413464093952 —
and the corrector cannot close the gap in
3 passes (total motion +3.8e-07): with psi
zeroed, the grown chi/sigma content caps at
34 at ~0.5948, because psi's minscalar part
(norm 0.04418293316166808 at 34, the
largest of the held knots) was load-bearing
at the margin of 1048's attained read
there. So at knot 34 the level is not
merely unheld by the cold-start corrector;
it is (along the grown-content genus)
0.00124 above the psi-clean carrying cap.

## The statement at its exact strength

(1) The fully-clean window EXISTS as a
field configuration and is banked as a
state (p1050_stageA_state.npz — NOT banked
as a window; the joint pass failed): phi at
3.3e-11, psi at exactly 0.0, knot rows at
8.3e-12, dust in caps, margins 37x better
than banked. Every EOM row of every sector
is at bar except the interval sigma rows.
(2) The scale rows at knots 31/32/34
cannot be held at the re-posed levels by
the verbatim corrector from the posed
state: its cold-start fixed point
(0.29-0.49 across the diagnostic variants;
0.318 / 0.389 / 0.317 on the registered
run) sits below the levels at all three
knots, and every LP-guided motion trial
dies on the same corrector. The levels'
provenance is the flaw: they were posed
from an attained read that is a property
of 1048's large-resid hunt path, not of
the clean state. (3) Knot 33's level IS
held exactly (chi covers it, as in 1048).
(4) Knot 34's level is additionally
0.00124 above the psi-clean grown-content
cap — psi's small stress-energy share was
load-bearing at that margin. (5) 1037's
margin trade remains untested: its
premise has now failed on a NINTH distinct
anatomy (1041 degeneracy, 1042 interval
joining, 1043 corner, 1044 ratio plateau,
1045 move-set stall, 1046 phi-vs-scales,
1047 phi range shortfall, 1048 phi-carried
scales, 1050 path-dependent attained
levels), and the ninth is the first that
is a failure of a level's PROVENANCE
rather than of a start, a solver, a
sector's rows, or a level's denomination:
the denomination was clean this time; the
number itself was path-made. (6) What
this prices for a successor (stated, not
run): pose the levels from the corrector's
COLD-START fixed point at the fully-clean
state (measured here: the registered
run's stalls), or pose the chi/sigma
content at construction alongside phi/psi
(the D3(ii) initialisation — with knot
34's level reduced by psi's removed
share), or replace the corrector genus
for the scale rows (a motion that engages
the sigma channel from a cold start).
None is registered here; no second level
fraction was tried, per the registration.

## Spend

17,814 / 25,000 screens on the append-only
file (stage 0: 4,753; stage A: 9,728;
diagnostics: 3,333), 0 audits, 0 refined;
stage B: 0 (no stage-A pass, as staged).
Incidents: I-1050-1 (SS0, the exploration's
~45 unmirrored reads) and I-1050-2 /
Amendment A1 (the stage-0 sub-guard),
both on the registration's face. No ledger
append made.

## Deliverables

p1050_registration.md (+ Amendment A1) ·
p1050_stage0.json · p1050_stage0_posed.npz ·
p1050_construct.json · p1050_levels.json ·
p1050_motion.json · p1050_stageA.json ·
p1050_stageA_state.npz (the stalled clean
state — NOT a banked window) ·
p1050_diag.json · p1050_spend.jsonl · this
memo · p1050_verdict.md.
