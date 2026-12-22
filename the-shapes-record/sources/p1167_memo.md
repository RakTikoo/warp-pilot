# Phase 1167 memo — THE WILD ARM: NON-BUMP PROFILE AND SCHEDULE RE-POSE KILL-TESTS

**VERDICT: K2 FAIL (GRID footprint strength; slice f64+mp).**
Neither wild arm beat 44/187 by >=25% (stall line >=33/187):
Arm 1 (flat-top profile FT-0.35) reached only **108/187**, and
Arm 2 (denser knots at all 11 slice betas) reached **37/187**
(44 -> 37, a 15.9% fall). The slice approach at this centre
therefore closes across profile and schedule forms as posed.
The footprint guard held in final evaluation (**0/300 bad at
GRID strength**, worst +1.0555846747063067e-07, the invariant
transplant state), centre states clean, near offsets **0/48
bad**, flank clean f64 0/12 and mp +2.2366671446669317e-05,
zero unadjudicated hairline directions; but the slice is not
clean (best-state interiors 22/102 bad at mp over the six
original knot betas, worst mp margin -7372.1929245806705),
evals-to-clean is unmeasured, and depth did not fall (worst
finite margin -7372.19 vs start -5549.91; non-finite states
2 vs start 8). No campaign is priced. Spend
{5 audits / 124,121 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; no guard softened; no pickle.

## Entry controls and resume verification

EC-1166-C-BEST reproduced 1166 Arm C best through 1166's own
`eval_arm('C', perts)` at diff 0.0: bad 44 (39 test + 5
extra), centre_bad 0, score -121550.33399140477, worst finite
-5549.910153449613, non-finite 8, bad-state keys exact.

The first coordinator was killed by an infrastructure
rate-limit throttle mid-search; its driver in fact kept
running and banked through Arm 2 cycle 2 knot 1.025 before a
runtime restart killed it mid-tranche at knot 1.02 (tranche
pre-charged 2,720 screens, 32 evals banked). The resumed
coordinator verified the inherited state before relaunching
(`p1167_resume_verify.json`, charged 374 screens): EC spot
reproduction exact (bad 44, score diff 0.0), and the then-best
Arm 2 state reproduced at bad 39/187 with score diff
-1.46e-11 (summation order, inside the A-1166-1 bar). The
driver then resumed at knot granularity; the interrupted
knot 1.02 tranche was redone with a fresh charge, the
pre-charge standing (incident I-1167-2). Consequently Arm 2
cycle 2's banked `screens_charged` (27,200; 13,600/state)
excludes the pre-kill knot-1.025 tranche and the interrupted
knot-1.02 pre-charge; the true all-in cycle-2 cost is
32,640 screens for 2 states removed (16,320/state). All rates
below quote the all-in figure where they differ.

## Stage 0 and gate disposition (inherited, banked)

Own-PoseJets bump-agreement control: max abs jet diff
9.313225746154785e-10 vs the standard PoseJets1150 route.
FT-a seed reads (Arm C perts verbatim): a=0.35 bad 118/187
(centre clean), a=0.5 bad 184 (centre_bad 11), a=0.65 bad 130
(centre_bad 11); 1165 perts at a=0.5 bad 185; Arm C x0.75 at
a=0.5 bad 181. Survivor-radii reads differed from the
incumbent's invariant values at every seed, so the gate
**passed** on movability (no seed beat 44), registering
a = 0.35. FT morph-agreement read: 118 bad both routes,
counts agree. Stage-0 spend {1 audit / 1,496 screens / 0}
inside sub-cap {4 / 20,000 / 600}.

## Per-arm trajectories (count, depth, marginal rate)

5,400 banked candidate evaluations total (Arm 1 965;
Arm 2 4,435), all at fixed width w* = 0.0016804834275198862
on 1165's exact 187-state slice, 2x pert bounds inherited
from 1166 Arm C as registered.

**Arm 1 — flat-top profile FT-0.35 (132 vars).** Seed 118/187
(66 test + 52 extra; worst finite -6657.49, non-finite 1,
centre clean). Block DE cycle 1: 118 -> 108 (21,760 screens,
2,176/state). Cycle 2: 108 -> 108 (21,760 screens, no
removal; score-only gain to -303237.12699523807). Best state
worst finite -6521.565200638266, non-finite 2, centre_bad 0.
Survivors span ten radii at 9-11 betas each, including all
three invariant radii at 11/11 betas and 44 extra-radii
states (vs 5 at the incumbent). The flat region does realise
the prescribed quadratic jet exactly, and the survivor reads
did move at stage 0 — but transplanting bump-optimised perts
under the flat-top envelope destroys the slice wholesale
(the rolloff E''/w^2 penalty and the loss of the bump's
centre compensation), and two block cycles from 74 states
behind never approached the incumbent. Caveat on the face:
this closes the flat-top profile as seeded by transplant at
this width/bounds/budget; it is not a proof that no flat-top
state cleans the slice. A from-scratch flat-top construction
would be a different, unpriced idea (see wild arm below).

**Arm 2 — denser knots, M2 bump form (242 vars).** Seeds:
D0 Arm C interpolated bad 44 (exact incumbent reproduction,
score -121550.33399140477), D1 1165 interpolated 47,
D2 Arm C x0.9 48. Block DE cycle 1: 44 -> 39 (29,920
screens, 5,984/state — the fastest marginal rate measured on
this slice since 1165's seed replication). Cycle 2: 39 -> 37
(32,640 screens all-in, 16,320/state). Reserve half-budget
cycle 3 (leader below 44 and improved in cycle 2, as
registered): 37 -> 37 (14,960 screens, no removal,
score-only gain to -101686.35209129938). Best state worst
finite -7372.192924580675, non-finite 2, centre_bad 0.
Removing intermediate-beta interpolation is genuinely
schedule-sensitive — it bought 7 states the 6-knot form
could not — but the rate decayed by ~3x in one cycle and
then to zero, depth worsened, and the survivors are the same
addresses: 24.2057783482 and 24.2074588316 bad at 11/11
betas, 24.2078789525 at 10/11, plus 24.2053582273 at 4 and
one extra state at 24.2082088316. Denser knots alone are not
the cure; beta-dependent width and re-placed knots remain
the priced schedule follow-ups named in the registration,
now with measured schedule sensitivity to justify kill-testing
them, but no rate that prices a campaign.

## Best state and final evaluation (Arm 2, 37/187)

Survivors: 36 test + 1 extra, concentrated at the three
invariant interior radii (11, 11, 10 of 11 betas), plus
24.2053582273 (4 betas) and 24.2082088316 (1). Centre and
near offsets clean at every beta. Morph-route slice
agreement exact (37 bad, same keys as search); footprint
0/300 at GRID strength; offsets 0/48 (worst margin +82.74);
interiors 22/102 bad at mp (six original knot betas), worst
mp -7372.1929245806705; flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked +2.2366671446605732e-05;
zero unadjudicated hairline directions.

## Anatomy

The three survivor radii have now survived every form posed
at this centre: joint M2 (47), survivor-centred writes (45),
M3 joint (101), widened bounds (44), flat-top profile (108,
survivors at 11/11), and denser knots (37, survivors at
11/11/10). Count moves only at the margins of the survivor
set and only at decaying rates; depth (worst finite margin)
worsened in both arms here even as Arm 2's count fell. The
binding constraint is not the envelope kind, the knot
density, write count/placement, or bound capacity within 2x;
it is the centre jet demand itself (ds2 ~ 4330 at the
measured block) forced uniformly at every knot by the
segment schedule, against interior radii that must realise
that jet's neighbourhood. Per the charge, the slice approach
at this centre closes across profile and schedule forms as
posed; no campaign is priced (37 states remaining at a
marginal rate that reached zero in the reserve cycle is not
a campaign to register).

## What remains — logical and wild arms registered

Logical next kill-tests, in the order the evidence supports:

1. **Beta-dependent width / re-placed knots** (the priced
   schedule follow-ups): Arm 2 proved schedule sensitivity
   (44 -> 37); width or knot placement varying with beta
   attacks the uniform-demand assumption directly. Stage 0:
   seed from Arm 2's best, read the slice, gate on survivor
   movability or count < 37.
2. **Changed segment geometry**: width and write-centre
   placement re-posed jointly (not fixed w*, not c ± 0.00075)
   on the dense schedule, kill-tested on this slice.
3. **Different centre decomposition**: joint solve across
   centres (including far centres {24.2156185899,
   24.2406185899, 24.250973929, flank}) instead of
   slice-by-slice, if a single-centre form ever restores a
   campaign-pricing rate.

Wild arms, registered alongside per the roadblock rule:

1. **From-scratch non-bump construction**: build perts under
   the flat-top (or another independently-shaped-interior)
   profile by construction at one knot — not transplant —
   and kill-test whether its interior disease differs in
   kind before any joint solve.
2. **Different segment address / global schedule re-pose**:
   re-pose the flight segment's beta profile itself (e.g. a
   slower ramp through the needle window, or a different
   centre set) so the centre jet demand is never forced at
   this magnitude, kill-tested at stage 0 by the demand read.
3. **Higher-order write family**: non-quadratic jet
   polynomial (cubic/quartic P) so interior radii realise a
   shaped jet rather than a prescribed quadratic, stage-0
   jet construction + seed read as here.

## Incidents

- I-1167-1 (coordinator throttle-kill + resume): the first
  coordinator errored on an inference 429 throttle; its
  nohup driver continued banking work. The resumed
  coordinator verified banked state (EC and best-state
  reproduction, charged 374 screens) before relaunching.
- I-1167-2 (driver runtime-restart kill): the driver died
  mid-tranche at arm2_cycle2_k1.02 after pre-charging 2,720
  screens (32 evals banked); on resume the knot was redone
  with a fresh tranche charge, pre-charge standing. Arm 2
  cycle 2's banked screens_charged therefore understates the
  all-in cost (27,200 vs 32,640); rates in this memo use
  the all-in figure.
- Inherited p752 RuntimeWarning throughout; no deciding
  read affected (EC exactness and morph-agreement evidence).

Ledger not touched.
