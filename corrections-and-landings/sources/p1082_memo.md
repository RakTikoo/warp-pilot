# Phase 1082 — THE FLAT TRANSPLANT — memo

VERDICT: T2. Transplanted to the far-side
address, the flatness genus does precisely what
it did at the plateau — it cuts B_D, deeply and
uniformly — and the D floor lifts materially
with the proper floor improving alongside. But
the clause set does not close: floor_D reaches
-6.303e-09 against the S1 bar -9.837e-10. The
reason is measured, per-cell, on the deciding
route: the transplant's step is a uniform
scale-down of the whole D3n profile. B and
sampled fall by the same factor (~x0.104) at
every cell, so the ratio B/sampled — the
quantity certification actually turns on — does
not move (464 -> 474 at the attaining cells).
The witness state is exported as a record
(p1082_spec_ZONE-G_farside_flat_trade.json),
not banked.

## Entry controls (all pass; p1082_stage0.json)

- EC-A (REPRODUCTION, uncharged): X_START ==
  1079's reads record == its run history eval 3,
  exactly; spec_at(X_START) == the exported
  trade spec, exact parsed-JSON equality.
- EC-1 (REPRODUCTION, diff 0.0): the true read
  at the start reproduces 1079's best_of_r1
  record digit-exact (0 undefined; floor_proper
  -0.004644734289559618; floor_D_finite
  -6.036249723083342e-08), and the per-cell B_D
  table with it (zone-max 6.049287878894903e-08
  at cells 1/8).
- EC-2 (COMPARISON): the joint bank's re-read is
  digit-identical to 1075's banked record on
  every field — stronger than every registered
  bar.
- EC-F: eleven foreign spend files
  byte-identical across the controls; own
  advance exactly 366 refined / 0 screens. At
  close, every foreign spend file's mtime
  precedes this phase's first write; the
  phase's own file is the only one that
  advanced after stage 0.

## Anatomy at the start (p1082_anatomy.json)

One AD evaluation. AD summary vs EC-1's true
read: floor_D agreement 1.8e-14, floor_proper
1.2e-10 — the surrogate tracks the deciding
route at this address. B_D decomposition at the
attaining cells 1/8: TAY-dominated; the
recomputed B matches the cert B to 1.3e-23.
THE DIFFERENCE TABLE: 210 differences (10 cells
x 21), 0 pre-flat rows, all 210 kept. GUARD
rows: 0 active, min cell-leg floor -0.004645
(the pose at the start is SIG + FLAT, as
registered). Start costs: SIG 16.03 / FLAT
8505.0 / GUARD 0.0 — the FLAT family carries
the start cost (210 rows at residual -0.9 x
W_F = 10), as the registration anticipated.
min_d3n = 3.678e-12 > 0; 92 of 183 points
below T_D3N (the SIG rows active at the start).

DESIGN DECISION recorded on the registration's
face: FLAT rows were posed at ALL TEN cells,
not only the attaining pair 1/8 named in 1079's
pricing note. EC-1's per-cell table shows the
far-side D floor is a band (cells 2/7 attain
within 10% of 1/8; six cells carry B_D >=
3.6e-08); a two-cell pose would have left
floor_D re-binding at 2/7 after a 10% gain and
made B-MAT structurally unpassable (zone-max
B_D >= 5.46e-08 no matter what happens at 1/8),
failing the registration's own extremes check.

## The run in order (p1082_run_r1.json)

SIG (183, weight 1) + FLAT (210, W_F = 10,
kappa = 0.1) + GUARD (20, W_G = 10, G = -0.01,
S_G = 5e-3), TRF, max_nfev 60, from the start;
2,902 screens. 0 sentinel evaluations; the
guard rows NEVER activated (the proper floor
rose away from the guard from the first step);
every evaluated state is band class 0 on the AD
statistics; 0 AD-undefined evaluations. The
walk in brief:

- eval 0 (the start): cost 8521 (AD floor_D
  -6.036e-08, Bmax 6.049e-08, flat_max_rel 1.0).
- eval 1: cost 475 — floor_D -1.837e-08, Bmax
  1.841e-08, floor_m -0.002558, flat_max_rel
  0.306. The first step already cuts B 3.3x
  and improves BOTH floors.
