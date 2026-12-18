# Phase 1084 — THE SECOND DECADE — memo

VERDICT: U1. The one-scale law survived its
second decade, and the decade crossed the bar.
Continued from 1082's exported state with the
difference table re-taken there and the hinge
driven to 0.1 x the new magnitudes (0.01 x 1082's
start magnitudes), the descent again scaled the
whole D3n profile down uniformly: B_D fell
x0.1035-0.1118 and sampled_D x0.1054-0.1101 at
EVERY cell, the ratio B/sampled moved by at most
2.1% at any cell (cells 1/8: 473.70 -> 477.12),
and floor_D improved by the common factor to
-6.943061650020158e-10 — past the joint bank's
-9.83690450817624e-10 — while the proper floor
improved alongside to -0.0004637862470357366
with 0 undefined legs. The witness state (run
evaluation 3) is BANKED as
p1084_spec_ZONE-G_farside_flat2.json. It beats
the standing bank on both floors at once
(floor_D 1.417x closer to zero; floor_proper
1078.8x). It does NOT certify (n_certified 0,
floor_D still negative): what crossed is the
registered clause set, and what remains is the
amplitude problem, which the scale-down provably
does not touch.

## Entry controls (all pass; p1084_stage0.json)

- EC-A (REPRODUCTION, uncharged): X_START ==
  1082's reads record == its run history eval 9,
  exactly; spec_at(X_START) == the exported
  trade spec, exact parsed-JSON equality.
- EC-1 (REPRODUCTION, diff 0.0): the true read
  at the start reproduces 1082's eval-9 record
  digit-exact (0 undefined; floor_proper
  -0.001436802855922931; floor_D_finite
  -6.302880364260535e-09), and the per-cell
  D-leg table with it (zone-max B_D =
  6.316214076573798e-09 at cells 1/8; RATIO18 =
  473.70259145993947).
- EC-2 (COMPARISON): the joint bank's re-read is
  digit-identical to 1075's banked record on
  every field — stronger than every registered
  bar.
- EC-F: twelve foreign spend files
  byte-identical across the controls; own
  advance exactly 366 refined / 0 screens. At
  close, every foreign spend file's mtime
  precedes this phase's first write; the
  phase's own file is the only one that
  advanced after stage 0.

## Anatomy at the start (p1084_anatomy.json)

