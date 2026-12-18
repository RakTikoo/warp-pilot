# Phase 1067 memo — THE ZONE-G FATTENING

Charged at ledger entry 2137 as a stage-0 kill-test
under the Intake-62 discipline (caps 12,000 screens
+ 2,000 refined). Registration:
`p1067_registration.md` (no amendments). Records:
`p1067_stage0.json` (entry controls + stage-A
anatomy), `p1067_run_r1.json` / `p1067_run_r2.json`
(solve trajectories with full eval caches),
`p1067_reads.json` (true reads, per-cell detail,
banking disposition). Verdict: **Z2** —
`p1067_verdict.md`.

## 1. What was asked

From 1065's banked ZONE-G state — the first state
at the gap whose true read carries floor_proper
FINITE with 0 undefined legs (floor_proper
-1.1818589409791715; floor_D_finite
-9.016580530224403e-09 against F = 1e-08, not
certified) — fatten the margins with the D3n signal
rows retained in the pose, every acceptance decided
by true reads, every accepted state holding 0
undefined legs. Targets in order: (1) floor_D
through F to the certified side; (2) floor_proper
worked up from -1.18 toward 0.

## 2. Entry controls (p1067_stage0.json)

- EC-A: spec_at(x_bank) equals the banked spec
  phase1065/results/p1065_spec_ZONE-G.json EXACTLY
  (parsed-JSON equality). x_bank and the
  normalisation are pinned before any charged read.
- EC-B: the true read at x_bank through that_mp987
  reproduces the banked record EXACTLY, every
  field: n_cells 10, n_certified 0,
  n_undefined_cell_legs 0, floor_finite =
  floor_proper = floor_m_finite =
  -1.1818589409791715, floor_D_finite =
  -9.016580530224403e-09. Diff 0.0.
- EC-C: the phase1056/1061/1064/1065 spend files
  are byte-identical (md5) before and after the
  controls, and this phase's own file advanced by
  exactly the EC-B charge (183 refined, 0 screens).
  Md5s re-verified again at phase close:
  f7a50513cf4948d87d13e23c0d612d74 /
  056d496afb0e4a2862ee75f94ea007f2 /
  933c2fb21e2c850b40b463222cc12650 /
  cb35a4af71109e8dfdcc72a58ae47995 — all unchanged.

## 3. Stage A — anatomy at the start (AD chain)

Per-cell floors at x_bank (sampled / B / floor);
the zone is theta-symmetric (cells pair 0/9, 1/8,
2/7, 3/6, 4/5):

| cell | m sampled | m B | m floor | D sampled | D B | D floor |
|---|---|---|---|---|---|---|
| 0/9 | -0.045605 | 0.255594 | -0.301198 | 9.70e-15 | 5.378e-11 | -5.377e-11 |
| 1/8 | -0.075649 | 0.409602 | -0.485251 | 4.01e-14 | 2.554e-10 | -2.553e-10 |
| 2/7 | -0.112783 | 0.650307 | -0.763091 | 4.85e-13 | 1.477e-09 | -1.476e-09 |
| 3/6 | -0.142825 | 0.886708 | -1.029533 | 3.50e-12 | 5.076e-09 | -5.073e-09 |
| 4/5 | -0.154300 | 1.027553 | -1.181853 | 1.128e-11 | 9.021e-09 | -9.009e-09 |

Both legs bind at the equatorial cells 4/5. The D
floor is B-BOUND by a factor ~800 (sampled_D
1.13e-11 vs B_D 9.02e-09): certification is a
variation problem before it is an amplitude
problem. The m floor is doubly bound: sampled_m is
already negative (-0.154) AND B_m is 1.028 — even
B_m = 0 would leave the m floor at -0.154. Pose
scales from these measured values: s_D = 1e-08
(= F), s_m = 1.1818531592755825.

## 4. Stage B — the fattening solve

Pose as registered: SIG rows (183, 1065's, weight
1) + DFLOOR rows (10, hinge at F, scale s_D) +
MFLOOR rows (10, hinge at 0, scale s_m); analytic
Jacobians throughout; TRF, bounds [-1, 1]^12,
tolerances 1e-12. Start cost split (run 1):
SIG 52.67, DFLOOR 9.27, MFLOOR 2.41, total 64.34.

RUN 1 (weights 1/1, 34 evaluations, xtol stop):
the first trial step exits the defined region
(min D3n -4.68e-08, 10 undefined legs); the walk
re-enters by evaluation 11 and micro-oscillates
around the start for the remaining evaluations.
ZERO evaluated states beat the start's floor_D;
one beats floor_proper by +1.8e-08 (immaterial by
two orders under the 0.05 bar). At equal weights
the pose is in balance at the start point — the
signal rows' pull toward T_D3n at 141 points
cancels the floor rows'. Stall at entry, exactly
the registered trigger for run 2.

RUN 2 (weights x10 on both stalled families, from
the best evaluated state = the start; 43
evaluations, xtol stop): the floor rows now steer.
After the usual early excursion (10 undefined
legs, floor_D to -6.7e-08), the walk finds the
defined plateau by evaluation 9 and refines it to
surrogate floor_D = -5.624065945701739e-09,
floor_proper = -1.18204291409899 (evaluation 42),
where it pins for the last ~19 evaluations
(+- 1e-13), alternating 0 and 2 undefined legs:
the states with 2 undefined legs read
floor_D_finite -5.6238e-09, marginally better than
any defined state — the descent direction points
into the undefined region and the defined side is
fenced by the classification boundary.

