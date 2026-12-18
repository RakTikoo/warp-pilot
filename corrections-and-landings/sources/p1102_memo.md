# Phase 1102 memo — THE PLATEAU ANATOMY AND
THE RE-AIMED POSE

Charged at ledger entry 2175 as a stage-0
kill-test (caps 1,600 screens + 550 refined);
the priced successor of phase 1099 (verdict
C2). Registration: `p1102_registration.md`
(no amendments). Records: `p1102_stage0.json`
(entry controls), `p1102_anatomy.json` (the
plateau anatomy: B decomposition zone-wide,
stencil structure, 1099's row table at the
plateau, the frozen stage-B scale table),
`p1102_design_log.jsonl` (stage B: every
evaluation, appended as it ran),
`p1102_reads.json` (the read list, the
interrupted deciding read, the verdict
assembly), `p1102_spend.jsonl` (mirrors:
stage0_controls, anatomy, design_R1,
reads_interrupted, close). Verdict: **P3 —
INCOMPLETE** (`p1102_verdict.md`), on
incident I-1102-1 (section 6): the deciding
true read was interrupted mid-read by a
service restart and cannot be re-started
inside the caps. The remainder is priced
(section 7). Nothing here changes 982's
standing, Gate-69's refusal, or 1084's
standing bank; the joint bank, 1084's bank,
1087's states and 1099's records all stand
unedited.

## 1. What was asked

1099's campaign bought 2.16 decades of the
D-side deficit on the joint base and stopped
at a flat B_D plateau (~3.5e-06 across cells
2–7; floor_D −3.4616015095535164e-06, set at
cells 3/6), at a measured rate of x1.03 over
its last 880 evaluations. This stage-0 was
charged to decide whether the plateau is a
row-weighting artefact of 1099's design (its
FD rows' scales were frozen at the campaign
start, where the centre cells' violations
dwarfed the edges') or a structural floor of
the 72-jet family — first by an anatomy at
1099's best state (the plateau state), then
by a re-aimed pose (FD scales re-based at
the plateau state and weighted x4 at cells
{2,3,6,7}; LEVEL rows added at the edge
cells {0,1,8,9}; FM/MG re-based at the
plateau state; family unchanged), with the
verdict on a deciding true read against the
registered materiality bar MAT1102
(floor_D >= −2.7692812076428133e-06, a x1.25
reduction of |floor_D| at held amplitude).

## 2. Entry controls (p1102_stage0.json)

