# Phase 1069 memo — THE FLATNESS POSE

Charged at ledger entry 2139 as a stage-0 kill-test
under the Intake-62 discipline (caps 12,000 screens
+ 2,000 refined). Registration:
`p1069_registration.md` (with Amendment A1).
Records: `p1069_stage0.json` (entry controls +
stage-A anatomy + the difference table),
`p1069_run_r1.json` / `p1069_run_r2.json` (solve
trajectories with full eval caches),
`p1069_reads.json` (true reads, per-cell detail,
banking disposition), `p1069_anatomy.json` (the
plateau anatomy evaluation). Verdict: **F2** —
`p1069_verdict.md`.

## 1. What was asked

From 1065's banked ZONE-G state (floor_proper
-1.1818589409791715; floor_D_finite
-9.016580530224403e-09 against F = 1e-08, not
certified), pose FLATNESS of D3n's stencil
differences at the binding cells 4/5 as
construction rows alongside the retained signal
rows — attacking the ratio B_D/sampled_D directly
(shrink B without steepening the margin function),
under the pure-Pareto acceptance rule. 1067's
premise: its fattening genus improved the D floor
only by shrinking B at cells 4/5 (9.0206e-09 ->
5.6328e-09) while sampled_D fell and the ratio
ROSE ~800 -> ~3.4e03; certification needs the
ratio below 1 at amplitude >= ~1e-08.

## 2. Entry controls (p1069_stage0.json)

- EC-A: spec_at(x_bank) equals the banked spec
  phase1065/results/p1065_spec_ZONE-G.json EXACTLY
  (parsed-JSON equality). x_bank and the
  normalisation are pinned before any charged read.
- EC-B (REPRODUCTION, diff 0.0): the true read at
  x_bank through that_mp987 reproduces the banked
  record EXACTLY, every field: n_cells 10,
  n_certified 0, n_undefined_cell_legs 0,
  floor_finite = floor_proper = floor_m_finite =
  -1.1818589409791715, floor_D_finite =
  -9.016580530224403e-09. Per-cell legs recorded:
  at cells 4/5 (true route) sampled_D =
  1.1276939952568848e-11, B_D =
  9.02785747017672e-09, ratio_D =
  800.5591506337856 (cell 5 identical to 1e-8
  relative).
- EC-C (COMPARISON, bars: counts exact,
  |dfloor_D| <= 1e-10, |dfloor_proper| <= 1e-04):
  the true read at 1067's best_of_r2 state through
  this phase's copied path reproduces 1067's
  record — the returned record is digit-identical
  at print precision (floor_D_finite
  -5.631095286429142e-09, floor_proper
  -1.1820448049041212, 0 undefined), stronger than
  the comparison bar required. The x_r2 literal was
  verified equal to the disk record before the
  read. At cells 4/5: sampled_D 1.6592585762356317
  e-12, B_D 5.6327545450045084e-09, ratio_D
  3394.74. best_of_r2 was used as a control only,
  never as a start.
- EC-D: the phase1056/1061/1064/1065/1067 spend
  files are byte-identical (md5) before and after
  the controls, and this phase's own file advanced
  by exactly the EC-B + EC-C charges (366 refined,
  0 screens). Md5s re-verified again at phase
  close — all five unchanged.

## 3. Stage A — anatomy at the start (AD chain)

Per-cell floors at x_bank are 1067's table (both
legs bind at the equatorial cells 4/5). New here:

THE B_D DECOMPOSITION at cells 4/5, recomputed
from the same duals by the certificate's own
arithmetic (the recomputation reproduces B to
diff 0.0 at cell 4 and 1.7e-24 at cell 5):
B_D is TAY-DOMINATED — sec = 2.1100936681837907e-09
against SAFETY*tay = 9.020571206344703e-09 = B.
Within tay, two summands carry it: Lr*d_r =
2.1867490920110477e-09 (the r-direction first-
derivative bound) and 0.5*Lrr*d_r^2 =
2.126855892352083e-09 (the r-direction second-
derivative bound); Lrt*d_r*d_t = 1.6503083623748626
e-10; Lt*d_t = 2.63e-11 and 0.5*Ltt*d_t^2 =
5.37e-12 are negligible. The variation that prices
the D floor at the binding cells is the R-DIRECTION
STENCIL VARIATION of D3n — the flatness rows on
the r-stencil differences (r_h, r_h2, rr, rr2) are
the load-bearing ones, as posed.

