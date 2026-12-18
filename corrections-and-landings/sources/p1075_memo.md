# Phase 1075 memo — THE PLATEAU BANKING AND THE
# RE-POSED JOINT POSE

Charged at ledger entry 2145 as a stage-0
kill-test under the Intake-62 discipline (caps
12,000 screens + 2,600 refined). Registration:
`p1075_registration.md`. Records:
`p1075_stage0.json` (entry controls),
`p1075_stageA.json` (the banking verification),
`p1075_anatomy.json` (the stage-B anatomy at the
plateau), `p1075_run_r1.json` (the solve
trajectory with full eval cache),
`p1075_reads.json` (the true read, clause
assembly, banking disposition),
`p1075_spend.jsonl` (mirrors: stage0_controls,
stageA_banking, stageB_anatomy, run_r1,
read_best_nonstart_of_r1). Verdict: **K2** —
`p1075_verdict.md`. Banks: `p1075_spec_ZONE-G
.json` (the plateau; stage A) and
`p1075_spec_ZONE-G_joint.json` (the run-1 eval-1
state; stage B) — the latter is the zone's
standing state at phase close.

## 1. What was asked

Two stages. STAGE A: verify 1069's run-2 plateau
state under a registered read list at deciding
strength and, if it verifies, bank it as the
zone's standing state (it entered 1073 as a
control and Pareto-dominated 1065's bank on the
deciding route, but was never banked). STAGE B:
re-pose the joint pose from the banked plateau —
(i) the D3n signal rows, (ii) 1069's flatness
rows at the engaged weight (W_F = 10), (iii) the
sampled-minimum hinge >= 1e-08 at cells 4/5,
(iv) the M-guard RE-AIMED at the D3n-sign fence
the deciding route itself uses — with read lists
that include AD-undefined states with positive
D3n profiles (definedness is read on the mp route
only, entries 2134/2145), pure-Pareto acceptance
against the NEW bank, every acceptance decided
by true reads. Kill question (K1/K2/K3): can the
joint pose, from the plateau, hold a defined
state at sampled_D >= 1e-08 at cells 4/5 while
the D floor rises materially and the proper
floor holds?

## 2. Entry controls (p1075_stage0.json)

- EC-A (REPRODUCTION, uncharged): spec_at(x_bank)
  equals phase1065/results/p1065_spec_ZONE-G.json
  exactly (parsed-JSON equality). PASS.
- EC-B (REPRODUCTION, diff 0.0): 1065's banked
  true read reproduced EXACTLY through
  that_mp987, every field (n_cells 10,
  n_certified 0, n_undefined 0, floors
  -1.1818589409791715 / -9.016580530224403e-09),
  per-cell legs at cells 4/5 exact (sampled_D
  1.1276939952568848e-11 / 1.1276939952831672e-11;
  B_D cell 4 9.02785747017672e-09; ratio_D
  800.5591506337856). PASS.
- EC-P (COMPARISON, registered bars): the
  plateau state (x verified equal to
  p1069_run_r2.json history[59].x before the
  read) read through this phase's copied path
  against 1073's EC-E record — DIGIT-IDENTICAL
  at every field, stronger than every bar:
  n_undefined_cell_legs 0, floor_proper
  -0.77763672037534, floor_D_finite
  -2.869365817517486e-09, ratio_D
  446.51714290921734, cells 4/5 sampled/B exact.
  PASS. The plateau's deciding-route record is
  now reproduced by three independent phase
  paths (1073's, and this phase's EC-P and
  stage-A reads — section 3).
- EC-F (spend plumbing): the seven foreign spend
  files (1056/1061/1064/1065/1067/1069/1073)
  byte-identical before and after the controls;
  this phase's own file advanced by exactly 366
  refined / 0 screens (2 x 183). PASS. Md5s
  re-verified again at phase close — all seven
  unchanged. Phase 1074's files were neither
  read nor md5'd (sequencing note).

## 3. Stage A — the banking verification

A fresh true read at x_pl under the registered
read list (p1075_stageA.json) passes all six
checks: (a) n_undefined_cell_legs == 0; (b)
floor_proper -0.77763672037534 (bar 1e-04);
(c) floor_D_finite -2.869365817517486e-09 (bar
1e-10); (d) floor_m_finite -0.77763672037534;
(e) cells-4/5 sampled 6.44052841329643e-12 /
6.440528413446472e-12 (the zone's sampled
minimum 6.44052841329643e-12); (f) ratio_D at
cell 4 = 446.51714290921734. The read is again
digit-identical to 1073's record — the
verification is not marginal on any item.

