# Phase 1080 memo — THE LOCAL CARRIER

Charged at ledger entry 2150 as a stage-0
kill-test under the Intake-62 discipline (caps
10,000 screens + 1,000 refined). Registration:
`p1080_registration.md` (with Amendment A1).
Records: `p1080_stage0.json` (entry controls),
`p1080_anatomy.json` (the f64 anatomy),
`p1080_design.json` (the failed FD/GN design
run), `p1080_design2.json` (the design-v2
ascent, screening), `p1080_reads.json` (the
deciding true reads, clause assembly, banking
disposition), `p1080_spend.jsonl` (mirrors:
stage0_controls, anatomy, design, design2,
reads). Verdict: **L2** — `p1080_verdict.md`.
The amplitude-first state is saved as
`p1080_spec_ZONE-G_amplitude.json` (NOT banked);
both 1075 banks stand unedited, and the joint
bank remains the zone's standing state.

## 1. What was asked

1077 closed the write-pose family: in the
12-jet single-bump covering space, every
B-reducing direction descends the D3n profile's
level, and across 112 evaluations the sampled
minimum at cells 4/5 never rose. The remaining
genus was commitment 8's continuous carrier —
a covering profile built to hold the D3n
profile at a positive floor BY CONSTRUCTION.
This phase is its stage-0 in local form: graft
a smooth bump-train carrier (4 profiles x 6
centres x 3 jets = 72 unknowns, width 0.0075,
span [2.635, 2.675]) onto the joint bank, solve
it as one construction against the floor
constraint, and read the result on the true
route at three amplitudes. Kill question
(L1/L2/L3): can the carrier form hold
sampled_D >= 1e-08 at cells 4/5 without
breaking the joint bank's floors or
definedness?

## 2. Entry controls (p1080_stage0.json)

ALL PASS, first attempt. EC-A: both bank files
load/re-serialise identically and carrier(0)
is exactly the joint bank spec. EC-B1/EC-B2:
both banks' true reads reproduce digit-exact
through that_mp987 from their FILES (1077's
EC-A had proved spec_at(x) == file for both,
so the builder input is the banked one).
EC-F: nine foreign spend files unchanged; own
advance exactly 366 refined / 0 screens.

## 3. The anatomy (p1080_anatomy.json)

F64 route, steering strength. The joint bank's
D3n landscape over the patch is a comb valley:
at theta = pi/2, D3n runs 2.31e-12 (r = 2.65),
3.88e-11 (2.6525), 7.51e-11 (2.65375), 1.19e-11
(2.655), 2.60e-12 (2.65625), 3.70e-11 (2.6575),
1.00e-10 (2.66); the certificate's sampled
minimum over cells 4/5 is attained at the
r = 2.65 edge, theta = 0.4 pi / 0.6 pi
(2.1598e-12, tracking the true read to ~4e-7
relative). min_margin's attaining point for
cells 4/5 is (2.66, pi/2): the f64 ungated
proxy reads -0.1744 there, matching the true
sampled_m -0.1744249225160193 — the proxy is
an accurate steering statistic (see I-1080-1).
Outside the band the state is near-vacuum at
r = 2.645 and r >= 2.665 (D3n ~ 1e-23,
margins ~ 0).

FD calibration at (2.655, pi/2) already showed
the landscape's stiffness: dS-j0's secant
sensitivity runs -14.29/unit at step
UNIT x 1e-4 and -76.25 at UNIT x 1e-3
(superlinear, ~quadratic onset); da-j0's
response saturates (Delta D3n ~ +1.7e-3 at both
steps) while its margin response crashes
(-77.7 at the larger step). First-order
instruments were on notice from this table;
section 4 is what happened when one was run
anyway, as registered.

The collocation matrices A(r) (assembled-jet
response per train jet, bump-atom algebra,
uncharged as registered) are banked at
work/p1080_colloc.npz; the own-centre diagonal
is exactly 1.0 in all three comps, as the atom
form requires.

## 4. The FD/GN design run — an instrument
## failure (p1080_design.json; incident
## I-1080-2)

The registered solve (FD point Jacobians
chained through A(r); damped Gauss-Newton on
the hinge rows) ran its full registered budget
(1 Jacobian build, 20 point-set evaluations)
and never accepted a step: every GN trial
drove the exact target minimum negative
(-5.0e-06 at full step; merit 5.90 -> 357 at
the smallest shrink tried). Diagnosis,
measured from the run's own records: (i) the
f64 route's absolute noise in D3n at these
states is ~1e-12..1e-10, so the step ladder's
smallest steps (45 of 84 chosen at frac 1e-10)
returned noise secants; (ii) the stiff
channels' true responses are nonlinear at
every probed scale (section 3), so no FD step
sits in a linear regime for the components
that matter — dS-j0's secant at the Jacobian's
chosen step (frac 1e-6) is +0.386/unit, against
-14.29 and -76.25 at the anatomy's larger
steps: the secant is not a derivative here.
The run is recorded as an INSTRUMENT failure,
not as evidence about the carrier genus: a
linearisation that is measurably invalid at
its own step sizes cannot kill a construction.
Amendment A1 (filed on the registration before
any design-v2 evaluation; no bar, cap, row or
read-list item changed) replaced the instrument
with exact-evaluation coordinate ascent under
a 300-evaluation budget.

