# Phase 1099 memo — THE CERTIFICATE-IN-LOOP CAMPAIGN
ON THE JOINT BASE

Charged at ledger entry 2172 as a CAMPAIGN
(caps 15,000 screens + 2,000 refined); its
stage-0 was phase 1087 (verdict V2) and its
envelope is 1087's priced successor (a).
Registration: `p1099_registration.md` (no
amendments). Records: `p1099_stage0.json`
(entry controls), `p1099_anatomy.json` (the
start anatomy + the frozen scale table, FM
guard bars and MG references),
`p1099_design_log.jsonl` (the campaign: every
evaluation, appended as it ran),
`p1099_checkpoints.json` (checkpoint reads —
none taken, no candidates),
`p1099_reads.json` (the deciding true reads,
clause assembly, verdict), `p1099_spend.jsonl`
(mirrors: stage0_controls, anatomy, design_A1
(closed by recovery), design_A2, checkpoint x4,
design_B1, design_A3, design_P, reads).
Verdict: **C2** — `p1099_verdict.md`. Nothing
is recorded as D-leg-certified; the joint bank,
1084's bank and 1087's states all stand
unedited.

## 1. What was asked

1087 left the trade priced: on the joint base,
amplitude (sampled_D >= 1e-08 at cells 4/5) and
a x74-smaller B coexist, but the D floor sat at
-0.0005004113907051766 — a further x14,700 of
B_D reduction at held level against the
1084-bar target, with the m side a ~670x level
problem not expected to close. This campaign
ran 1087's successor (a) at its priced scale:
multi-start certificate-in-loop ascent (both of
1087's corners seeded; the cells-4/5 MG slack
as a priced schedule 0.002 -> 0.01 -> 0.05),
aimed at the D side only — success (C1) = a
state with sampled_D >= 1e-08 at cells 4/5, 0
undefined legs, and floor_D >= +1e-08 on the
true route. floor_proper was recorded at every
deciding read but was NOT a success clause
(the charge's expectation, on the
registration's face).

## 2. Entry controls (p1099_stage0.json)

ALL PASS. EC-A exact (joint file round-trips;
both seed trains reconstruct through 1087's
own code path). EC-107, EC-409, EC-JOINT all
REPRODUCTION at diff 0.0 (every floor field,
the counts, and cells 4/5 sampled/B on both
legs, against the banked records loaded from
disk). EC-F: thirteen foreign spend files
unchanged; own advance exactly 549 refined /
0 screens. One pre-read incident (I-1099-2,
§7): a transposed digit in a hand-copied
cross-check literal, caught by the cross-check
itself before any spend; the disk records
governed throughout.

## 3. The anatomy (p1099_anatomy.json)

F64 route, steering strength; one full
touched-set evaluation at the campaign start
(seed A, dv = 0). The start's surrogate
certificates reproduce the true read's
structure (B_D at cells 4/5 = 0.000500445
surrogate vs 0.0005004447158446312 true).

THE B DECOMPOSITION AT CELLS 4/5 (the campaign
baseline): B is SAFETY*tay-dominated on both
legs (D leg: sec 7.6e-07, ~660x smaller; m leg:
sec 0.0504 vs SAFETY*tay 0.9459). Within tay
the carrying terms are RADIAL, confirming
1087's correction at the new start: D leg —
Lrr 1.68e-04 (67%), Lr 8.19e-05 (33%), angular
terms <= 1.5e-07; m leg — Lrr 0.306 (65%),
Lr 0.165 (35%), angular <= 1.4e-03. B at cells
4/5 is the radial curvature/gradient of the
profile across the binding cells, on both legs.

THE PROFILE AT THE START: max D3n over the
touched set 2.84e-05 (at (2.65625, 0.45 pi), a
cell-4 stencil point) against the sample
minimum 3.33e-08 — a comb of ~850x, much
flatter than 1080's start (~53,000x) but still
comb-shaped. Row table at the start (283
rows): T 15/15 satisfied; BAND 25 of 183
violated (worst -2.74e-05); BCAP 2/2 violated
(-5.004e-04); FD 10/10 violated (worst
-5.004e-04); FM guards 10/10 satisfied (by
construction — bars at the start's own floors
minus 0.05); MG 63/63 satisfied (references at
the start). Start merit 5.3733470407788095.

## 4. The campaign (p1099_design_log.jsonl)

1,827 exact evaluations across five stages;
200 evaluations failed on the steering route
(vacuum or a surrogate-undefined leg; merit =
inf, recorded, never a pass). Screens: 6,687
design + 4 anatomy. The tracked bests
(surrogate; the deciding reads in §5 confirm
them on the true route):

| stage | seed / slack45 | evals | cum. best surr floor_D | B_D 4/5 at the best | sampled_D 4/5 |
|---|---|---|---|---|---|
| start | A / — | — | -5.004114e-04 | 5.0044e-04 | 3.3333e-08 |
| A1 | A / 0.002 | 435 | -3.570105e-06 | 3.6277e-06 | 8.1946e-08 |
| A2 | A / 0.01 | 442 | -3.474574e-06 | 3.5565e-06 | 8.1935e-08 |
| B1 | B / 0.01 | 512 | (no change) | — | — |
| A3 | A / 0.05 | 302 | -3.461577e-06 | 3.5393e-06 | 8.2074e-08 |
| P | A / 0.01 | 136 | -3.461174e-06 | 3.5413e-06 | 8.2074e-08 |

THE B_D TRAJECTORY AT (NOT) HELD LEVEL: the
registration aimed to cut B_D "at held level";
the campaign in fact gained BOTH at once in
stage A1 — B_D at cells 4/5 fell x138
(5.0044e-04 -> 3.6277e-06) while sampled_D
ROSE x2.46 (3.33e-08 -> 8.19e-08). The
level-for-B exchange that 1087's two corners
priced did not bind in A1: neither corner's
trade was the campaign's path. After A1 the
exchange rate collapsed: A2 + A3 + P (880
evaluations) bought x1.03 combined (0.013
decades). THE SLACK SCHEDULE BOUGHT NOTHING
MEASURABLE: relaxing the cells-4/5 MG slack
0.002 -> 0.01 -> 0.05 changed the cumulative
best by x1.027 then x1.004 — the level was not
what the plateau spends. What the ascent
converged to is a FLAT B_D PLATEAU: on the
best state's true read, B_D runs 3.33e-06 /
3.49e-06 / 3.54e-06 at cells 2/3/4 (mirror-
symmetric), 8.6e-07 at cells 1/8, 1.5e-07 at
cells 0/9 — the tent of the start (4.0e-06 at
the edges rising to 5.0e-04 at the centre) is
flattened zone-wide, and the floor's binding
address moved from cells 4/5 to cells 3/6
(-3.461602e-06 vs -3.459133e-06, a 2.5e-09
margin). The plateau at B_D ~ 3.5e-06 across
the central cells is the campaign's terminal
structure in this family under this row set:
four stages, two seeds and three slacks all
terminate within x1.03 of A1's endpoint.

SEED B NEVER COMPETED: under the campaign's
rows (FM guards and MG references referenced
to seed A, per the registration), eval 409's
start merit was 1188.25 (vs seed A's 5.37) —
its edge-cell B_m (5.32 at cells 0/9) violates
the seed-A-referenced FM guard bars by ~4.4
per cell — and 512 evaluations ground it down
only to 168.4, with a stage-best surrogate
floor_D of -9.82e-04. The two corners of 1087
are not interchangeable under one guard set:
the level-holding corner's m-side variation
structure is exactly what the campaign's
guards forbid. Recorded as a measured fact
about the pose, not as a defect of either
corner.

FAILED EVALUATIONS: 200 of 1,827 (11%) —
45 in A1, 39 in A2, 83 in B1 (the B corner's
region is failure-dense), 30 in A3, 3 in P.

## 5. The deciding reads (p1099_reads.json)

Three fresh true reads (no checkpoint reads:
no surrogate-C1 candidate ever appeared). All
DEFINED, all AMP-true, all MAT_D_1099:

- best AMP-true (gidx 1733, stage P):
  sampled_D 4/5 = 8.206836295635186e-08;
  floor_D = -3.4616015095535164e-06 (x144.6
  over the start's -0.0005004113907051766 —
  2.16 decades); floor_proper =
  -0.9321581762026733.
- final incumbent (stage P): floor_D =
  -3.492441472660361e-06; floor_proper =
  -0.9250245447199906; sampled_D 4/5 =
  8.206836295635186e-08.
- best floor_proper AMP-true (gidx 181, an
  A1 state): floor_proper =
  -0.5344262768195037; floor_D =
  -9.095146967318581e-06; sampled_D 4/5 =
  1.1206273181635064e-08.

SURROGATE FIDELITY AT THE DECIDING READS:
floor_D agrees to 4.3e-10 (best state:
surrogate -3.4611742527519965e-06 vs true
-3.4616015095535164e-06); floor_proper to
9.1e-06 (best state) and 2.3e-06 (best-P
state). 1087's digit-faithfulness finding
extends to campaign scale: the
certificate-in-loop instrument is validated
again. What failed is not the steering.

## 6. Reading of the result — the D side, priced

(1) THE CAMPAIGN BOUGHT 2.16 DECADES OF THE
D DEFICIT AND STOPPED AT A PLATEAU. Of the
4.33 decades the registration's extremes check
priced for C1 at cells 4/5 (B_D x21,500), the
campaign bought x141 of B_D (2.15 decades) —
essentially all of it in stage A1's 435
evaluations — and then stopped improving at
a rate indistinguishable from zero (x1.03
over the next 880 evaluations, across a seed
change and the full slack schedule). The
plateau is a property of the family + row
set, not of the budget: at the A2–P measured
rate, the remaining spend the caps allow
(~8,300 screens ~ 2,270 evaluations) buys
< x1.1. MORE OF THIS ASCENT IS NOT A VIABLE
SUCCESSOR at any budget the caps plausibly
extend to.

(2) THE REMAINING DISTANCE, PER ADDRESS
(best true read): the floor gap (1e-08 -
floor) per cell is: cells 3–6: 3.47e-06;
cells 2/7: 3.34e-06; cells 1/8: 8.70e-07;
cells 0/9: 1.65e-07. In mechanism terms —
cells 4/5: B_D <= 7.21e-08 at the held level
(x49 further); cells 3/6 (the binding
address): B_D <= 1.59e-08 at sampled
2.59e-08 (x219), or the level rises there;
cells 2/7: sampled (3.73e-09) is below B_D
(3.34e-06) itself — both must move, in any
combination reaching sampled - B >= 1e-08;
cells 1/8 and 0/9: the floors are nearer in
absolute terms, but the levels (3.29e-10,
8.29e-11) sit below +1e-08 outright — floor
<= sampled always, so no B cut alone can
close them; the level must rise above
1e-08 + B there (to ~1.7e-07 at cells 0/9
if B holds — x~2,000 on the level, against
an absolute gap of only 1.65e-07). The
centre is a B problem of x49–x219; the
edges are a small-absolute-gap level
problem — the mirror image of the start,
where the centre's B was the whole story.

(3) THE M SIDE (recorded, per the charge):
it moved materially in the favourable
direction as a by-product — floor_proper
-1.1229 -> -0.9322 at the best-D state,
-0.9250 at the incumbent, -0.5344 at the
best-P state (whose B_m profile is cut
~x2.4–2.7 across the cells vs the start). It remains
~1,150x short of FLOOR_P_84 in floor terms
at its best. The ~670x level problem of
1087's pricing stands, roughly halved in
floor terms at one state, nowhere near
closing, and — as registered — it decided
nothing in this campaign.

SUCCESSOR — priced, NOT charged (parent's
disposition): a RE-AIMED STAGE-0 in this
phase's form, not a bigger campaign:
(i) FD rows re-weighted toward the new
binding addresses (cells 3/6 and 2/7), and
T-type LEVEL rows added at the non-binding
cells (the edge levels are now half the C1
distance); (ii) an anatomy first: why B_D
flattens at ~3.5e-06 across cells 2–7 —
whether the plateau is set by the BAND cap
A_HI = 1e-06 interacting with the stencil
bounds, or by the radial-jet span of the
72-jet family at those cells — is the named
question, and it is cheap (1087/1099 anatomy
form, 1 evaluation + the row table). Priced
from this campaign's measured rates: the
anatomy ~4 screens; a ~420-evaluation design
~1,550 screens; three deciding reads 549
refined — a ~1,600-screen + ~550-refined
stage-0. What it would buy is the TEST of
the re-aimed row set, not the closure: at
the plateau's measured exchange rate, no
honest price closes the D side in this
family, and the memo does not pretend one.

## 7. Incidents

I-1099-1 (design stage A1): a service restart
killed the stage process mid-sweep (J0R) at
evaluation 435 of the stage's <= 900 budget.
The append-only design log was complete to
the last evaluation and the spend file agreed
(1,596 screens); stage A1 was closed by
reconstruction from the log — the incumbent
is the last min-merit A1 entry (gidx 420,
merit 0.09157876323876574), and the global
tracking (best AMP-true floor_D / floor_proper,
checkpoint candidates) was recomputed from
the full log. No evaluation was repeated,
lost, or altered; A2 started from the
reconstructed incumbent and its start read
reproduced the incumbent's surrogate record
exactly. The unexplored remainder of A1's
J0R sweep is re-probed by A2's own J0R sweep
at the next slack, so the interruption cost
the campaign nothing measurable.

I-1099-2 (stage 0, before any read): one
hand-transcribed cross-check literal in
p1099_lib.py (EC-JOINT, cell 5, m leg B) had
a transposed digit (0.3259262478813364 for
the disk record's 0.3259262478813634). The
stage-0 cross-check assert caught it before
any true read ran; the spend file was all
zeros at the abort. The literal was corrected
from the disk record (the records loaded from
disk govern; the literals are only a
cross-check) and stage 0 re-ran clean. No
deciding read was affected.

No guard stop occurred; no cap was
approached on refined (1,098 / 2,000) and the
design stopped on its registered stage plan,
not on the screens cap (6,691 / 15,000 — the
remaining budget buys nothing at the measured
plateau rate, §6(1)).

## 8. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-107 + EC-409 + EC-JOINT) | 0 | 549 |
| anatomy (1 full evaluation) | 4 | 0 |
| design A1 (435 evals; closed by recovery, I-1099-1) | 1,592 | 0 |
| design A2 (442 evals) | 1,618 | 0 |
| design B1 (512 evals) | 1,874 | 0 |
| design A3 (302 evals) | 1,105 | 0 |
| design P (136 evals) | 498 | 0 |
| checkpoint reads (0 taken; 0 candidates) | 0 | 0 |
| deciding true reads (3) | 0 | 549 |
| **total** | **6,691 / 15,000** | **1,098 / 2,000** |

Foreign spend files (1056/1061/1064/1065/
1067/1069/1073/1075/1077/1080/1082/1084/1087)
byte-identical at phase close (md5 in the
reads record). No ledger append was made by
this phase. Nothing here changes 982's
standing or Gate-69's refusal.
