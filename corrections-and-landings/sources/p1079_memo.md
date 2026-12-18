# Phase 1079 — THE FAR-SIDE SEED — memo

VERDICT: S2. The D leg lifts materially at the
far-side address under the proper-floor guard —
and the proper floor improves while it happens —
but the lift closes only 89x-material of the
152x the S1 bar needs: floor_D reaches
-6.036e-08 against the joint bank's -9.837e-10.
The measured exchange rate (below) shows the two
floors are NOT in a trade at this address; the
binding obstruction is the variation bound B_D,
the quantity the flatness genus exists to shrink.
The best progress state is exported as a record
(p1079_spec_ZONE-G_farside_trade.json), not
banked. The restart rule does not fire (its
registered trigger — no run-1 PROGRESS read —
is false), so the phase closes on run 1 alone.

## Entry controls (all pass; p1079_stage0.json)

- EC-A (REPRODUCTION, uncharged): X_SEED ==
  p1074_reads.json R5 x == p1074_continuation
  trackA_desc t = -0.3 x, exactly; spec_at
  (X_SEED) == the exported branch spec, exact
  parsed-JSON equality.
- EC-1 (REPRODUCTION, diff 0.0): true read at
  the seed: n_cells 10, n_certified 0,
  n_undefined_cell_legs 0, floor_finite =
  floor_proper = floor_m_finite =
  -0.004805295558645248, floor_D_finite =
  -1.4935087263584642e-07 — digit-exact against
  1074's record. Per-cell (the seed's anatomy
  on the deciding route): BOTH floors are set
  at cells 4/5 — m: sampled -0.00047791,
  B 0.00432739, floor -0.00480530; D: sampled
  2.29388e-10, B 1.49580e-07, floor
  -1.49351e-07. Both floors are B-dominated at
  the seed (the m sampled is only -4.8e-04
  against B_m 4.3e-03; sampled_D is positive
  against B_D 1.5e-07).
- EC-2 (COMPARISON): true read at the joint
  bank's x (loaded from p1075_reads.json
  'banked_x', cross-verified equal to
  p1075_run_r1.json history[1].x): digit-
  identical to 1075's banked record on every
  field, ratio_D 456.45051409292154 exact —
  stronger than every registered bar.
- EC-F: nine foreign spend files byte-identical
  before/after the controls; own advance
  exactly 366 refined / 0 screens.

## Anatomy at the seed (p1079_anatomy.json)

One AD evaluation. AD summary vs EC-1's true
read: floor_proper -0.00480529570701519 (AD) vs
-0.004805295558645248 (true), agreement 1.5e-10;
floor_D -1.4935087226121322e-07 (AD) vs
-1.4935087263584642e-07 (true), agreement
3.7e-16; 0 AD-undefined legs. min_d3n =
2.228e-12 > 0; 132 of 183 points below T_D3N
(the SIG rows active at the start). GUARD rows:
0 active, 0 unformable, min cell-leg floor
-0.0048053 (the pose at the seed is pure SIG,
as registered). Attaining cells (AD): m floor
at cell 5 (floor-dual gradient norm 6.89e04 —
the B_m dual is stiff there); D floor at
cell 4 (gradient norm 10.81). Start costs:
SIG 40.337 / GUARD 0.0.

## Run 1 in order (p1079_run_r1.json)

SIG (183, weight 1) + GUARD (20, W_G = 10,
G = -0.01, S_G = 5e-3), TRF, max_nfev 60, from
the seed; 2,902 screens. The walk in brief:

- eval 0 (the seed): cost 40.337, AD floor_D
  -1.4935e-07, floor_m -0.0048053.
- eval 1: AD floor_D -7.66e-08 at proper
  -0.008..-0.010 band — an early broad step.
- eval 3 (THE BEST): cost 16.03, AD floor_D
  -6.03624796037583e-08, floor_m
  -0.004644734406074019, guard_min -0.0046447,
  min_d3n 3.68e-12, 0 AD-undefined. The lex
  key's best, item (ii)'s max-D guard-held
  state, and the best non-start state are all
  this one evaluation.
- evals 4-52: the walk descends the SIG cost
  toward ~1.9 while pressing the m floor onto
  the guard (floor_m ~-0.0100, 2 guard rows
  active): floor_D REGRESSES to ~-5.5e-07.
  min_d3n rises to ~5e-11 — the point duals
  lift ~24x while the D floor falls: B_D grows
  faster than sampled_D along the SIG descent.
