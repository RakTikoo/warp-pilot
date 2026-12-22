# Phase 1169 memo — THE SPLIT-CENTRE CONSTRUCTION, KILL-TEST FIRST

**VERDICT: K2 FAIL (GRID footprint strength; slice
f64+mp).** The stage-0 kill-test gate **passed**:
demand-min solves under the all-jet guards were
feasible at all three anchor betas with max|ds2| of
5.65 / 12.26 / 8.18 (betas 1.0 / 1.025 / 1.045) — the
ds2 demand does not relocate into ds2 itself, it
vanishes — and the slice seed (73/187) showed survivor
movability. But the construction, seeded from
demand-min perts 39 states behind the 34/187
incumbent, removed only 32 states in three cycles
(73 -> 50 -> 45 -> **41/187**) at decaying rates and
never caught the incumbent, let alone the K1p bar
(<= 17/187) or the K2 stall line (>= 26/187). The
split-centre form therefore closes as posed
(demand-min seeded, guard-bounded). Footprint held
**0/300 bad at GRID strength** in final evaluation,
centre clean, flank clean f64+mp
(+2.2366671446669317e-05), zero unadjudicated
hairlines; slice not clean (interiors 23/102 bad at
mp, worst mp -7779.2583260444635), evals-to-clean
unmeasured, depth worsened (worst finite
-12942.30346334153 vs incumbent -6712.979105293823;
non-finite 0 vs 3). No campaign priced. Spend
{4 audits / 115,804 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; stage-0 spend
{0 / 11,180 / 0} inside sub-cap {4 / 15,000 / 600};
no guard softened; no pickle; results ~2.2 MB.

Scope on the face: demand reads are centre-radii
reads at single betas under the registered guards, as
in 1168. The construction result closes the
split-centre form as seeded (demand-min) and bounded
(all-jet guards) here; it is not a proof that no
split-centre state cleans the slice (see caveats and
remaining arms).

## Entry controls

EC-SPLIT2-DEMAND reproduced 1168's banked W-SPLIT2
perts at beta = 1.025 through 1168's eval_demand
exactly: max|ds2| = 295.9646969428398 (exact),
bad_states 0, score 12.0, per-radius detail exact.
EC-1168-ARML-BEST reproduced through 1168's
eval_arm_l: bad 34 (33 test + 1 extra), centre_bad 0,
score -93116.18268907294 (diff -2.91e-11, inside the
A-1166-1 bar), worst finite -6712.979105293823,
non-finite 3, bad-state keys exact. Its
survivor-radii reads are the movability baseline.

## Stage 0 kill-test and gate disposition

Demand-min DE (600 evals x 6 states per beta, guards
max|ds2| <= 1000, max|dsg2| <= 3837.769332766884,
|da2|, |dm2| <= 500 as bounds):

| beta | feasible | demand max\|ds2\| | max\|dsg2\| | max\|da2\| | max\|dm2\| |
|---|---|---|---|---|---|
| 1.0 | yes, 0 bad | 5.646327027228989 | 3837.769332766884 (cap) | 299.12 | 500 (cap) |
| 1.025 | yes, 0 bad | 12.260440129598614 | 3759.32 | 347.92 | 495.52 |
| 1.045 | yes, 0 bad | 8.179040053783815 | 3371.37 | 319.64 | 499.02 |

Seeded from the banked W-SPLIT2 state, the beta =
1.025 solve improved demand 295.96 -> 12.26 under the
guards: at centre radii, ds2 demand is not merely
relocated, it is essentially absent once two centres
share the address; the binding channels are dsg2
(at/near cap) and dm2 (at/near 500).

Slice seed read (anchor-interpolated perts):
73/187 bad (36 test + 37 extra), centre_bad 0, score
-201073.8991806741, worst finite -12241.03286849137,
non-finite 1, survivors movable vs baseline.
Gate: **passed** on feasibility at all three betas
AND survivor movability (seed 73 >= 34, so the count
limb did not pass). Filed in p1169_stage0.json before
construction spend.

## Construction trajectory (count, depth, all-in rate)

Remaining demand-min (8 betas, 600 x 6 each): all
feasible, demands 0.42-11.37 (max at beta 1.015:
11.366456852634025), dsg2 at cap at betas
1.0025/1.005, da2 at cap at 1.005/1.035, dm2 at cap
at 1.0025/1.005/1.015/1.03. All-beta demand-min
state slice read: 80/187. Stage-0 seed state (73)
initialised the search.

Joint slice solve, block DE per knot, guard bounds
(4,402 banked candidate evaluations total):

- Cycle 1 (160 evals/knot): 73 -> 50 (29,920 screens,
  1,300.87/state), worst finite -11332.18,
  non-finite 1.
- Cycle 2 (160 evals/knot): 50 -> 45 (29,920 screens,
  5,984/state), worst finite -12469.10, non-finite 2.
- Reserve cycle 3 (80 evals/knot): 45 -> 41 (14,960
  screens, 3,740/state), worst finite -12942.30,
  non-finite 0.

Best state 41/187 (19 test + 22 extra), centre_bad 0,
score -111440.96934010513, per-beta bad 3-5 of 17
uniform. All four guard channels are bound-active in
the best state (max|ds2| = 1000 at cap,
max|dsg2| = 3837.769332766884 at cap, |da2| = |dm2|
= 500 at cap): the slice solve drove ds2 back up to
its guard cap — demand removed at centre radii by
the demand-min seed re-emerges, capped, once
interior/extra radii are in the objective. That is
the relocation caveat realised in the slice, in
guarded form.

Survivors by radius: 24.2046082273 (extra, 11/11
betas) and 24.2086289525 (extra, 11/11) — new
invariant addresses at the slice extremes, 0.00151
from the nearest split centre, near the support edge
(w* = 0.00168); 24.2057783482 11/11 (the standing
survivor); 24.2074588316 6/11 (partially cured);
24.2078789525 0/11 (cured in this form);
24.2053582273 1, 24.2065185899 1. The split centres
themselves and the test centre are clean at every
beta.

## Best state final evaluation (41/187)

Morph-route slice agreement exact (41 bad, same
keys). Footprint **0/300 bad at GRID strength**
(worst +1.0555846747063067e-07, the invariant
transplant state). Offsets 1/48 bad
(1.02|24.2065185899, worst -4.925555482575305).
Interiors 23/102 bad at mp (six original knot
betas), worst mp -7779.2583260444635. Flank clean
f64 0/12 and mp +2.2366671446669317e-05 vs banked
+2.2366671446605732e-05. Zero unadjudicated hairline
directions.

## Anatomy

Two facts, in tension. (1) At centre radii the split
centre set really does abolish the ds2 demand:
feasible max|ds2| <= 12.26 at every slice beta under
all-jet guards, vs standing 4333.21 — a >350x fall,
far beyond 1168's 14.64x read, with the relocation
confined to dsg2/dm2 at their caps. (2) That buys
nothing on the slice as constructed here: demand-min
seeds read 73-80/187 (vs incumbent 34), three
guard-bounded block cycles at decaying rates reach
only 41/187 with depth worsened ~2x, every guard
channel bound-active, and the survivor set merely
moved — one standing survivor cured
(24.2078789525), one halved (24.2074588316), one
untouched (24.2057783482), and two new invariant
survivors created at the slice extreme extra radii
near the support edge. Centre-radii demand was never
the slice's binding constraint once interiors and
extra radii are counted; the binding constraint
remains the interior neighbourhood realisation
(entry 2273's anatomy), now expressed at the support
edge as well. Caveats on the face: the construction
was seeded from demand-min perts (39 states behind)
under guard bounds that cap ds2 at 1000 — a
split-centre solve seeded by transplant/interpolation
of the incumbent, or with ds2 guard relaxed, is a
different, unpriced form; the K2 closure is of the
form as posed and priced in entry 2275/2276.

## What remains — logical and wild arms registered

Logical next kill-tests, in the order the evidence
supports:

1. **Changed segment geometry**: width and
   write-centre placement re-posed jointly (not fixed
   w*, not c ± 0.00075 / ± 0.0005) on the dense
   schedule, kill-tested on this slice — the new
   support-edge survivors (24.2046082273,
   24.2086289525 at 11/11) indict width/placement
   directly.
2. **Joint width optimisation** (1168's unrun caveat):
   per-knot width variables jointly optimised from
   the 34/187 incumbent, not seed transplant.
3. **Split form, incumbent-seeded**: split centres
   seeded from the incumbent pair's perts (transplant
   at ±0.0005) with/without the ds2 guard, stage-0
   seed read gated on count < 34 or movability —
   distinguishes seed disease from form disease.

Wild arms, registered alongside per the roadblock
rule:

1. **From-scratch non-bump construction**: perts
   built under a flat-top (or other
   independently-shaped-interior) profile by
   construction at one knot, not transplant.
2. **Higher-order write family**: non-quadratic jet
   polynomial (cubic/quartic P) so interior radii
   realise a shaped jet rather than a prescribed
   quadratic; stage-0 jet construction + seed read.
3. **Different centre decomposition**: joint solve
   across centres (including far centres
   {24.2156185899, 24.2406185899, 24.250973929,
   flank}) instead of slice-by-slice, if a
   single-centre form ever restores a
   campaign-pricing rate.

No campaign is priced: best 41/187 is worse than the
34/187 incumbent and the marginal rate decayed
1,301 -> 5,984 -> 3,740 screens/state with depth
worsening.

## Incidents

- Inherited p752 RuntimeWarning throughout; no
  deciding read affected (EC exactness and
  morph-agreement evidence).
- No other incidents. No tranche pre-charge was
  lost; all-in rates above include every charged
  screen. Driver ran to completion in one process
  (2,513 s).

Ledger not touched.