One AD evaluation at the new start. AD summary
vs EC-1's true read: floor_D agreement 5.7e-16,
floor_proper 1.2e-11 — the surrogate tracks the
deciding route at this address, and the AD
record reproduces 1082's eval-9 surrogate record
digit-for-digit (floor_D -6.302879798497732e-09,
min_d3n 4.0339465345140527e-13, B_D_max_AD
6.316213510811208e-09), as it must: the anatomy
evaluates the same state through the same chain.
B_D decomposition at the attaining cells 1/8:
TAY-dominated; the recomputed B matches the cert
B to 0.0. THE DIFFERENCE TABLE, RE-TAKEN: 210
differences (10 cells x 21), 0 pre-flat rows, all
210 kept — these are the second decade's scales.
GUARD rows: 0 active, min cell-leg floor
-0.001437 (the pose at the start is SIG + FLAT,
as registered). Start costs: SIG 55.01 / FLAT
8505.0 / GUARD 0.0 — the FLAT family carries the
start cost (210 rows at residual -0.9 x W_F =
10), as in 1082. min_d3n = 4.034e-13 > 0; 92 of
183 points below T_D3N (the SIG rows active at
the start — the same count as at 1082's eval 9).

## The run in order (p1084_run_r1.json)

SIG (183, weight 1) + FLAT (210, W_F = 10,
kappa = 0.1 on the re-taken table) + GUARD (20,
W_G = 10, G = -0.01, S_G = 5e-3), TRF,
max_nfev 60, from the start; 618 screens. THE
SOLVER STOPPED AT 12 EVALUATIONS: ftol
termination (status 2) — the cost stalled at
81.3401 with relative reductions below ftol =
1e-12 over the last steps. (1082's run consumed
all 60; the difference is a fact of this basin,
recorded here, not an incident: no deciding read
was repeated or lost, and trial states are
reported as trial states.) 0 sentinel
evaluations; the guard rows NEVER activated (the
proper floor rose away from the guard from the
first step); 0 AD-undefined evaluations. The
walk in brief (AD statistics):

- eval 0 (the start): cost 8560 — floor_D
  -6.303e-09, Bmax 6.316e-09, flat_mean_rel 1.0,
  min_d3n 4.034e-13.
- eval 1: cost 502 — floor_D -1.910e-09, Bmax
  1.914e-09, floor_m -0.000791, flat_mean_rel
  0.303, min_d3n 1.223e-13. The first step
  already cuts B 3.3x and improves BOTH floors
  (1079/1082's negative-cost exchange, again).
- eval 2: cost 92.6 — floor_D -8.689e-10 (past
  the D-S1 bar already on the AD route), Bmax
  8.708e-10, flat_mean_rel 0.136.
- eval 3 (THE BEST, lex key): floor_D
  -6.943061456054073e-10 AD, Bmax
  6.957643962181722e-10, floor_m -0.000464,
  flat_mean_rel 0.106, min_d3n 4.253e-14.
- evals 4-11: the basin — cost 81.34 pinned,
  floor_D (AD) -7.00e-10..-7.20e-10, Bmax
  7.02e-10..7.22e-10, flat_mean_rel ->
  0.10046 (the kappa = 0.1 hinge met in the
  mean; flat_max_rel 0.1202, the hinge's
  residue), floor_m ~ -0.000451, min_d3n ->
  3.13e-14.

The FLAT rows are SATISFIED at the basin, as in
1082: the residual B is the hinge's own residue.
Nothing in the basin is a solver failure; the
pose reached the state it was built to reach by
eval ~3 and the ftol stop certifies only that
the cost stopped moving, which is the basin's
definition.

min_d3n along the walk: 4.03e-13 -> 1.22e-13 ->
5.50e-14 -> 4.25e-14 -> ... -> 3.13e-14 — always
POSITIVE. The D3n fence (U3(b)) was not met at
any evaluated state; but note the direction: the
descent spends min_d3n by ~the same decade it
buys on B (the minimum point's D3n is part of
the profile being scaled). The fence is the next
wall down this road, ~1.1 decades below the
basin at the measured rate.

## The deciding read (p1084_reads.json)

The registered list disposed ONE read: items
(i), (ii) and (iii) all named the same state,
run evaluation 3.

TRUE READ, eval 3 (that_mp987, deciding):
n_undefined_cell_legs 0; floor_proper =
floor_m_finite = -0.0004637862470357366;
floor_D_finite = -6.943061650020158e-10;
zone-max B_D 6.957644156147545e-10; RATIO18 =
477.1226629612073; n_certified 0. Clauses:
DEFINED ✓, BAND-T ✓, GUARD-T ✓, D-MAT ✓
(+5.609e-09, 5.6x the bar), D-S1 ✓ (past the
bank's -9.83690450817624e-10 by 2.894e-10),
B-MAT ✓ (x0.1102 against the halving bar),
RATIO-HELD ✓. U1 fires; the state BANKS as
p1084_spec_ZONE-G_farside_flat2.json (banked
spec verified == spec_at(x) exactly). The AD
record of the same state tracks the true read
to 1.9e-17 (D floor) and 1.3e-12 (proper).

## The mechanism, per-cell (true reads,
## start -> eval 3)

  cell   B_D start      B_D eval 3     x      sampled start   sampled eval 3   ratio start -> eval 3
  0      3.7573812e-09  4.201395e-10   0.112  8.9986815e-12   9.905909e-13     417.55 -> 424.13
  1      6.3162141e-09  6.957644e-10   0.110  1.3333712e-11   1.458251e-12     473.70 -> 477.12
  2      5.8009172e-09  6.294037e-10   0.109  6.2688648e-12   6.664472e-13     925.35 -> 944.42
  3      9.8385734e-10  1.055653e-10   0.107  4.0339465e-13   4.252630e-14     2438.94 -> 2482.35
  4      1.6959882e-09  1.755581e-10   0.104  1.8655300e-12   1.972634e-13     909.12 -> 889.97
  5      1.6959882e-09  1.755581e-10   0.104  1.8655300e-12   1.972634e-13     909.12 -> 889.97
  6      9.8385734e-10  1.055653e-10   0.107  4.0339465e-13   4.252630e-14     2438.94 -> 2482.35
  7      5.8009172e-09  6.294037e-10   0.109  6.2688648e-12   6.664472e-13     925.35 -> 944.42
  8      6.3162141e-09  6.957644e-10   0.110  1.3333712e-11   1.458251e-12     473.70 -> 477.12
  9      3.7573812e-09  4.201395e-10   0.112  8.9986815e-12   9.905909e-13     417.55 -> 424.13

Every cell tells the same story as the first
decade: B and sampled fall by the SAME factor,
x0.104-0.112. THE ONE-SCALE LAW IS A LAW AT THIS
ADDRESS, NOT A FIRST-DECADE ACCIDENT: two
decades, twenty cells, one behaviour — the D3n
profile under this genus's motion is a one-scale
family, its SHAPE (which sets B/sampled) invariant
under the ironing, only its SCALE moving. The
ratio's per-cell moves over the second decade
are -2.1%..+2.1% (cells 1/8 +0.72%), inside the
registered +-25% band everywhere. The floor is
sampled - B = -B(1 - sampled/B); with the ratio
invariant the floor improves by exactly the
common factor, and that is all the descent ever
buys — this decade, the factor was enough: the
start stood 6.41x from the bar and the decade
paid 9.08x on floor_D (6.303e-09 -> 6.943e-10).
The m side rides along: the proper floor IMPROVED
x0.323 (-0.001437 -> -0.000464, attaining at cell
0) — the guard was never needed, never active,
and the exchange remains negative-cost: there is
no trade to price at this address; the proper
floor is not its currency, the ratio is.

## Reading of the result

The far-side D-floor question the lineage posed
at 1079 is DECIDED: posed as a trade (hold the
far side's proper floor, lift its D floor to the
bank's), it closes in three stage-0s — SIG lifted
the D floor 89x-material at negative cost (1079),
FLAT cut B a decade at negative cost (1082), and
the second decade crossed (this phase). The
banked state dominates the standing joint bank on
both floors simultaneously, by 1.417x (D) and
1078.8x (proper). That is the whole of the
claim. What the banked state is NOT: certified.
floor_D remains negative and sampled_D at cells
1/8 is 1.458e-12 against the ~1e-08 amplitude
certification requires — the ratio (~477) is the
wall, exactly as 1077 measured at the plateau and
1082 through B's door: certification needs the
ratio below 1 with sampled >= ~1e-08, a SHAPE
change, and the scale-down is now PROVEN (two
decades, two addresses' worth of cells) not to
change shape.

THE THIRD DECADE IS REFUSED as a successor, on
this evidence (the U2 clause's price-or-refuse
discipline, applied to the road ahead): a third
decade is arithmetically available — the law
predicts floor_D ~ -7e-11 and B ~ 7e-11 — but it
buys nothing any registered bar asks. The D
floor is no longer the far side's deficit
against the bank (it beats it); the binding
deficit is the amplitude/ratio, which two
measured decades move by <= 2.1%; and the
descent's own cost is now visible — min_d3n fell
4.03e-13 -> 3.13e-14 across this phase's walk,
so a third decade walks the profile to
min_d3n ~ 3e-15, at the fence, in the regime
where the mp route's sign read is the only
decider. Spending a stage-0 to re-measure a law
that has now held for two decades, in order to
deepen a floor that is not the binding
constraint, while approaching a fence the
measurement itself does not need to touch, is
refused. The zone's remaining genus is the one
that attacks the profile's SHAPE: commitment 8's
continuous carrier (phase 1080), as the charge
foresaw. The far-side line's banked state is the
carrier's natural graft base when that genus is
priced — it is the best proper floor and the best
D floor the zone holds in one state.

## Incidents

None in execution. 0 sentinel/singular
evaluations in 12; no deciding read was repeated
or lost; the solver stop is ftol termination at
12 evaluations (status 2), reported as such (the
registered max_nfev 60 was not reached; no
convergence is claimed for any solver stop,
I-1056-3). The one design inheritance from 1082
(FLAT at all ten cells) stood as registered; no
amendment was needed.

## Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-1 + EC-2) | 0 | 366 |
| anatomy (1 AD eval) | 96 | 0 |
| run 1 (12 evals, ftol stop) | 618 | 0 |
| true reads (1) | 0 | 183 |
| **total** | **714 / 3,500** | **549 / 1,000** |

Foreign spend files (1056, 1061, 1064, 1065,
1067, 1069, 1073, 1074, 1075, 1077, 1079, 1082)
byte-identical across the entry controls (EC-F)
and untouched thereafter (mtimes at close all
precede this phase's first write); all charged
paths in this phase run through p1084_lib with
the SPEND_CUR rebind applied last, and the
phase's own file is the only one that advanced.
No ledger append was made by this phase. Nothing
here changes 982's standing or Gate-69's refusal.
