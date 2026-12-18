# Phase 1077 memo — THE AMPLITUDE RE-POSE

Charged at ledger entry 2147 as a stage-0
kill-test under the Intake-62 discipline (caps
3,000 screens + 800 refined). Registration:
`p1077_registration.md`. Records:
`p1077_stage0.json` (entry controls),
`p1077_anatomy.json` (the anatomy at the plateau,
with continuity checks and the cost splits by
weight), `p1077_run_r1.json` (W_S = 30),
`p1077_run_r2.json` (W_S = 100),
`p1077_reads.json` (the deciding true reads,
clause assembly, banking disposition),
`p1077_spend.jsonl` (mirrors: stage0_controls,
anatomy, run_r1, run_r2, read_best_nonstart_of_r2,
read_best_nonstart_of_r1). Verdict: **N3** —
`p1077_verdict.md`. No state banked by this phase;
both 1075 banks stand unedited, and the joint bank
remains the zone's standing state.

## 1. What was asked

1075 banked the plateau and, on top of it, a joint
state improving both floors — but the sampled
amplitude at cells 4/5 never rose at any of its 60
evaluated states, and 1075 left one question
explicitly undecided: was the sampled-minimum
hinge at W_S = 10 merely OUTWEIGHED (170:1 by
FLAT at the start), or does the LANDSCAPE ITSELF
iron the minimum down (1069's slope anatomy)?
This phase is the weight ladder that decides it:
1075's joint pose verbatim (SIG + FLAT at
W_F = 10 + SAMP hinge + the re-aimed FENCE guard)
from the PLATEAU bank, at W_S = 30 (run 1) and,
on the registered trigger, W_S = 100 (run 2) —
the only change between the runs being W_S, so
the pair measures the hinge-weight response
cleanly. Banking acceptance was Pareto against
the JOINT bank. Kill question (N1/N2/N3): does
raising the hinge weight bring the amplitude to
a state the deciding route reads as legal?

## 2. Entry controls (p1077_stage0.json)

ALL PASS, first attempt.

- EC-A (REPRODUCTION, uncharged): spec identity
  exact for BOTH banks — spec_at(x_pl) equals
  p1075_spec_ZONE-G.json and spec_at(x_joint)
  equals p1075_spec_ZONE-G_joint.json, parsed-JSON
  equality.
- EC-B1 (REPRODUCTION, diff 0.0): the plateau
  bank's true read through that_mp987 reproduces
  1075's stage-A record EXACTLY — every field
  (0 undefined legs, floor_proper
  -0.77763672037534, floor_D_finite
  -2.869365817517486e-09), per-cell sampled/B at
  cells 4/5 exact (6.44052841329643e-12 /
  6.440528413446472e-12), ratio_D
  446.51714290921734 exact.
- EC-B2 (REPRODUCTION, diff 0.0): the joint bank's
  true read reproduces 1075's banked eval-1 read
  EXACTLY — every field (0 undefined legs,
  floor_proper -0.5003511703973826, floor_D_finite
  -9.83690450817624e-10), per-cell sampled/B exact
  (2.15981851019904e-12 / 2.159818510249471e-12),
  ratio_D 456.45051409292154 exact.
- EC-F (spend plumbing): the eight foreign spend
  files (1056/1061/1064/1065/1067/1069/1073/1075)
  byte-identical before and after the controls;
  this phase's own file advanced by exactly 366
  refined / 0 screens (2 x 183). Md5s re-verified
  again at phase close — all eight unchanged.

## 3. The anatomy at the plateau (p1077_anatomy.json)

One AD evaluation at x_pl (96 screens):