THE DIFFERENCE TABLE (all 42 rows, recorded in
p1069_stage0.json): 0 pre-flat rows; every row's
gradient norm at the start is positive, and the
dominant component's (tay) rows all steer — the
registration's F3-by-construction clause does not
fire. ratio_start_AD = 799.9129597810985 (the AD
chain's ratio against the true route's 800.559 —
the two routes agree to 8e-04 relative at the
start).

## 4. Stage B — the flatness solve

Pose as registered: SIG rows (183, weight 1) +
FLAT rows (42: per binding cell the 12 secant
grid differences and the 9 stencil difference
combinations the certificate's B is max-composed
from, each hinged toward kappa = 0.1 x its start
magnitude, scale = start magnitude); analytic
Jacobians throughout; TRF, bounds [-1, 1]^12,
tolerances 1e-12. Start cost split (run 1):
SIG 52.67, FLAT 17.01 (42 rows at residual -0.9),
total 69.68.

RUN 1 (W_F = 1, 60 evaluations, max_nfev stop):
the signal rows dominate. Cost falls steadily
69.68 -> ~21.5, but the walk lives mostly in
undefined territory (4-10 undefined legs at 58 of
60 evaluations) and the flatness barely engages:
flat_max_rel (the largest composing difference,
relative to its start) never falls below ~0.70
and ends ~1.06-1.52 — the max difference is
LARGER than at the start at most late states.
Two defined states only: the start, and
evaluation 16 (floor_D -1.199e-08 AD, floor_proper
-2.8336, ratio 1400.1 — worse on everything; its
true read is in section 5). The ratio's one
dramatic AD reading is evaluation 30: ratio_D
48.07 at cells 4/5, with sampled_D UP 10.9x to
1.230607224561857e-10 and B_D down only to
5.916e-09 (cell floor -5.79e-09) — but the state
carries 6 undefined legs, its flat_max_rel is
10.5 (one difference blew up tenfold), and the
zone floor_D is set elsewhere (-1.177e-08). The
amplitude corner exists; it is behind the fence
and it is not flat. No evaluated state is
surrogate-Pareto-clean with ratio_D <= 399.96 —
the registered restart trigger fires.

RUN 2 (W_F = 10, from run 1's lex-best = the
start, per the registered lex key; 60 evaluations,
max_nfev stop): the flatness pressure now bites.
flat_max_rel falls through 0.40 (evaluation 4) to
~0.20-0.25, and from evaluation ~35 the walk pins
on a plateau (cost 65.27 +- 0.01, floor_D ~-2.84
e-09 AD, ratio_D ~440 AD) for the last ~25
evaluations. The plateau's anatomy is section 6.
Defined non-start states: evaluation 4 (0
undefined; floor_D -2.8255200178752117e-09 AD,
floor_proper -1.2398185476013879, ratio 2314.86)
and evaluation 7 (0 undefined; floor_D -2.909e-09
AD, floor_proper -1.2379, ratio 57108.34 — sampled_D
collapsed to 5.09e-14 while B_D held at 2.91e-09:
the amplitude-collapse corner in pure form).
Every other state carries 2-10 undefined legs.

## 5. True reads and banking (p1069_reads.json)

The registered list, disposed in order under the
reserve rule (refined + 200 <= 2,000 throughout):
(i) best of each run under the lex key = the
start in both runs — already read at EC-B, drops
out; (ii) the first surrogate-Pareto-clean state
with ratio_D <= ratio_start_AD/10 = 79.99 — NONE
exists in either run; (iii) under Amendment A1,
the best non-start state of each run: run 1
evaluation 16 and run 2 evaluation 4.

TRUE READ, best non-start of run 1 (that_mp987,
deciding): n_undefined_cell_legs 0;
floor_D_finite = -1.205302558469423e-08;
floor_proper = -2.83373517240366. At cells 4/5:
sampled_D 8.573190287979136e-12, B_D
1.2061598774982189e-08, ratio_D 1406.90; the m
legs there read sampled_m -0.27774, B_m 2.55600.
Worse than the start on every deciding quantity.