- eval 53: a sentinel-adjacent excursion
  (cost 1.59e08, min_d3n -2.49e-06, 6
  AD-undefined legs) — recorded as a trial
  state, ranked last by the lex key, never
  read.
- evals 54-59: recovery to the guard-pressing
  plateau (cost ~1.89, floor_D ~-5.46e-07).

## The deciding read (p1079_reads.json)

One phase-produced true read (the read list's
three items named the same state; 183 refined):

best_of_r1 (eval 3): 0 undefined legs;
floor_proper -0.004644734289559618 (GUARD-T,
and +1.606e-04 BETTER than the seed);
floor_D_finite -6.036249723083342e-08 (D-MAT:
+8.899e-08 = 89x the material bar; D-S1 fails
by 61.4x); n_certified 0. PROGRESS — exported
as p1079_spec_ZONE-G_farside_trade.json.

Mechanism, per-cell (true reads, seed ->
eval 3): at the old binding cells 4/5, B_D fell
1.49580e-07 -> 1.76953e-08 (x0.118) and B_m fell
0.00432739 -> 0.00240070 (x0.555), while
sampled_D there fell 2.294e-10 -> 1.856e-11 and
sampled_m fell -0.000478 -> -0.000569. Both
floors' attaining cells moved (D to cells 1/8:
sampled 1.304e-10, B 6.049e-08; m to cells 0/9:
sampled -0.000671, B 0.003974). The step is a
B-cutting step on both legs at the old address,
bought against sampled values that had slack.

## The exchange rate (banked here, per S2)

AD records, best floor_D per proper-floor band
(the table is on the verdict): the best D of
the run is attained at the BEST proper floor
(the top band, proper -0.00464, above the
seed's own -0.00481). The local exchange rate
at the seed is therefore not a rate at all in
the trade sense: dD/dproper along the improving
step is +8.9e-08 of D per +1.6e-04 of proper —
both positive. Past the best point the rate
reverses sign and steepens: from proper
-0.0046 to -0.0100 (the guard), the best
attainable D falls back to -7.7e-08..-2.1e-07;
past the guard (-0.012 band) to -2.1e-07; at
-0.020, -7.1e-07. Surrendering the proper
floor buys no D anywhere on the far side. What
the guard rows bound in the walk was the m
floor's slide under SIG pressure (2 rows
active on the late plateau, priced at the
registered hinge); what actually binds the D
floor is B_D's growth under point-lifting —
the far side reproduces, at a new address, the
anatomy 1069/1075 mapped at the plateau: the
SIG genus lifts points, the certificate floor
is set by the variation bound, and only the
FLAT genus cuts B.

## Incidents

None in execution. One registered disposition
to record: the restart rule (run 2 at W_G = 3)
does not fire, because run 1 produced a
PROGRESS true read; the phase therefore does
not measure the W_G = 3 point of the guard-
weight response. That is the rule as written,
followed, not a gap in the deciding question:
the kill question (can the D leg lift under
the guard at all) is answered by run 1's read.

## What this prices (not charged)

The far-side B attack: the FLAT genus (1075's
difference rows at the binding cells, verbatim
extraction) transplanted to the far-side
address — start at the exported eval-3 state
(or the seed), the same GUARD rows at W_G = 10,
FLAT at its proven weight — deciding whether
B_D at cells 1/8 (the new attaining cells;
the difference table must be re-taken there,
the 1075 table is cells 4/5) falls the ~61x
the S1 bar needs while the guard holds. At
this phase's measured prices: controls ~366
refined, anatomy ~100 screens, one 60-eval run
~2,900 screens, reads ~550 refined — a stage-0
at ~3,500 screens + ~1,000 refined. Behind it,
1077's amplitude question and commitment 8's
carrier are untouched by anything here.

## Spend

2,998 / 12,000 screens; 549 / 1,200 refined.
Within caps. Foreign spend files (1056, 1061,
1064, 1065, 1067, 1069, 1073, 1074, 1075)
byte-identical across the entry controls
(EC-F); all charged paths in this phase run
through p1079_lib with the SPEND_CUR rebind
applied last, and the phase's own file is the
only one that advanced. No ledger append was
made by this phase.