ALL PASS, first attempt. EC-A exact (joint
file round-trips; dv107 / dv1733 / the final
incumbent's dv loaded from their files).
EC-BEST and EC-INC: REPRODUCTION at diff 0.0
— both of 1099's deciding states reproduce
their banked records field-for-field (all
floor fields, the counts, and per-cell
sampled/B at all 10 cells on both legs; 183
refined each). EC-F clean: fourteen foreign
spend files unchanged; own advance exactly
366 refined / 0 screens.

## 3. Stage A — the plateau anatomy
## (p1102_anatomy.json; f64 route, steering
## strength; 1 evaluation, 4 screens)

THE B DECOMPOSITION HOLDS ZONE-WIDE. At the
plateau state, on the D leg, B is
SAFETY*tay-binding at every one of the 10
cells (sec is 20x–200x smaller everywhere:
worst case cells 3/6, sec 1.12e-07 against
SAFETY*tay 3.49e-06). Within tay the
carrying terms are radial at every cell —
(Lr + Lrr)/tay runs 0.930 (cell 0), 0.956
(cells 1/8), 0.992 (cells 2/7), 0.967 (cells
3/6), 0.991 (cells 4/5); angular terms
(Lt + Ltt) never exceed 1% of tay. The
cells-3/6 binding is carried by the SAME
terms as cells 4/5, with the mix shifted:
at 4/5 the Lrr term dominates (92.4% of
tay; Lr 6.7%), at 3/6 the split is Lr
44.6% / Lrr 52.1%. The m leg at cell 4 is
the same shape (SAFETY*tay 0.7533 vs sec
0.0519; radial share 0.992). The recomputed
B matches the surrogate certificate's B to
a worst relative difference of 1.7e-16
(one ulp, a summation-order artefact of the
anatomy's term order; identical at every
printed digit). So the plateau's B floor
is, at every address, the radial variation
of the D3n profile across the cell-centre
stencil — the same channel 1087/1099 found
at cells 4/5, with no second mechanism
anywhere in the zone.

THE BAND CAP IS NOT TOUCHING. 1099's named
question (i) — whether the plateau is set
by the BAND cap A_HI = 1e-06 interacting
with the stencil bounds — is answered in
the negative at the plateau state: the max
D3n over the touched set is 4.383560735069
9926e-07 (at (2.6525, 1.4922565104551517), a
cell-4 stencil point), 2.3x BELOW the cap,
and no BAND row is violated (residual mass
exactly 0). Whatever sets the plateau, it
is not the cap.

THE STENCIL STRUCTURE. The stencil D3n
ranges show what the L terms are made of:
at cell 4 the stencil spans 4.76e-10 to
4.38e-07 around a sample minimum of
8.21e-08 — a ~900x comb inside the stencil
itself; at cell 3, 2.25e-08 to 3.51e-07
around a sample minimum of 2.59e-08. B at
the central cells is the certificate's
price for that intra-stencil variation,
and the variation is radial (the train's
bumps are radial; the stencil's radial
second difference at half-spacing is the
dominant term at 4/5).

1099's ROW TABLE AT ITS OWN ENDPOINT (the
registered classification). Under 1099's
frozen scales and stage-P slacks, at the
plateau state: T, BAND, FM and MG rows are
ALL satisfied (residual mass 0 — the guards
are not what the endpoint rests against);
BCAP carries 9.95e-05; FD carries
6.958e-03 of the total 7.057e-03 row mass
(98.6%). But the FD mass is distributed
against the binding address: per cell, the
mass runs 1.75e-03 at cells 0/9, 1.25e-03
at 1/8, 3.64e-04 at 2/7, 6.35e-05 at 3/6,
4.82e-05 at 4/5 — each edge cell pulls
~27x the objective weight of each binding
cell, because 1099's scale table divided
each row by its CAMPAIGN-START violation
(4.05e-06 at the edges, 5.0e-04 at the
centre) and the plateau's violations are
nearly uniform by comparison. MASS_FD36 /
MASS_FD+BCAP = 0.0180 — ANAT-ART under the
registered rule (< 0.25), by an order of
magnitude: the campaign's objective at its
endpoint was aimed at the edges, not at
the address that binds. (The merit of the
1099 rows alone at the plateau is 0.0840;
the residuals are small everywhere — the
ascent had, by its own table, almost
nothing left to buy anywhere, and what
little remained was mis-aimed.)

## 4. Stage B — the re-aimed pose
## (p1102_design_log.jsonl; 420 evaluations,
## the full registered budget; 1,537 screens)

The run reproduced the frozen start exactly
(merit 9.7490, surrogate floor_D
−3.4611742527519965e-06 — the anatomy's
table). 33 of 420 evaluations failed on the
steering route (recorded, never passes).
Two facts, both at steering strength:

(1) THE READ-LIST BEST NEVER LEFT THE
PLATEAU RATE. The best surrogate floor_D
among AMP-true non-start states is the
gidx-6 state (a start-train-direction probe
at the smallest amplitudes): −3.3671865989
806685e-06, a x1.028 improvement over the
plateau in 6 evaluations — and no later
evaluation in the remaining 414 beat it.
Per cell group at that state (surrogate
floors, start → gidx 6): cells 4/5
−3.459e-06 → −3.327e-06 (0.017 decades of
gap closed); cells 3/6 −3.461e-06 →
−3.367e-06 (0.012); cells 2/7 −3.334e-06 →
−3.241e-06 (0.012); cells 1/8 −8.60e-07 →
−8.46e-07; cells 0/9 −1.548e-07 →
−1.529e-07. A uniform ~x1.03 — the plateau
rate of 1099's A2–P stages, reproduced
under the re-aimed rows.