## 5. Design v2 — the ascent (p1080_design2.json)

Same row set (35 D3n TARGET rows at A_DESIGN =
2e-08 over R7 x TH5; 41 D-GUARD rows; 33
M-GUARD rows; Tikhonov 1e-3), same merit, every
probe an exact f64 evaluation of the full row
set. Sweep 1 (j0 of all profiles + j2 of da/dS
at the four inner centres, plus uniform
directions): the sigma-j0 probes bought small
merit at a slightly negative target minimum;
da-j0 at centre 2.6625 cut the merit to 4.45;
then the dm-j0 pair closed it — dm-j0 at
2.6475 (merit 2.23, target_min 9.10e-12) and
dm-j0 at 2.6525: **merit 0, ALL ROWS
SATISFIED**, target_min_D3n = 3.921e-08.
Sweep 2 (all 72 coordinates, budget-capped at
300 evaluations) only polished the Tikhonov
term (final incumbent merit 4.13e-06, target
minimum 3.915e-08, min row 0). The incumbent's
train has FIVE nonzero jets, all j0:
sigma +2.70725e-06 @ 2.6475, +2.70725e-07 @
2.6575; da -1.03278e-04 @ 2.6625; dm
-1.33068e-03 @ 2.6475, +1.99602e-03 @ 2.6525.
A second evaluated state (the record's
best_target) reached target minimum 9.848e-08
with all rows satisfied; the incumbent is the
merit-selected state and is the one the
registered read list disposed.

The f64 screening at the incumbent (1053's
surrogate cell certificates) predicted, at
cells 4/5: sampled_D 3.915e-08, B_D 0.03708,
sampled_m -0.08814, B_m 4.477. THE TRUE READ
RETURNED THE SAME NUMBERS (section 6) — at
these magnitudes the surrogate certificate is
digit-faithful, a fact the campaign pricing
below uses. It also means the B explosion was
visible on this phase's own record before the
deciding reads: the design's row set never
priced B, and the screening was registered as
ranking-only. That is the phase's sharpest
procedural lesson, and it is a lesson about
the row set, not about the route: the
certificate's variation rows must be IN the
design (section 7).

## 6. The deciding reads (p1080_reads.json)

All three rungs read; none skipped by reserve
(366 + 3 x 183 = 915 <= 1,000). Every rung is
DEFINED (0 undefined legs). Sampled_D at
cells 4/5: 1.7619718690161629e-09 (lam 0.5),
3.9155742335208346e-08 (lam 1),
1.4559114512358911e-07 (lam 2) — monotone in
lambda, AMP met at lam 1 and lam 2, AMP100 at
all three. The floors fail at every rung, and
the per-cell anatomy is unambiguous about why:
SAMPLED VALUES IMPROVE EVERYWHERE, B EXPLODES
EVERYWHERE. At lam 1, against the joint bank:

  cell   sampled_D (bank)      B_D (bank)
  0      1.30e-10 (9.88e-15)   0.00195 (2.97e-11)
  3      1.52e-08 (1.31e-12)   0.02539 (7.15e-10)
  4/5    3.92e-08 (2.16e-12)   0.03708 (9.86e-10)

  cell   sampled_m (bank)      B_m (bank)
  0      -0.0245 (-0.0516)     5.544 (0.0838)
  4/5    -0.0881 (-0.1744)     4.477 (0.3259)

B is priced by the certificate from the
stencil's derivative bounds — finite
differences over the 13 stencil points of each
cell (centre +- hr, +- hr/2 in r; +- ht,
+- ht/2 in theta; the four diagonals). The
design guarded point values at the samples
(33 points) and at the target patch (35
points: R7 x TH5, the radial stencil radii at
five thetas). The stencil's ANGULAR points —
theta = centre +- 0.0125 pi / 0.025 pi, twelve
of the thirteen points of every cell — were
never design points, and no row anywhere
priced an UPPER band on D3n. The carrier's
j0 steps make the stress block's angular
response stiff: the margin's and D3n's
theta-slopes inside the cells are what B
measures, and they grew x14-x37,600 while the
levels improved. floor_D (set at cells 4/5)
went to -0.03708; floor_proper (set at cells
0/9 by the m leg: sampled_m -0.0245 - B_m
5.544) to -5.56805.

## 7. Reading of the result

Three measured facts, in order of strength.

(1) THE CARRIER PRODUCES AMPLITUDE, ON THE
DECIDING ROUTE. A five-jet level-shift carrier
raises the sampled D3n minimum at the binding
cells x18,136 and satisfies the AMP clause
outright at a defined state; the response is
monotone and smooth in the carrier amplitude
(the lam ladder), so amplitude-holding is a
plateau in amplitude, not a knife-edge. 1077's
iron-down law is thereby scoped: it is a
property of trade-poses in the 12-jet
single-bump space, exactly as its own verdict
hedged — a feasibility construction in the
train space walks straight through it. The
dm-j0 pair that does the work is a mass-
profile level shift across the dip's inner
radii; nothing in the pose family's row set
could express it, because the poses priced
the single bump's jets against B-reduction
rows whose gradients point down the level.

