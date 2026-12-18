# Phase 1087 memo — THE CERTIFICATE-IN-LOOP POSE

Charged at ledger entry 2159 as a stage-0
kill-test under the Intake-62 discipline (caps
6,000 screens + 2,000 refined). Registration:
`p1087_registration.md` (with Amendment A1).
Records: `p1087_stage0.json` (entry controls),
`p1087_anatomy.json` (the start anatomy + the
frozen scale table), `p1087_design.json` (the
ascent: full evaluation log + candidate
states), `p1087_reads.json` (the deciding true
reads, clause assembly, banking disposition),
`p1087_spend.jsonl` (mirrors: stage0_controls,
anatomy, design, reads). Verdict: **V2** —
`p1087_verdict.md`. Nothing banks; the joint
bank, 1084's bank and 1080's amplitude-first
state all stand unedited.

## 1. What was asked

1080's local carrier solved the amplitude
problem in isolation (sampled_D at cells 4/5 =
3.92e-08, x18,136 over the joint bank) and the
floors collapsed, because the design's row set
never priced the certificate's variation bound
B: B_D at cells 4/5 exploded x37,600, priced
from stencil points the guard set never
sampled, with no upper band on D3n anywhere.
This phase re-posed the construction with the
certificate IN the loop: the full touched-point
set (all 10 cells' samples + stencils, 183
points) evaluated once per design evaluation;
a two-sided D3n band (level rows at cells 4/5,
an upper band everywhere); surrogate-B rows
(B_D cap at cells 4/5; per-cell surrogate
floor rows on both legs at the V1 bars);
margin point guards; exact-evaluation
coordinate ascent over deltas on 1080's train
(72 jets, family not widened). Kill question
(V1/V2/V3): can amplitude and floors coexist
in one state in this family?

## 2. Entry controls (p1087_stage0.json)

ALL PASS, first attempt. EC-A exact (both
files round-trip; carrier_spec(joint, u*) is
the amplitude file). EC-AMP: the amplitude
file's true read reproduces 1080's banked
record at diff 0.0 (floors, counts, cells 4/5
sampled/B on both legs). EC-1084: 1084's bank
re-read digit-identical on every field —
stronger than the registered comparison bars.
EC-F: twelve foreign spend files unchanged;
own advance exactly 366 refined / 0 screens.

## 3. The anatomy (p1087_anatomy.json)

F64 route, steering strength; one full
touched-set evaluation at the start. The
surrogate certificates reproduce the true
read's structure (B_D at cells 4/5 =
0.0370802, the start's surrogate floors equal
its true floors to ~1e-09).

THE B DECOMPOSITION AT CELLS 4/5 — A
REFINEMENT OF 1080's ANATOMY. B is
SAFETY*tay-dominated on both legs (the sec
term is 70x–116x smaller). Within tay, the
carrying terms are RADIAL, not angular. D leg
(tay = 0.018540): the Lrr summand (1/2 Lrr
d_r^2) is 0.0124 (67%), the Lr summand
(Lr d_r) is 0.00616 (33%); the angular
summands are Lt 3.9e-09, Ltt 8.2e-10, Lrt
1.4e-06 — four-plus orders down. M leg
(tay = 2.2387): Lrr 1.72 (77%), Lr 0.512
(23%), angular ~0.1%. 1080's memo said the
explosion was "priced from the cells' angular
stencil points" and that "theta-slopes inside
the cells are what B measures". The stencil
points that price B at cells 4/5 are in fact
the RADIAL stencil points at the centre theta
(+/- hr, +/- hr/2), through the radial
first- and second-difference bounds; the
angular terms are negligible AT CELLS 4/5
(the decomposition was registered at cells
4/5 only). The correction is one of channel,
not of conclusion: B is the profile's
variation across the binding cells, and the
carrier's radial steps are what feed it —
D3n's radial curvature across a cell
(Lrr ~ 3,968 on the D leg) is the priced
quantity.

THE PROFILE IS A COMB, MEASURED: the max
D3n over the touched set at the start is
2.070348167230252e-03 at (2.65625, 0.45 pi)
— a stencil point of cell 4 — against the
sample minimum 3.92e-08: D3n swings ~53,000x
inside the binding cell. 55 of 183 touched
points sit above the band top A_HI = 1e-06
at the start.

THE ROW TABLE AT THE START (283 rows, per
Amendment A1): T 15/15 satisfied; BAND 55 of
183 violated (worst -2.07e-03); BCAP 2/2
violated (-0.0371); FD 10/10 violated (worst
-0.0371); FM 10/10 violated (worst -5.568);
MG 63/63 satisfied (they are guards against
the start's own values). Start merit (the
registered start-normalised scales):
sqrt(77) = 8.7750 exactly — every violated
row at residual -1, as designed.