- The AD summary reproduces 1075's anatomy
  exactly: floor_D_finite -2.864536737365389e-09,
  floor_m_finite -0.5171921964647723 (the AD
  chain's censored minimum — a statistic),
  floor_proper -inf, 4 AD-undefined (statistic
  only); min_d3n = +6.37692479195624e-14 > 0 at
  all 183 points; 172 veering points.
- CONTINUITY CHECKS vs 1075's anatomy record
  (comparison class): PASS — the difference
  table's pattern (42 rows, 0 pre-flat) exact and
  abs_delta0 within rel 1e-9; dmin0 = {3:
  3.885122866534517e-12, 4: 6.440531294469591e-12,
  5: 6.440531299557758e-12, 6:
  3.885122858545088e-12} within rel 1e-9; the
  SAMP duals and gradient norms within their
  bars. The pose in this phase IS 1075's pose.
- SAMP: the argmin-dual sampled equals the
  certificate's sampled at both binding cells
  (diff 0.0 — the hinge's construction is sound);
  gradient norms 0.03518050671230087 /
  0.03518050671229843 — nonzero at both cells, so
  the STEERING DISPOSITION does not fire: the
  hinge can steer, weakly, and the ladder is a
  genuine test of weight, not of existence.
- FENCE references all positive, as at 1075.
- START COST SPLITS BY WEIGHT (the ladder's
  teeth, measured on this evaluation): at
  W_S = 10 — SIG 62.24 / FLAT 1701.0 / SAMP 99.87
  / FENCE 0.0; at W_S = 30 — SAMP 898.84; at
  W_S = 100 — SAMP 9,987.12, i.e. the hinge
  carries ~85% of the total start cost and
  outweighs FLAT ~5.9:1. If "merely outweighed"
  were the story, the x10 rung is where it dies.

## 4. Run 1 — W_S = 30 (p1077_run_r1.json)

30 evaluations, max_nfev stop (status 0; trial
states reported as trial states, I-1056-3); 0
sentinel/singular evaluations; veering points
115–172 per record. Cost descends 2662.08 ->
987.389 in the run's own (W_S = 30) accounting.
THE AMPLITUDE RECORD: max AD
samp_min_45 over the 29 NON-START evaluations =
2.191814788241145e-12 — BELOW the start's
6.440531294469591e-12. ZERO non-start evaluations
raised the sampled minimum at all; the walk's
late states sit at samp_min_45 ~9.3e-13 with AD
floor_D improved to ~-4.97e-10: at x3 the hinge
is already being spent, not obeyed. TRIGGER T1
(no non-start state >= AMP100_AD =
6.440531294469591e-10) FIRES; TRIGGER T2 (budget:
1,571 screens <= 1,650, 366 refined <= 549)
HOLDS — run 2 runs as registered.

## 5. Run 2 — W_S = 100 (p1077_run_r2.json)

25 evaluations, max_nfev stop (status 0), start
x_pl again with the SAME s_delta scales and
dmin0 references — W_S the only change. 0
sentinel/singular evaluations; veering points
148–172 per record. Cost descends 11,750.36 ->
10,084.20 in the run's own (W_S = 100)
accounting. THE AMPLITUDE RECORD: max AD
samp_min_45 over the 24 NON-START evaluations =
2.378777245983032e-12 — again below the start's,
again with ZERO non-start evaluations above the
start's value. The walk's late plateau (cost
frozen at 10084.2 in the run's accounting) sits
at samp_min_45 ~1.4e-12, AD floor_D ~-5.4e-10,
min_d3n down to ~5e-17 at the near-vacuum point
(an AD statistic; the lex key ranks those states
below the fence-clean ones, as registered).

ACROSS THE LADDER: 53 non-start evaluations at
two weights a factor 3.3 apart (and 1075's 59 at
W_S = 10 before them), and the sampled minimum
at cells 4/5 did not rise at ANY of them. The
hinge-weight response is measured, and it is
flat-to-negative over a 10x weight range.

## 6. True reads and banking (p1077_reads.json)

The registered list disposed two reads (the
reserve rule's capacity after the controls):
(i) first-crossing state — NONE exists in either
run (no state with AD sampled_D >= 1e-08 at both
cells); (ii) best non-start of run 2; (iii) best
non-start of run 1.

TRUE READ, best non-start of run 2 (W_S = 100):
n_undefined_cell_legs 0 (DEFINED);
floor_D_finite -1.0198732876693618e-09;
floor_proper -0.40030730807025916; sampled_D at
cells 4/5 (min) 2.3787766794990917e-12 (the AD
record tracks it to 5.7e-7 relative); ratio_D
429.7385598060306. Clause vector: DEFINED yes;
SAMP no (2.38e-12 < 1e-08); FLOORS_PL yes
(-1.020e-09 >= -2.869e-09 and -0.400 >= -0.778);
AMP100 no (2.38e-12 < 6.44e-10). NOT N1, NOT N2.
BANKING vs the joint bank: floor_proper beats
the joint bank by +0.10004, but floor_D
-1.0198732876693618e-09 REGRESSES against the
joint bank's -9.83690450817624e-10 by 3.62e-11 —
the Pareto test fails on the D floor, so the
state does NOT bank. It is a trial state,
reported as one.

TRUE READ, best non-start of run 1 (W_S = 30):
n_undefined_cell_legs 0 (DEFINED);
floor_D_finite -9.855938224529664e-10;
floor_proper -0.49033726470056904; sampled_D min
2.191814025550918e-12; ratio_D 450.67036936684343.
Clause vector: DEFINED yes; SAMP no; FLOORS_PL
yes; AMP100 no. NOT N1, NOT N2. BANKING vs the
joint bank: floor_proper beats it by +0.01001,
floor_D regresses by 1.90e-12 — a hair — and the
Pareto test fails on the D floor. NOT banked.

Both phase-produced states are legal on the
deciding route and both improve the proper floor
past the standing bank — the pose at raised
weights is finding real floor improvements — and
both pay for them out of the same two accounts
as every predecessor: the sampled amplitude
(x0.34–0.37 of the start's) and, marginally, the
D floor against the joint bank's mark. The best
true-read sampled minimum of the phase remains
the PLATEAU BANK's own 6.44052841329643e-12; no
phase-produced state holds it, let alone raises
it.

## 7. Reading of the result

Three measured facts, in order of strength.

(1) THE HINGE WAS NOT MERELY OUTWEIGHED. At
W_S = 100 the SAMP rows carry ~85% of the start
cost (9,987.12 against FLAT's 1,701.0 and SIG's
62.24) — the hinge outweighs everything else in
the pose combined by ~5.7:1 — and across 24
non-start evaluations the sampled minimum still
never rose above the start's value; the best
the walk found is 0.37x of it. At W_S = 30 the
same shape (0.34x). The weight response across
W_S = 10 / 30 / 100 is flat-to-negative: this
closes the question 1075 left open. Whatever
the joint pose does with a stronger amplitude
hinge, it does not buy amplitude — it spends
the amplitude slightly less slowly while it
buys B.

(2) THE LANDSCAPE IRONS THE MINIMUM — 1069's
SLOPE ANATOMY IS CONFIRMED AT THE AMPLITUDE
LEVEL. The pattern is now measured at three
weights and in three pose genera (1067's floor
pose, 1069's flatness pose, 1075/1077's joint
pose): every direction that reduces B at cells
4/5 descends the D3n profile's level as it
flattens it, and the sampled minimum — the
profile's floor at the binding cells — is spent
at a factor (x0.335 at 1075's eval 1; x0.34 /
x0.37 here) that tracks the B gain (x0.343)
almost exactly. The minimum sits on a slope the
pose cannot climb because the pose's only
amplitude instrument is a hinge on the same
profile whose level its other rows are
lowering. This is a property of the pose family
in the 12-jet space at this zone, stated at
kill-test strength: it does not say amplitude
is unattainable by construction — 1069's run-1
evaluation 30 showed a 10.9x amplitude corner
exists somewhere in the landscape (at a state
that blew up a difference tenfold) — it says
the hinge-in-a-trade instrument cannot reach
it from here.

(3) THE OBSTRUCTION IS AMPLITUDE ALONE, AND IT
IS NOW FULLY ISOLATED. Of the deciding clauses,
DEFINED, FLOORS_PL (both floors, against the
plateau) pass at phase-produced states at both
weights; the joint bank already carries floor_D
-9.84e-10 and floor_proper -0.500 with B_D at
the binding cells down to 9.86e-10. The single
surviving gap is the sampled amplitude: the
certificate needs sampled_D >= 1.098e-08 at the
joint bank's B_D; the best banked sampled is
the plateau's 6.44e-12 — a ~1,553x rise — and
no pose in the family moves it in the right
direction at all.

SUCCESSOR — COMMITMENT 8's CONTINUOUS CARRIER,
RE-PRICED AGAINST THE PURE AMPLITUDE PROBLEM
(per the N3 verdict's charge and entry 2145).
What it must do is no longer "fix a fence" or
"hold definedness" — those are solved — it must
PRODUCE amplitude: a construction whose D3n
profile at cells 4/5 is built to a positive
floor (sampled_D >= ~1.1e-08 at the binding
cells, with B_D held at or below the joint
bank's 9.86e-10 and the floors at or above the
joint bank's), rather than a pose that trades
sampled against B after the fact. Three pose
genera and a 10x weight ladder now bound what
kill-test-scale poses can do here: the carrier
is a CONSTRUCTION change, priced at
design-campaign scale — its first registration
must pose the sampled floor as a
construction-level constraint (equality-class,
in the 1048/1054 by-construction lineage's
form), carry the certificate in-loop, and be
sized by its own registration; the kill-test
envelope (~3,000 screens + ~800 refined) is
excluded as its scale by the measurements
above, and no honest smaller price is on this
record. The Type-II scope question (entry 2140)
is untouched by anything here: every deciding
read is Type-I.

## 8. Incidents

None. All entry controls passed on the first
attempt; the SAMP consistency check held (diff
0.0); the continuity checks passed; both runs
ended on their registered max_nfev stops with no
guard intervention, no sentinel or singular
evaluation in 55, and no deciding read repeated
or lost. Trial states are reported as trial
states throughout (I-1056-3). No registration
amendment was needed: the run-2 trigger was
written over non-start states (entry 2147's
lesson) and fired exactly as registered.

## 9. Spend

| stage | screens | refined |
|---|---|---|
| entry controls (EC-B1 + EC-B2) | 0 | 366 |
| anatomy (1 AD eval) | 96 | 0 |
| run 1 (30 evals, W_S = 30) | 1,475 | 0 |
| run 2 (25 evals, W_S = 100) | 1,237 | 0 |
| true reads (2) | 0 | 366 |
| **total** | **2,808 / 3,000** | **732 / 800** |

Foreign spend files (1056/1061/1064/1065/1067/
1069/1073/1075) byte-identical at phase close
(md5 in section 2 of p1077_stage0.json,
re-verified). No ledger append was made by this
phase. Nothing here changes 982's standing or
Gate-69's refusal.