## 5. True reads and banking (p1067_reads.json)

Registered list disposed in order: run 1's best is
the start itself (already read at EC-B); no state
crossed surrogate floor_D >= F; run 2's best was
read. Reserve rule satisfied (183 + 200 <= 2,000).

TRUE READ, best of run 2 (that_mp987, deciding):
n_undefined_cell_legs 0; n_certified 0;
floor_D_finite = -5.631095286429142e-09;
floor_proper = floor_m_finite =
-1.1820448049041212. The surrogate read of the
same state (-5.624065945701739e-09 /
-1.18204291409899) tracks it to 7.0e-12 (D) and
1.9e-06 (proper).

Against EC-B: Δfloor_D = +3.385485243795261e-09
(MATERIAL, bar 1e-09); Δfloor_proper =
-1.858639246497e-04 (a regression). BANKING: the
registered rule is pure Pareto; the state
regresses the proper floor, so it does NOT bank.
1065's spec remains the zone's banked state. The
improved-D state's x, surrogate record, true read
and full per-cell detail are in p1067_reads.json
(tag best_of_r2); its spec is reproducible via
spec_at(x) on the EC-A-verified path.

Per-cell true read at the terminal state (binding
rows; all cells improved on the D leg):

| cell | m sampled | m B | m floor | D sampled | D B | D floor |
|---|---|---|---|---|---|---|
| 0/9 | -0.045617 | 0.255677 | -0.301294 | 3.29e-15 | 4.683e-11 | -4.682e-11 |
| 1/8 | -0.075663 | 0.409701 | -0.485364 | 1.29e-14 | 1.827e-10 | -1.826e-10 |
| 2/7 | -0.112801 | 0.650428 | -0.763229 | 1.47e-13 | 9.027e-10 | -9.026e-10 |
| 3/6 | -0.142845 | 0.886856 | -1.029700 | 1.04e-12 | 3.026e-09 | -3.025e-09 |
| 4/5 | -0.154321 | 1.027720 | -1.182045 | 1.66e-12 | 5.633e-09 | -5.631e-09 |

## 6. Reading of the result

The D floor's +3.385e-09 is a variation-bound
gain: at cells 4/5, B_D fell 9.0206e-09 ->
5.6328e-09 while sampled_D FELL 1.1277e-11 ->
1.6593e-12. The whole motion is one coordinate:
da-j0 +1.6746e-09 (normalised), da-j1 +2.13e-10,
everything else <= 1e-11 — a hairline nudge that
flattens D3n's profile across the equatorial
cells. Every cell's B_D fell with it; the
flattening is zone-wide, monotone in the cells'
distance from the equator.

The same nudge steepens the margin function at
the same cells: B_m +1.66e-04 and sampled_m
-2.1e-05 make the proper floor's -1.859e-04
regression. The trade is mechanical and local:
at cells 4/5 the jets cannot flatten D3n and the
margin simultaneously along this coordinate, and
the plateau shows no second coordinate takes
over — 19 evaluations at the plateau found no
further defined improving step in either run's
weighting.

The certification question is thereby restated
exactly. floor_D >= F needs sampled_D - B_D >=
1e-08 at cells 4/5; the ratio B_D/sampled_D is
~3.4e03 at the terminal state (~800 at the
start): this genus lowers both terms together and
RAISES their ratio. What is needed is the ratio
below 1 at amplitude >= ~1e-08 — D3n nearly
constant across the equatorial cells at a level
four orders above its current minimum. Neither
half suffices alone: B -> 0 leaves sampled_D at
1.66e-12; raising sampled_D along the signal rows
(their target T_D3n = 3.03e-10 is itself below F)
at the current variation ratio leaves the floor
negative. Cell subdivision is likewise not a
certifier: it divides B but not the sampled
deficit.

Successor genus (named, not charged): a FLATNESS
POSE — rows on the stencil differences of D3n at
the binding cells (the exact quantities B is
max-composed from), hinged jointly with the
sampled minimum, making B/sampled the steered
quantity; or the continuous-carrier architecture
of commitment 8 (more covering centres -> locally
flatter D3n per cell). Priced at this phase's
scale: ~12,000 screens + ~2,000 refined, all
machinery in hand. The m floor's problem is
unchanged in kind (sampled_m negative at cells
4/5 with B_m ~ 1.03) and is NOT the binding
constraint on the D target; it prices into the
same successor only if the flatness pose frees
the shared coordinates.

## 7. Incidents

None. All entry controls passed on the first run;
no solver state was singular or assembly-failed in
either run (the registered -100 sentinel fired
only through genuinely undefined legs on excursion
states, as designed); no deciding read was
repeated or lost.

## 8. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B) | 0 | 183 |
| stage-A anatomy + problem build | 96 | 0 |
| run 1 (34 evals + build) | 1,665 | 0 |
| run 2 (43 evals + build) | 2,093 | 0 |
| true read (best of run 2) | 0 | 183 |
| **total** | **3,854 / 12,000** | **366 / 2,000** |

Foreign spend files (1056/1061/1064/1065)
byte-identical at phase close (md5 in §2). No
ledger append was made by this phase. Nothing
here changes 982's standing or Gate-69's refusal.