## 4. The design (p1087_design.json)

420 exact evaluations (the registered
budget), all five sweeps run in order
(uniforms; j0; j1; j2; j0 refined — the last
found no further improvement). 46 evaluations
failed on the steering route (vacuum or a
surrogate-undefined leg; merit = inf,
recorded, never a pass). 367 of 420 evaluated
states were surrogate-AMP-true: amplitude is
a plateau in this family, as 1080 found — it
was never the scarce resource once B was in
the loop. The incumbent's merit fell
8.7750 -> 3.883963752539016 (eval 409); the
row set was never fully satisfied (the
surrogate clause set — AMP with both floors
at the V1 bars — was never satisfied at any
evaluated state: best AMP-true surrogate
floor_D -0.0005004113284810973, best
floor_proper -1.12292073763449, both at
eval 107).

THE ASCENT FOUND TWO DISTINCT CORNERS, AND
THEY DISAGREE ABOUT WHAT TO SPEND:

- EVAL 107 (a sweep-1 state; the best
  AMP-true state on BOTH floor rankings):
  B cut hard everywhere — B_D at cells 4/5
  0.03708 -> 0.000500445 (x74), B_m there
  4.477 -> 0.946 — bought by letting the
  margin LEVEL at cells 4/5 fall
  (sampled_m -0.088 -> -0.177; that fall is
  >= 0.0889 at the attaining point, an MG
  guard residual of ~ -44 at slack 0.002 —
  the scale of its recorded worst row,
  -43.5; the design log does not attribute
  the attaining row). Floors: floor_D
  -0.000500 (set at cells 4/5), floor_proper
  -1.123 (set at cells 4/5). Its B profile
  is a smooth tent over theta: B_D rises
  monotonically from cell 0 (4.0e-06) to
  cells 4/5 (5.0e-04).