(2) THE OBSTRUCTION HAS MOVED FROM LEVEL TO
VARIATION, AND ITS ADDRESS IS EXACT. What
fails is B, at both legs, at every cell,
driven by stencil points the design did not
sample (the angular stencil) and by the
absence of an upper band on D3n. This is
1049's commitment 3 — "the interval rows in
the read set" — arriving as a measurement:
a construction that holds the certificate's
SAMPLES to a floor while its STENCIL is
unguarded has not posed the certificate as a
construction constraint, only its shadow.
The campaign form is now fully specified by
the failure: design points = the
certificate's full touched-point set for the
zone (per cell the 9 samples + 13 stencil
points; ~150 unique (r, theta) over the row),
D3n in a TWO-SIDED band [1e-08, band-top] at
every touched point (the top is what keeps
the secant/Taylor terms priced), min_margin
guarded at every touched point, and the
B-assembly itself (1053's surrogate
certificate, digit-faithful here) carried as
rows on the design route. Nothing in this
phase's record says that system is
infeasible; the point-value half of it is
already solved by a 5-jet carrier whose
variation is the whole remaining problem.

(3) THE INSTRUMENT LESSONS ARE BANKED WITH
NUMBERS. FD Jacobians are void in this
landscape (noise floor ~1e-12..1e-10 in D3n
against ~quadratic onsets in the stiff
channels; section 4) — exact-evaluation
ascent is the validated design instrument at
this scale, and the f64 surrogate certificate
is digit-faithful to the true certificate at
amplitudes >= ~1e-09, so campaign screening
on the f64 route is honest. The margin proxy
(ungated real-part eigenvalue margins) tracks
the true margins at the points where the f64
classification flips (I-1080-1) and is fit
for guard duty on the design route.

SUCCESSOR — THE CERTIFICATE-IN-LOOP CAMPAIGN,
priced from this phase's measured rates (not
charged here): the design row set above
(~150 touched points; two-sided D3n band +
margin guards + surrogate-B rows), solved by
exact-evaluation ascent from THIS phase's
amplitude-first state (its point values are
already right; the campaign's work is
variation reduction, starting inside the
feasible point-value region rather than
outside it). Rates: design v2 spent 300
evaluations / 424 screens on a 67-point row
set in ~14 minutes of wall time; a campaign
at ~1,500 evaluations of a ~150-point set
with per-evaluation surrogate-B assembly
prices at ~6,000 screens, plus ~10 deciding
reads at 183 refined for the ladder and
banking — ~2,000 refined. That is
design-campaign scale, as 1077's coordinator
judged the genus would be; what stage 0
bought is that the campaign now starts from a
state whose amplitude is already held, with
its remaining obstruction named to the
stencil point.

## 8. Incidents

I-1080-1 (anatomy, steering side only): the
anatomy script's first two runs died on
min() over None — five map points (r = 2.66,
theta in [0.4 pi, 0.6 pi]) carry f64
min_margin None (the f64 route's Type-I gate
flips there; that_mp987 reads all five
Type-I, and the true sampled_m is attained at
one of them). Repaired by the ungated
real-part margin proxy in f64_points_ext
(the most-timelike eigenvector's eigenvalue
margins, gate-free), which reads -0.1744 at
the attaining point against the true
-0.1744249225160193. No deciding number was
touched: stage 0 was already banked, and the
proxy appears only in design-side guards,
disclosed wherever used. The crashed runs'
charges (a few screens) stand in the spend
file and in the anatomy mirror's totals.

I-1080-2 (design instrument): the registered
FD/Gauss-Newton solve failed as an
instrument (section 4) and was replaced
under Amendment A1 by exact-evaluation
coordinate ascent before any design-v2
evaluation ran. The failed run's record
(p1080_design.json) stands unedited; its
u* (the zero train) was superseded by
design v2's incumbent as the read list's
design point, under the amendment. No
verdict bar, cap, row, or read-list item
changed under the amendment.

No other incidents. All entry controls passed
on the first attempt; the deciding reads were
each taken once; trial states are reported as
trial states throughout (I-1056-3).

## 9. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B1 + EC-B2) | 0 | 366 |
| anatomy (maps, cut, calibration, collocation) | 9 | 0 |
| design (FD/GN run, I-1080-2) | 58 | 0 |
| design v2 (300 exact evaluations + screening) | 424 | 0 |
| deciding true reads (3) | 0 | 549 |
| **total** | **491 / 10,000** | **915 / 1,000** |

Foreign spend files (1056/1061/1064/1065/
1067/1069/1073/1075/1077) byte-identical at
phase close (md5 in the reads record). No
ledger append was made by this phase. Nothing
here changes 982's standing or Gate-69's
refusal.