TRUE READ, best non-start of run 2 (that_mp987,
deciding): n_undefined_cell_legs 0;
floor_D_finite = -2.8329140947591854e-09
(Δ +6.183666435465218e-09 over EC-B — MATERIAL,
bar 1e-09); floor_proper = -1.2398442310421662
(Δ -5.799e-02 — a regression). At cells 4/5:
sampled_D 1.2211262176972413e-12, B_D
2.8341352209768566e-09, ratio_D 2320.92. The AD
record of the same state (-2.8255200178752117e-09
/ -1.2398185476013879 / 2314.86) tracks it to
7.4e-12 (D), 2.6e-05 (proper), 0.26% (ratio).
Displacement from x_bank is broad and small —
largest components da-j1 +8.21e-06, da-j2
+6.15e-06, sigma-j0 +5.58e-06, dS-j2 -2.86e-06 —
not 1067's single-coordinate nudge.

BANKING: the registered rule is pure Pareto; the
run-2 state regresses the proper floor, so it
does NOT bank. 1065's spec remains the zone's
banked state. The state is fully recorded (x,
surrogate record, true read, per-cell detail) in
p1069_reads.json under tag best_nonstart_of_r2.

VERDICT ASSEMBLY: F1 requires a true read with
ratio_D <= 800.5591506337856/10 = 80.06, both
floors held-or-improved, sampled_D held-or-raised
at both binding cells. No read state qualifies —
both read ratios (1406.90, 2320.92) exceed the
START's, and sampled_D fell at both cells at both
states. F2 requires material motion on true
reads: the run-2 state's floor_D gain
+6.184e-09 >= 1e-09 fires it. **F2.**

## 6. The plateau anatomy (p1069_anatomy.json)

One AD evaluation at run 2's terminal state
(evaluation 59; charged 96 screens, anatomy only,
not a deciding read). The plateau is the flattest
D3n measured at the zone: all 42 composing
differences at cells 4/5 are <= 0.235x their start
magnitudes (worst: the rr2 second difference,
0.235; r_h2 0.172; the largest secant difference
0.154), mean 0.099x — the kappa = 0.1 hinge target
essentially met on average. B_D at cells 4/5 =
2.8709772686598586e-09 (from 9.0206e-09); every
cell's B_D fell (zone-wide: 6.56e-11 at cells 0/9
to 2.87e-09 at 4/5). But sampled_D at cells 4/5
fell with it, to 6.440531294469591e-12, so the
ratio is 445.77 — only 1.8x down from 799.91.