- EVAL 409 (the merit incumbent): holds the
  margin level (47 rows violated, worst
  -0.983 — the MG guards nearly intact) and
  cuts B_D at cells 4/5 only x14.2 (to
  0.002605). Its floor_D is -0.002605 (cells
  4/5); its floor_proper is set at the EDGE
  cells 0/9 (sampled_m -0.00619, B_m 5.324
  — barely moved from the start's 5.544).

So the m-side deficit has TWO addresses with
different owners: at cells 4/5 it is B_m
(0.946 at eval 107 against sampled_m -0.177);
at cells 0/9 it is B_m again (5.32 at the
incumbent) — but the level-preserving corner
never touches the edge cells' variation,
while the B-cutting corner pays for its cut
at cells 4/5 with level. No evaluated state
holds both.

## 5. The deciding reads (p1087_reads.json)

Two fresh true reads (the third list item
named eval 107 again — not distinct, no
separate read; see the verdict). Both
DEFINED, both AMP-true:

- incumbent (eval 409): sampled_D 4/5 =
  2.191214696600522e-08; floor_D =
  -0.002605250904990529 (MAT_D ✓, 14.2x the
  start's deficit recovered); floor_proper
  = -5.330132515205147 (MAT_P ✗).
- eval 107: sampled_D 4/5 =
  3.332513950227035e-08; floor_D =
  -0.0005004113907051766 (MAT_D ✓, 74.1x);
  floor_proper = -1.1229102477097794
  (4.96x — MAT_P ✗, its bar -0.5568).

SURROGATE FIDELITY AT THE DECIDING READS:
floor_D agrees to 6.2e-11 (eval 107) and
4.1e-10 (eval 409); floor_proper to 1.05e-05
and 2.6e-05. 1080's digit-faithfulness
finding extends to the in-loop magnitudes:
the certificate-in-loop instrument is
validated. What failed is not the steering.

## 6. Reading of the result — the trade, priced

(1) B-IN-LOOP DOES NOT KILL THE AMPLITUDE.
367 of 420 states held sampled_D >= 1e-08
on the surrogate, and both deciding reads
confirm AMP on the true route with margin
(2.19e-08, 3.33e-08). The V3 hypothesis —
the two-sided band is infeasible because
capping B collapses the level — is REFUTED
at stage-0 strength: level and a x74-smaller
B coexist (eval 107). What does not coexist
(yet) is that state with the FLOORS at
1084's level.

(2) THE REMAINING DEFICIT, PRICED PER SIDE.
D side: V1 needs B_D at cells 4/5 <=
sampled_D + 6.94e-10. At eval 107's sampled
(3.33e-08) that is B_D <= 3.40e-08; the
state carries 5.004e-04 — a further x14,700
of B_D reduction at held level. The ascent
bought x74 per 420 evaluations at the
level's expense, x14 holding the level;
the remaining x1.47e4 is 4.2 decades —
more than twice what either corner bought
(1.9 and 1.15 decades), the rate is not a
law and is not shown to compound, and at
the level-spending rate the m floor pays
~0.089 of level per x74.
M side: V1 needs every cell's
sampled_m - B_m >= -4.638e-04. Since
B_m >= 0, that first requires sampled_m
itself >= ~-4.6e-04 at EVERY cell — the
margin level essentially non-negative
everywhere — with B_m <= sampled_m +
4.6e-04 on top. At eval 107 sampled_m runs
from -0.054 (cell 0) to -0.177 (cells
4/5): the level must rise +0.054..+0.177
at every cell while B_m (0.257..0.946
there) falls to the level's own scale.
The best AMP-true state's worst cell is
-1.123 (cells 4/5) and its best cell
-0.311 (cell 0) — ~670x short in floor
terms even at the best cell. And the
level does not rise at cells 4/5 in any
evaluated state that cuts B: the
B-cutting corner moved sampled_m DOWN
there (-0.088 -> -0.177). The m side is
the binding side, and at cells 4/5 it is
a LEVEL problem again — the same level
the D side's B-cut spends.

(3) THE STRUCTURAL FACT THE PHASE LEAVES:
in this family the two floors are bought
with the same currency at cells 4/5 —
radial profile smoothness (B) against
margin level — and the exchange rate is
measured at two corners (section 4). The
family's 72 radial jets all act through
the same radial channel at every theta;
nothing in the record says a richer radial
train (more centres, a second width) breaks
the exchange, and nothing says it does
not. That is a campaign question, not a
stage-0 one.

SUCCESSORS — priced, NOT charged (parent's
disposition):
(a) THE CERTIFICATE-IN-LOOP CAMPAIGN on
    this base: multi-start ascent (both
    corners seeded), the MG slack at cells
    4/5 treated as a priced parameter (the
    level-for-B exchange made explicit),
    ~10x this phase's design budget:
    ~15,000 screens + ~2,000 refined.
    Expected to close the D side (x1.5e4 of
    B_D at the level-spending rate is ~2.3
    further decades against ~1.9 bought
    here); the m side is NOT expected to
    close on this base — its binding cell
    needs margin LEVEL the joint bank does
    not have.
(b) THE CARRIER ON THE FAR-SIDE BASE
    (better posed, in this phase's
    judgement): graft the train onto 1084's
    bank instead of the joint bank. That
    base already satisfies FLOOR_P_84 by
    construction (floor_proper
    -0.0004637862470357366) and its deficit
    is the mirror image: floor_D
    -6.943061650020158e-10 (already AT the
    D bar) with sampled_D 1.458e-12 at its
    binding cells 1/8 — amplitude alone,
    ~6,900x short, with both floors at
    their bars to defend rather than to
    reach. The same stage-0 form (full
    touched set, two-sided band, B rows,
    guards referenced to that base's own
    anatomy), re-aimed at cells 1/8:
    ~6,000 screens + ~2,000 refined. If a
    carrier holds amplitude there without
    breaking either floor, the zone has a
    V1 state; the m-side level problem
    that binds (a) is absent by
    construction.
(c) A WIDER FAMILY on this base (second
    width / more centres): unpriced here;
    (b) dominates it on the present record.

## 7. Incidents

None in execution. All entry controls passed
on the first attempt; the deciding reads were
each taken once; 46 steering-side failed
evaluations are recorded in the design log
as failed (merit = inf), never as passes.
One record-labelling note: reads item (iii)
is disposed 'vacuous' in p1087_reads.json —
it was not vacuous but NON-DISTINCT (the
best-floor_proper AMP-true state is eval 107,
already read as item (ii)); the verdict and
this memo state the fact plainly. Amendment
A1 (the MG row count, 55 -> 63) was filed
after stage 0 and before the anatomy froze
any reference value; no verdict bar, cap,
row definition or read-list item changed
under it.

## 8. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-AMP + EC-1084) | 0 | 366 |
| anatomy (1 full evaluation) | 4 | 0 |
| design (420 exact evaluations) | 1,537 | 0 |
| deciding true reads (2) | 0 | 366 |
| **total** | **1,541 / 6,000** | **732 / 2,000** |

Foreign spend files (1056/1061/1064/1065/
1067/1069/1073/1075/1077/1080/1082/1084)
byte-identical at phase close (md5 in the
reads record). No ledger append was made by
this phase. Nothing here changes 982's
standing or Gate-69's refusal.