THE PLATEAU BANKS as p1075_spec_ZONE-G.json
(spec_at(x_pl); bank file round-trips to the
same spec, parsed-JSON equality). It supersedes
1065's bank as the zone's standing state (the
old file is untouched). Deltas against 1065's
bank, on the deciding route: floor_D
-9.016580530224403e-09 -> -2.869365817517486e-09
(+6.147214612706917e-09, 6.1x the 1e-09
material bar); floor_proper
-1.1818589409791715 -> -0.77763672037534
(+0.4042222206041315, 8.1x the 0.05 bar);
ratio_D 800.5591506337856 -> 446.51714290921734;
0 undefined legs at both. K3 is excluded: the
dominance was not a control-context artefact.

## 4. Stage-B anatomy at the plateau

One AD evaluation at x_pl (p1075_anatomy.json):

- The AD summary reproduces 1069's plateau
  record exactly: floor_D_finite
  -2.864536737365389e-09 (the D side agrees with
  the true route to 4.8e-12, as in 1073),
  floor_m_finite -0.5171921964647723 (the AD
  chain's censored minimum — a statistic),
  floor_proper -inf, n_undefined_cell_legs 4
  (statistic only). min_d3n =
  +6.37692479195624e-14 > 0: the D3n profile is
  positive at all 183 points; n_below_T 169,
  n_veering_points 172.
- FENCE references (the sampled duals at the
  guard cells): dmin0 = {3:
  3.885122866534517e-12, 4:
  6.440531294469591e-12, 5:
  6.440531299557758e-12, 6:
  3.885122858545088e-12} — all positive, so the
  re-aimed guard's linear regime is well-posed
  at every guarded cell.
- SAMP: the argmin-dual sampled equals the
  certificate's sampled at both binding cells
  (diff 0.0 — the hinge's construction is
  sound); gradient norms 0.03518050671230087 /
  0.03518050671229843 — nonzero, the hinge can
  steer, but the steering per unit jet motion
  is weak (the plateau's argmin points sit at
  [2.65, 1.2566370614359172] and
  [2.65, 1.8849555921538759] — r = 2.65, the
  cells' inner radial edge).
- B_D decomposition at cell 4 (recomputed B =
  2.8709772686598586e-09, diff 0.0 vs cert):
  tay-dominated (SAFETY*tay 2.8709772686598586
  e-09 vs sec 2.1480710327101202e-10); summands
  Lrr_dr2_half 7.787520762993135e-10, Lr_dr
  6.328563526502038e-10, Lrt_dr_dt
  2.2093325376485024e-11, the rest negligible —
  the r-direction stencil variation again, as
  1069 found at the bank.
- Difference table at the plateau: 42 rows, 0
  pre-flat; magnitudes relative to 1069's start
  table <= 0.235x (1069's record, carried in the
  table). The FLAT scales s_delta are the
  plateau's own magnitudes; kappa = 0.1 asks a
  further 10x flattening from here.
- Start residuals (cost split at x_pl): SIG
  62.239 (169 of 183 points below T_D3n), FLAT
  1701.0 (42 rows at residual -9.0 = W_F x
  (kappa - 1), by construction), SAMP 99.871
  (two rows at -9.9887), FENCE 0.0 (the start is
  its own reference). Total 1863.11.
- Steering checks: SAMP gradient nonzero at
  both binding cells (no by-construction
  stall); the flatness dominant-component
  gradients are nonzero at both cells.

## 5. Run 1 — the joint pose from the plateau

W_F = 10, W_S = 10, max_nfev 60, start x_pl.
Solver stop: max_nfev (status 0; trial states
reported as trial states, I-1056-3). Cost
1863.11 -> 186.679. 2,902 screens.

EVALUATION 1 IS THE RUN. The solver's first
step (displacement: max component 1.03e-04 at
dm-j1; broad — nine components above 1e-6)
lands at cost 268.96 with: min_d3n
+1.0105153826660055e-14 (fence-clean), AD
floor_D -9.833777391067002e-10, AD samp_min_45
2.159819278970495e-12, flat_max_rel 0.349
(differences down to <= 0.349x of plateau
magnitudes in one step), FENCE residuals
-0.663 (cell 3), -0.665 (cells 4/5), -0.663
(cell 6) — the walk spent two-thirds of the
start's fence distance at every guarded cell,
priced linearly, and crossed nothing. Its true
read is section 6.

THE REST OF THE RUN NEVER RECOVERS IT. Only 2
of 60 evaluations are fence-clean (min_d3n >
0): evals 0 and 1. From eval ~35 the walk pins
on a plateau of its own (cost 186.679 +-
0.001) whose states carry min_d3n ~
-3.724e-15 — a hairline fence crossing, at the
zone's near-vacuum min-D3n point (the plateau's
own argmin, +6.38e-14 at the start; NOT one of
the guarded cells 3-6 — the FENCE rows guard
the equatorial minima, and the SIG hinge prices
a point at -3.7e-15 at ~0.5 of cost, which the
walk finds cheap) — with samp_min_45 degraded
to 1.17e-12 and AD floor_D -5.18e-10. Under the
re-based lex key every one of those states
ranks below eval 1 on the first slot, as
registered: the key's fence slot is doing
exactly the work entry 2145 assigned it.

MAX AD samp_min_45 OVER ALL 60 EVALUATIONS =
6.440531294469591e-12 — THE START'S OWN VALUE.
The sampled minimum at cells 4/5 did not rise
at any evaluated state. The SAMP cost never
moved (99.87 at the start, 99.96 at eval 1,
~99.9x at the terminal plateau): the hinge's
target is ~3.2 orders above every sampled value
the walk visited, and the directions the walk
did find (section 6) trade sampled DOWN. This
is 1069's fact (2) from the third side: the
D3n profile's minimum at cells 4/5 sits on a
slope, and every B-reducing direction found so
far irons the profile down as it flattens it.

RESTART RULE — disposition and a drafting
observation. The registered trigger (no
evaluated state fence-held AND samp-held) does
not fire: eval 0, the start itself, is an
evaluated state and is fence-held and samp-held
at itself by construction, so the trigger as
drafted — here and in 1073's identical form —
is trivially satisfied by the start and can
never fire. This is recorded as a DRAFTING
OBSERVATION, not an execution incident: the
disposition follows the registration as written
(no bar is moved after the run is seen), no
verdict clause depends on run 2's existence
(the read list disposed its deciding read of
the run's best non-start state), and the
W_S x3 re-pose the restart would have run
stands priced in the successor (section 7)
instead. A future registration should write the
trigger over NON-START states.

## 6. True reads and banking (p1075_reads.json)

The registered list disposed one read:
(i) best of run 1 under the lex key = the start
(plateau) — already read at stage A, drops out;
(ii) first SAMP-crossing state (AD sampled_D >=
1e-08 at both cells with min_d3n > 0) — NONE
exists; (iii) best non-start of run 1 = eval 1.

TRUE READ, eval 1 (that_mp987, deciding):
n_undefined_cell_legs 0; floor_D_finite
-9.83690450817624e-10 (the AD record tracks it
to 3.1e-13); floor_proper = floor_m_finite
-0.5003511703973826 (the AD chain reads this
state as 4-undefined with floor_proper -inf —
the surrogate's definedness count disagreeing
with the deciding route about a state whose
true proper floor is the best in the zone's
record; entry 2145's rule, again); sampled_D
cells 4/5 2.15981851019904e-12 /
2.159818510249471e-12 (AD tracks to 3.6e-7
relative); ratio_D 456.45051409292154.

CLAUSE VECTOR (against the plateau bank):
DEFINED yes; D-MAT yes (-9.83690450817624e-10
>= -1.869365817517486e-09); PROP yes
(-0.5003511703973826 >= -0.77763672037534);
SAMP no (2.16e-12 < 1e-08). NOT K1.

BANKING: the state Pareto-dominates the
plateau bank on the true read (floor_D
+1.885674766699262e-09 = 1.9x material;
floor_proper +0.2772855499779574 = 5.5x
material; 0 undefined), so it BANKS as
p1075_spec_ZONE-G_joint.json. The zone's
standing state at phase close is eval 1; the
plateau bank (p1075_spec_ZONE-G.json) stands
alongside it, unedited.

PER-CELL ANATOMY OF THE IMPROVEMENT (true
route, plateau -> eval 1), cells 4/5: D leg —
sampled 6.44052841329643e-12 ->
2.15981851019904e-12 (x0.335), B
2.875806345930757e-09 -> 9.858502693277596e-10
(x0.343), floor -2.869365817517486e-09 ->
-9.83690450817624e-10. m leg — sampled
-0.1998192496770533 -> -0.1744249225160193, B
0.5778174706982423 -> 0.32592624788133684
(x0.564), floor -0.77763672037534 ->
-0.5003511703973826. Cells 3/6 move the same
way (D floors -1.9391548019967687e-09 ->
-7.132538947518729e-10; m floors
-0.6872396786654494 -> -0.44672743384810754).
The gain is a BOUND gain on both legs — B fell
everywhere the step reached — bought against
the sampled amplitude on the D leg. The
exchange, against 1067's and 1069's: 1067 paid
proper for D at 5.5e-05 per 1e-09 with the
ratio x4.24 worse; 1069's eval 4 paid 9.4e-03
per 1e-09 with the ratio x2.90 worse; this
step GAINS proper (+0.277) alongside D
(+1.886e-09) with the ratio x1.022 worse — the
first step in the zone's record that improves
both floors at once. It does so by spending
the two quantities the K1 vector prices
separately: sampled_D (x0.335) and the fence
distance at cells 3-6 (x0.335 of dmin0 — the
same factor, because at cells 4/5 dmin IS
sampled_D).

## 7. Reading of the result

Three measured facts, in order of strength.

(1) THE PLATEAU IS THE ZONE'S BANKED STATE,
AND THE OBSTRUCTION IS NOW AMPLITUDE ALONE.
Stage A banks 1069's plateau under a
registered read list (three digit-identical
deciding-route reads across two phases), and
stage B banks a further joint improvement on
top of it. Of the kill question's four
clauses, DEFINED, D-MAT and PROP all pass at a
banked state; SAMP fails by ~3.7 orders at the
best read state (2.16e-12 against 1e-08) and
by ~3.2 orders at the best sampled state in
the zone's record (the plateau's own
6.44e-12). 1073 reframed the obstruction from
definedness to margin depth; this phase
narrows it further: the depth that is missing
is specifically the SAMPLED amplitude at cells
4/5 — B at those cells is no longer the larger
term in the floor (9.86e-10 against the 1e-08
the certificate needs added).

(2) THE RE-AIMED FENCE WORKS AS DESIGNED, AND
THE RE-BASED READ LIST WITH IT. 1069's plateau
was produced by a walk that traded equatorial
points into surrogate-undefined territory
because no row priced the true fence. Here the
FENCE rows price distance-to-D3n-zero at the
guarded cells in the start's own units: the
one improving step paid -0.66 of that price and
stayed legal on the deciding route; every
later state that crossed the fence anywhere in
the zone (including outside the guarded cells,
at the near-vacuum point) was ranked out of
the read list by the lex key's first slot, not
by a surrogate count. The eval-1 state is
itself AD-undefined (4 legs, statistic) with a
positive D3n profile — exactly the class entry
2145 required the read lists to include — and
it is the state that banked.

(3) THE AMPLITUDE DOES NOT YIELD TO THIS POSE
AT THESE WEIGHTS. The SAMP hinge at W_S = 10
never engaged: its cost is flat across the
run, its gradient at the start is 0.035, and
no evaluated state raised samp_min_45 at all.
Whether that is a weight problem (the hinge is
outweighed 170:1 by FLAT at the start) or a
landscape fact (1069's slope anatomy: the
minimum sits on a slope and B-reducing motion
irons it down) is NOT decided by this phase —
the run as registered cannot separate them,
because the one direction that improved the
floors spent the amplitude at the same x0.335
factor the fence recorded. The honest
statement is the narrower one: at W_S = 10,
with FLAT at its proven weight and the fence
live, the joint pose monetises the trade once
and then fences; the amplitude clause survives
untouched.

SUCCESSOR, PRICED (named, not charged): THE
AMPLITUDE RE-POSE — the joint pose from the
PLATEAU bank (the state carrying the zone's
best sampled minimum, 6.44e-12; the eval-1 bank
starts 3x further from SAMP) with the SAMP
weight raised x3-x10 and FLAT held at W_F = 10,
the FENCE guard retained verbatim: one 60-eval
run ~2,900 screens + anatomy ~96 screens +
~3 true reads ~550 refined — ~3,000 screens +
~800 refined at this phase's scale. Its first
anatomy should also take the B decomposition
at the plateau under the raised weight's
residual split, and its restart rule should be
written over non-start states (section 5).
Behind it, unchanged in position but re-priced
per entry 2145: commitment 8's continuous
carrier, now against a pure amplitude problem
(sampled_D ~6.4e-12 against 1e-08 at the best
banked state) rather than a fence — a
construction change at design-campaign scale,
not kill-test scale. The Type-II scope
question (entry 2140) is untouched by anything
here: the banked states are Type-I-read
throughout.

## 8. Incidents

None in execution. All entry controls passed
on the first attempt; the SAMP consistency
check held (diff 0.0); no deciding read was
repeated or lost; the solver stop is the
registered max_nfev (trial states reported as
trial states throughout, I-1056-3). One
registration-drafting observation (the restart
trigger's trivial satisfaction by eval 0) is
recorded in section 5 with the registered
disposition followed and no bar moved.

## 9. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B + EC-P) | 0 | 366 |
| stage A (banking verification) | 0 | 183 |
| stage-B anatomy (1 AD eval) | 96 | 0 |
| run 1 (60 evals, W_F = W_S = 10) | 2,902 | 0 |
| true reads (1) | 0 | 183 |
| **total** | **2,998 / 12,000** | **732 / 2,600** |

Foreign spend files (1056/1061/1064/1065/1067/
1069/1073) byte-identical at phase close (md5
in section 2 of p1075_stage0.json, re-verified).
No ledger append was made by this phase.
Nothing here changes 982's standing or Gate-69's
refusal.