And the plateau is NOT a legal zone state: its 4
undefined legs are the M legs of cells 3, 4, 5, 6
— the equatorial band. Every D leg is defined at
every cell (the D leg is undefined only at a
vacuum stencil point; there are none). The m leg
is undefined where a grid point's margin does not
exist — a non-Type-I point — and the pose as
charged carries no m-side rows: the signal hinge
holds D3n's sign softly at the 183 points, and
the walk traded a few equatorial points below
D3n = 0 to buy the flatness. The classification
fence 1067 met from the floor side ("the descent
direction points into the undefined region") is
met here from the flatness side, and its address
is now exact: the m legs of the four equatorial
cells.

## 7. Reading of the result

Three measured facts, in order of strength.

(1) FLATNESS IS ACHIEVABLE AND B FOLLOWS IT. The
difference pose does what it was built to do:
at W_F = 10 every composing difference at the
binding cells falls to <= 0.235x (mean 0.099x),
and B_D falls 9.02e-09 -> 2.87e-09 — deeper than
1067's genus reached at any state (5.63e-09),
defined or not. The variation bound is not the
wall it appeared to be in 1067; it yields to
direct pressure on its composing quantities.

(2) AT DEFINED STATES, FLATTENING DESCENDS THE
LEVEL. The D3n profile's minimum at cells 4/5
sits on a slope; ironing the slope walks the
whole local profile DOWN toward the low side.
B and sampled fall together, sampled faster:
evaluation 4 (defined, true) B x0.314, sampled
x0.108, ratio x2.90 worse; evaluation 7 is the
limiting caricature (sampled 5.09e-14, ratio
57,108, floor_D still -2.91e-09). The ratio
B/sampled is therefore NOT improved by flatness
alone anywhere the legs stay defined — the genus
trades on the same surface as 1067's, from the
opposite side. Exchanges, both true-read: 1067
paid 1.859e-04 of proper per +3.385e-09 of D
floor (5.5e-05 per 1e-09) with the ratio x4.24
worse; this phase's evaluation 4 paid 5.799e-02
of proper per +6.184e-09 (9.4e-03 per 1e-09,
~170x 1067's rate) with the ratio x2.90 worse.
The D floor CAN be bought at defined states —
at a proper price neither genus escapes, and
never with the ratio.

(3) THE PLATEAU IS FENCED BY THE M LEGS, AT A
KNOWN ADDRESS. The best D state in the zone's
record (B 2.87e-09, differences at the kappa
target) is separated from legality only by the
m legs of cells 3-6. The pose's missing rows are
thereby identified by measurement: m-side guards
at the equatorial cells, and a sampled-minimum
hinge at cells 4/5 to hold the level while the
differences fall — the joint pose 1067's memo
named ("hinged jointly with the sampled minimum,
making B/sampled the steered quantity"), whose
flatness half this phase has now proven out.

Certification arithmetic, restated on this
phase's numbers: floor_D >= F needs sampled_D -
B_D >= 1e-08 at cells 4/5 with all legs defined.
Best defined: (1.22e-12, 2.83e-09). Flattest
overall: (6.44e-12, 2.87e-09) behind the m fence.
The gap is ~4 orders on sampled and ~2.9-3.4
orders on the ratio (800.56 -> below 1); the
ratio must fall while the amplitude RISES ~3
orders — the joint motion neither genus has
posed yet.

Successor genus (named, not charged): THE JOINT
POSE — SIG rows + FLAT rows (this phase's
extraction, unchanged) + a sampled-minimum hinge
at cells 4/5 in 1067's floor-row form with target
>= 1e-08 + m-side guard rows at the equatorial
cells (1064's repaired guard assembly). Priced at
this phase's scale: ~12,000 screens + ~2,000
refined; all machinery in hand. Behind it,
commitment 8's continuous carrier (more covering
centres -> locally flatter D3n per cell, and a
finer grid under the same certificate) stands as
the gap line's remaining genus if the joint pose
also fences — a construction change priced on
1049's design spec at design-campaign scale, not
at kill-test scale.

## 8. Incidents

- I-1069-1 (registration defect, repaired by
  Amendment A1): the true-read list's item (i)
  ranks by ratio_D ahead of the floors, and the
  registered start is always evaluation 0, so in
  both runs item (i) selected the start itself —
  already read at EC-B — and item (ii) was empty:
  the list as written disposed no deciding read
  of any phase-produced state, which would have
  forced an F3 verdict about the read list rather
  than the landscape. Amendment A1 (filed after
  run 2, before any deciding read of a
  phase-produced state) added item (iii), the
  best non-start state of each run under the same
  lex key. No verdict bar, materiality bar,
  banking rule or cap was changed. The two added
  reads cost 366 refined, inside the reserve rule
  at every step.
- No other incidents. All entry controls passed
  on the first attempt; 0 sentinel/singular
  evaluations in 120 across both runs; no
  deciding read was repeated or lost; both solver
  stops are max_nfev at the registered 60 (trial
  states reported as trial states throughout,
  I-1056-3; no convergence is claimed).

## 9. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B + EC-C) | 0 | 366 |
| stage-A anatomy + problem build | 96 | 0 |
| run 1 (60 evals, W_F = 1) | 2,902 | 0 |
| run 2 (60 evals, W_F = 10) | 2,902 | 0 |
| true reads (2, Amendment A1 list) | 0 | 366 |
| plateau anatomy (1 AD eval) | 96 | 0 |
| **total** | **5,996 / 12,000** | **732 / 2,000** |

Foreign spend files (1056/1061/1064/1065/1067)
byte-identical at phase close (md5 in section 2,
re-verified). No ledger append was made by this
phase. Nothing here changes 982's standing or
Gate-69's refusal.
