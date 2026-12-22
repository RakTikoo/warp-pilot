# Phase 1166 memo — THE SURVIVOR-CENTRED / M3 JOINT KILL-TEST

**VERDICT: K2 FAIL (GRID footprint strength; slice f64+mp).**
No arm beat 47/187 by >=25%: survivor-centred Arm A reached
**45/187**, M3-joint Arm B **101/187**, widened-bounds Arm C
**44/187** — every arm stalls at >=36/187, so the M2-family
slice approach closes at this centre as posed. The footprint
guard held throughout final evaluation (**0/300 bad at GRID
strength**), centre states clean, near offsets **0/48 bad**,
but the slice is not clean (best-state interiors 26/102 bad at
mp over the six knot betas, worst mp margin
-5549.910153449614), evals-to-clean is unmeasured, and depth
did not fall (worst finite margin -5549.91 vs start -4399.08;
non-finite states 8 vs start 15). No form restored the
marginal rate: Arm A removed 2 states in two cycles
(23,936 screens/state in each cycle), Arm C removed 3 states
across two cycles plus reserve (21,760, then 10,880, then
10,880 screens for no removal). The flight does not bank; no
carry is quoted beyond GRID footprint strength. Spend
{4 audits / 148,873 screens / 2,678 refined} vs caps
{40 / 150,000 / 4,000}; no guard softened; no pickle; results
footprint ~2.1 MB.

## Entry controls

EC-1165-BEST reproduced 1165's banked best through 1165's own
`eval_joint`: bad 47 (40 test + 7 extra), centre_bad 0, worst
finite -4399.081399256129, non-finite 15, bad-state keys equal
to the banked table exactly. Score read
-130865.04098436814 vs banked -130865.04098436816, diff
1.4551915228366852e-11 — a summation-order difference (banked
score reconstructed from cached per-beta subtotals in a
block-coordinate stage; EC sums states sequentially), handled
by amendment A-1166-1 before search spend (incident I-1166-1).
Cross-form controls A0 (zero survivor writes) and C0 (exact
incumbent in widened bounds) both read bad 47 with the same
score, confirming the arm evaluators represent the starting
state exactly.

## Per-arm trajectories (count, depth, marginal rate)

3,228 banked candidate evaluations total (A 1,060; B 964;
C 1,204 including reserve). All arms at fixed width
`w* = 0.0016804834275198862` on 1165's exact 187-state slice.

**Arm A — survivor-centred writes added to M2 (330 vars,
standard bounds).** Seeds: A0 zero-survivor 47/187;
A1 +0.25x nearest M2 pert 53; A2 -0.25x 63 (centre_bad 1);
A3 0.1x Arm E 58 (centre_bad 1). Block DE cycle 1:
47 -> 46 (23,936 screens, 23,936/state). Cycle 2: 46 -> 45
(23,936 screens, 23,936/state). Best state score
-126911.50516415386, worst finite -4455.231713745821,
non-finite 15, centre_bad 0. The added writes did not cure
their own centres: the three survivor radii
24.2057783482, 24.2074588316, 24.2078789525 remain bad at
all 11 betas in Arm A's best state, exactly as at the start;
the two states removed came from the extra interior radii
(24.2082088316: 4->3 betas bad; 24.2086289525: 2->1).
Survivor-centred writes in the same bump family reproduce
the same interior disease at their own addresses.

**Arm B — M3 joint (198 vars, standard bounds).** Seeds
transplanting 1165's M2 perts onto M3 geometry were poor:
B0 [L,0,R] 137/187, B1 124, B2 123, B3 half-Arm-E 186, all
with centre_bad 11 (centre bad at every slice beta). Block
DE cycle 1: 123 -> 104 (21,760 screens, ~1,145/state);
cycle 2: 104 -> 101 (21,760 screens, ~7,253/state). Best
state score -273909.4466324299, worst finite
-10866.627991039451, non-finite 2, centre_bad still 11.
Caveat on the face: this closes M3 joint as seeded from the
M2 state and budgeted here; the seed transplant itself
destroyed the centre cure, and two block cycles at
80 evals/knot did not rebuild it. It is not a proof that no
M3 state cleans the slice — it is a measured failure of the
posed form/seed/budget to approach the 47-state start, let
alone the 36-state K2 line.