- eval 2: cost 67.8 — floor_D -8.393e-09, Bmax
  8.411e-09, floor_m -0.001715, flat_max_rel
  0.145.
- eval 3: floor_D -6.681e-09, Bmax 6.696e-09,
  flat_mean_rel 0.107 — the hinge target
  essentially met.
- eval 9 (THE BEST, lex key): floor_D
  -6.302879798497732e-09 AD, Bmax
  6.316213510811208e-09, floor_m -0.0014368.
- evals 10-59: a flat basin — cost ~56-74,
  floor_D (AD) between -6.30e-09 and -6.68e-09,
  Bmax 6.3-6.6e-09, flat_mean_rel ~0.093-0.113
  (pinned at the kappa = 0.1 hinge), floor_m
  -0.00135..-0.00151. The solver stop is
  max_nfev at the registered 60 (a trial state,
  reported as such; no convergence claimed).

The FLAT rows are SATISFIED at the basin:
flat_mean_rel ~ 0.0996 ~ kappa. The residual B
is the hinge's own residue — B is composed of
the differences, and the differences are
pinned at 0.1x their start magnitudes by the
hinge's design. Nothing in the basin is a
solver failure; the pose reached the state it
was built to reach by eval ~3 and stayed
there.

## The deciding read (p1082_reads.json)

The registered list disposed ONE read: items
(i), (ii) and (iii) all named the same state,
run evaluation 9.

TRUE READ, eval 9 (that_mp987, deciding):
n_undefined_cell_legs 0; floor_proper =
floor_m_finite = -0.001436802855922931;
floor_D_finite = -6.302880364260535e-09;
zone-max B_D 6.316214076573798e-09;
n_certified 0. Clauses: DEFINED ✓, BAND-T ✓,
GUARD-T ✓, D-MAT ✓ (+5.406e-08, 54.1x the
bar), D-S1 ✗ (6.41x short), B-MAT ✓ (x0.1044
against the halving bar). PROGRESS ✓; the T2
witness fires; T1 does not. The state is
EXPORTED as p1082_spec_ZONE-G_farside_flat_
trade.json — a record, not a bank. The AD
record of the same state tracks the true read
to 5.7e-16 (D floor) and 1.2e-10 (proper).

## The mechanism, per-cell (true reads,
## start -> eval 9)

  cell   B_D start      B_D eval 9     x      sampled start   sampled eval 9
  0      3.6482042e-08  3.7573837e-09  0.103  8.8277283e-11   8.9986800e-12
  1      6.0492879e-08  6.3162141e-09  0.104  1.3038156e-10   1.3333700e-11
  2      5.4622188e-08  5.8009200e-09  0.106  5.9988797e-11   6.2688600e-12
  3      8.4311140e-09  9.8385700e-10  0.117  3.6780857e-12   4.0339500e-13
  4      1.7695324e-08  1.6959900e-09  0.096  1.8556381e-11   1.8655300e-12
  5      1.7695324e-08  1.6959900e-09  0.096  1.8556381e-11   1.8655300e-12
  6      8.4311140e-09  9.8385700e-10  0.117  3.6780857e-12   4.0339500e-13
  7      5.4622188e-08  5.8009200e-09  0.106  5.9988797e-11   6.2688600e-12
  8      6.0492879e-08  6.3162141e-09  0.104  1.3038156e-10   1.3333700e-11
  9      3.6482042e-08  3.7573837e-09  0.103  8.8277283e-11   8.9986800e-12

Every cell tells the same story: B and sampled
fall by the SAME factor, x0.096-0.117. The
D3n profile at the far-side address is, under
this genus's motion, a ONE-SCALE FAMILY:
ironing the stencil differences scales the
whole profile down uniformly. The floor is
sampled - B = -B(1 - sampled/B); with the
ratio invariant (cells 1/8: 464.0 at the start,
473.8 at eval 9 — if anything a hair worse),
the floor improves by exactly the common
factor and by nothing else. The m side rides
along: the proper floor IMPROVED x0.309
(-0.004645 -> -0.001437, attaining at cell 9)
— the guard was never needed, never active.