(2) THE MERIT INCUMBENT BOUGHT THE NAMED
CELLS BY SPENDING THE UNNAMED ONES. The
ascent reduced the merit 9.7490 → 8.3859
(incumbent gidx 206), and its per-group
floors (surrogate) are: cells 3/6
−1.5816e-06 (0.339 decades of gap closed —
past the MAT1102 bar's depth AT THOSE
CELLS), cells 2/7 −2.1261e-06 (0.195
decades), cells 1/8 −9.989e-07, cells 0/9
−3.793e-07 — bought with cells 4/5:
−6.4961e-06 (−0.273 decades; the level at
4/5 fell as B there rose). The zone
minimum, which is all floor_D is, rotated
from cells 3/6 back to cells 4/5 — the one
group whose FD weight the re-aiming left
at 1. The re-aiming worked exactly where
it was aimed; the floor's DEPTH CLASS did
not move. Under a min-over-cells floor,
weighting chooses WHICH address binds, and
at every weighting tried (1099's frozen
table, this phase's re-based x4 table) the
least-weighted group settles at the same
~3.5e-06-class depth (3/6 at −3.46e-06
under 1099's aim; 4/5 at −6.50e-06
surrogate under this phase's, with 3/6
lifted to −1.58e-06). That is the
signature of a conserved quantity in the
family, not of an aim error: the radial
stencil variation that B prices can be
moved between addresses by the train, and
its zone-wide minimum over the binding
groups does not fall.

A steering-side structural note: along the
start-train direction, probes at the larger
amplitudes (gidx 5–8 and onward) acquire an
m-leg stencil point whose gated margin is
None on the f64 route, making B_m = inf and
the merit inf — the ascent could not use
those states even where their D side was
its best (gidx 6 is one). This is the
known f64/mp classification gap (entries
2134/2145); it shaped the search, and it
decides nothing — definedness belongs to
the mp route, which is what the deciding
read was for.

## 5. The deciding read and the verdict

The read list disposed item (i): the gidx-6
state (dv banked in p1102_design_state.json
and the design log; surrogate sampled_D
4/5 = 7.931901083937939e-08 /
7.93190108378568e-08, B_D 4/5 =
3.406378687347334e-06 — AMP-true on the
surrogate). The true read was started
under the reserve rule (refined 366 + 183
= 549 <= 550) and was INTERRUPTED mid-read
by a service restart (I-1102-1) after
charging 134 of its 183 refined; no read
record was produced. Refined now stands at
500, and the reserve rule (500 + 183 > 550)
forbids re-starting the read inside this
phase's caps; the registration forbids cap
changes under amendment. The verdict is
therefore **P3 — INCOMPLETE**, in the
registration's exact form: the deciding
question remains open at phase close, the
state reached is this record, and the
remainder is priced in section 7.

What the verdict does NOT rest on: the
surrogate's x1.028. No clause of this phase
rests on an f64 number. It is recorded
here, at steering strength, that the
surrogate evidence points at P2 — the bar
was x1.25, the re-aimed pose's best
AMP-true surrogate move was x1.028, and the
lineage's surrogate has tracked the true
read to <= 4.3e-10 on floor_D at every
deciding read since 1087, three orders
below the 6.0e-07 gap between the gidx-6
surrogate floor and the MAT1102 bar. A
completion read that returned P1 against
that record would itself be a finding
(a surrogate/true divergence of a new
size); the expected completion outcome is
P2, with the setter as named in section 4:
the plateau is the radial stencil
variation of the train's own profile,
conserved across addresses under
re-weighting — B at the binding cells is
priced by the same radial curvature that
carries the level, and the 72-jet family
moves it between cells but does not reduce
its zone minimum. The gap line's next
genus is then a parent decision.

## 6. Incidents

I-1102-1 (the deciding read): a service
restart terminated p1102_reads.py mid-read.
The spend file shows the partial charge
(refined 366 → 500, i.e. 134 of the read's
183); p1102_reads.json and the verdict file
were not written by the interrupted run
(both are written only after the read
completes). No other file was touched: the
design log, the design state, the anatomy
and the stage-0 record are all complete on
disk, and the read's candidate state is
fully recorded (dv in the design state and
log), so the remainder is a clean
micro-completion (section 7), closed out
by p1102_closeout.py, which spent nothing.
This is the second service-restart loss in
the line (cf. I-1099-1, which cost nothing
because the interrupted item was a design
sweep with an append-only log; a true read
has no log to reconstruct from — its charge
is the loss).

No other incidents: no guard stop (stage B
ended on its registered 420-evaluation
budget; the f64 pre-evaluation guard was
never approached beyond the priced total),
no amendment, no repeated or lost design
evaluation, no foreign spend file touched
(EC-F at stage 0; the interrupted read
charged only this phase's file through the
rebound plumbing).

## 7. Spend and the remainder

| stage | screens | refined |
|---|---|---|
| entry controls (EC-BEST + EC-INC) | 0 | 366 |
| stage A anatomy (1 evaluation) | 4 | 0 |
| stage B design (420 evaluations) | 1,537 | 0 |
| deciding read (interrupted, I-1102-1) | 0 | 134 |
| **total** | **1,541 / 1,600** | **500 / 550** |

REMAINDER, PRICED: the deciding true read
of the gidx-6 state — 0 screens + 183
refined — chargeable as a micro-completion
under a fresh charge (caps >= 183 refined;
this phase's stage-0 record stands as its
entry control, the ground being already
reproduced at diff 0.0). On its landing the
verdict resolves to P1 or P2 by the
registered clauses (DEFINED, AMP, MAT1102)
without further spend. Expected outcome on
the surrogate record: P2 (section 5).

No ledger append was made by this phase.