**Arm C — widened-bounds control (132 vars, 2x bounds,
explicit form change).** Seeds: C0 exact 47; C1 x1.1 47
(score improved); C2 x1.25 47 (score improved further);
C3 bound-active x1.25 49. Scaling into the widened box
improves score/depth statistics but removes no states.
Block DE cycle 1: 47 -> 46 (21,760 screens/state);
cycle 2: 46 -> 44 (10,880 screens/state). Arm C led
(44 < A's 45), so reserve ran on C: cycle 3 at
40 evals/knot removed nothing (10,880 screens, score-only
improvement to -121550.33399140477). Best state worst finite
-5549.910153449613, non-finite 8, centre_bad 0. Widened
bounds buy 3 states total at ~18k screens/state including
seeds and reserve — the same decayed rate as 1165, not a
restored one. Any campaign in widened bounds would still
have to register that form change explicitly, and this
measurement gives no rate reason to do so.

## Best state and final evaluation (Arm C, 44/187)

Survivors: 39 test + 5 extra, uniform across betas
(3–5 of 17 each), concentrated at the same interior radii:
24.2057783482, 24.2074588316, 24.2078789525 bad at all
11 betas; 24.2053582273 at 6; extra radii 24.2082088316 (3),
24.2050283482 (1), 24.2086289525 (1). Centre and near offsets
clean at every beta. Morph-route slice agreement exact
(44 bad, same keys as search); footprint 0/300 at GRID
strength (worst +1.0555846747063067e-07, the invariant
transplant state); offsets 0/48 (worst margin +109.82);
interiors 26/102 bad at mp (six knot betas), worst mp
-5549.910153449614; flank clean f64 0/12 and mp
+2.2366671446669317e-05 vs banked +2.2366671446605732e-05;
zero unadjudicated hairline directions.

## Anatomy

The three all-beta survivor radii survived every arm,
including the arm that centred new writes on them. Count
moves only at the extra interior radii and only at the
decayed ~11–24k screens/state rate; depth (worst finite
margin) worsened in Arms A and C even as count fell, and
the non-finite count fell only in Arm C. This is the same
P·B2/w^2 flank-jet interior disease named in 1165, now shown
to be invariant under (i) adding same-family writes at the
survivor addresses, (ii) three-write geometry seeded from
the M2 state, and (iii) doubling every pert bound. The
binding constraint is not write count, write placement at
the survivors, or bound capacity within 2x; it is the bump
profile's flank jet itself, and/or the segment schedule that
forces the centre jet demand (ds2 ~ 4330 at the measured
block) at every knot uniformly.

## Wild arm registered as the next kill-test (K2)

Per the charge, the wild arm fires next, kill-tested on this
same slice (comparison vs 47/187, and vs Arm C's 44/187,
exact):

1. **Non-bump profile family.** Replace the bump write
   profile with a profile whose flank jet differs in kind
   (e.g. a smootherstep/raised-cosine profile with vanishing
   higher derivatives at support edges, or a profile with
   independently shaped interior), keeping M2 geometry,
   knots, width and bounds. Stage 0: construct the profile
   jets, verify the morph/prescribed-jet agreement route on
   a transplanted seed, and read the seed slice before any
   search spend. Kill-test bars as here: clean, <=23/187
   with a campaign-pricing rate, or stall >=36/187.
2. **Schedule/geometry re-pose.** Denser knots (knots at all
   11 slice betas, removing intermediate-beta interpolation),
   beta-dependent width, or re-placed knots, with the M2 form
   and standard bounds. Stage 0: seed by replicating 1165's
   pair (or Arm C's best, with bounds re-registered) across
   the new schedule and read the slice before search spend.

Either arm that reaches clean, or restores a materially
faster marginal rate, re-prices the eight-centre campaign
(four needle centres + far centres {24.2156185899,
24.2406185899, 24.250973929, flank}) from its measured
evals-to-clean. No campaign is priced from this phase: at
the measured rates, extrapolating 44 remaining states at
~11–24k screens/state gives ~0.5–1.1M further screens for
this centre alone with depth not falling, which is not a
campaign to register.

## Incidents

- I-1166-1 (EC score bar, amendment A-1166-1): EC score
  differed from banked by 1.4551915228366852e-11 through
  summation order (cached per-beta subtotals vs sequential
  state sum); all deciding reads exact. Bar amended to
  |diff| <= 1e-9 before search spend; banked EC reads
  re-adjudicated without re-spend.
- Inherited p752 RuntimeWarning throughout; no deciding
  read affected (EC exactness and morph-agreement evidence).

Ledger not touched.