Two corollaries worth their lines. (1) Cells
3/6 at eval 9 read floor_D = -9.83454e-10 —
within 2.4e-13 of the joint bank's
-9.83690e-10: the equatorial cells essentially
touch the S1 bar; the zone floor is set by
cells 1/8, as at the start. (2) The exchange
rate the T2 clause asks for: at the one
progress step measured on true reads there is
no trade to price — dD/dproper along start ->
eval 9 is +5.406e-08 of D per +3.208e-03 of
proper, both positive (1079's negative-cost
exchange, again). The proper floor is not the
far side's currency at all; the ratio is.

## Reading of the result

The far-side B attack is DECIDED at stage-0
depth, and the answer has two halves. (1) The
FLAT genus transplants perfectly: B_D falls
~9.6x at every cell, the differences reach
their hinge target by eval ~3, no fence is
met (0 undefined legs anywhere in the run —
the m-leg fence of 1069's plateau does not
exist at this address), and both floors
improve together. 1079's diagnosis (B_D's
growth binds; only FLAT cuts B) is confirmed
at the new address. (2) The cut cannot close
the clause set, because at this address B and
sampled are one quantity at two scales: the
profile's SHAPE (which sets B/sampled ~ 470)
is invariant under the ironing, only its
SCALE moves. Certification needs the ratio
below 1 with sampled >= ~1e-08 — a SHAPE
change, i.e. the amplitude problem 1077
measured at the plateau (the landscape irons
the minimum down), now measured at the far
side through B's door: same wall, second
address. The SIG genus (1079) and the FLAT
genus (this phase) have now both moved the
far side's floors by ~an order of magnitude
each, in the same direction, and both stopped
at the ratio.

## What this prices (not charged)

THE KAPPA DESCENT, from the exported eval-9
state: the same pose with the difference table
re-taken at eval 9 and kappa = 0.1 again —
i.e. differences hinged to 0.01x THIS phase's
start magnitudes. The one-scale behaviour, if
it survives a second decade, puts floor_D at
~-6.3e-10 — past the D-S1 bar -9.837e-10, with
the proper floor (which improved under the
first descent) the clause to watch, and
min_d3n (~4.4e-13 AD at eval 9) approaching
the hairline regime where the mp route's sign
read is the decider. If instead the ratio
breaks or the D3n fence appears, the descent
stops being free and that is measured too.
Either way the stage-0 decides whether the
one-scale family is a law or a first-decade
accident. At this phase's measured prices:
controls ~366 refined, anatomy ~100 screens,
one 60-eval run ~2,900 screens, reads ~550
refined — a stage-0 at ~3,500 screens + ~1,000
refined, this phase's own envelope. Behind it:
the SAMP hinge transplanted to the far side
(hold sampled_D up while flattening — never
posed at this address; 1077's plateau result
says the landscape resists, at the plateau),
and commitment 8's continuous carrier (phase
1080), which attacks the profile's shape by
construction rather than by repair.

## Incidents

None in execution. 0 sentinel/singular
evaluations in 60; no deciding read was
repeated or lost; the solver stop is max_nfev
at the registered 60 (trial states reported as
trial states throughout, I-1056-3; no
convergence is claimed). The one design
decision taken at registration (FLAT at all
ten cells, against 1079's two-cell pricing
note) is recorded on the registration's face
with its extremes-check reason.

## Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-1 + EC-2) | 0 | 366 |
| anatomy (1 AD eval) | 96 | 0 |
| run 1 (60 evals) | 2,902 | 0 |
| true reads (1) | 0 | 183 |
| **total** | **2,998 / 3,500** | **549 / 1,000** |

Foreign spend files (1056, 1061, 1064, 1065,
1067, 1069, 1073, 1074, 1075, 1077, 1079)
byte-identical across the entry controls
(EC-F) and untouched thereafter (mtimes at
close all precede this phase's first write);
all charged paths in this phase run through
p1082_lib with the SPEND_CUR rebind applied
last, and the phase's own file is the only one
that advanced. No ledger append was made by
this phase. Nothing here changes 982's
standing or Gate-69's refusal.
