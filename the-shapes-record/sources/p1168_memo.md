# Phase 1168 memo — β-DEPENDENT WIDTH / RE-PLACED KNOTS (LOGICAL) AND THE GLOBAL SCHEDULE RE-POSE DEMAND READ (WILD)

**VERDICT: K1p POSITIVE via Arm W (demand-read scope);
Arm L between its bars.** Arm W's W-SPLIT2 centre set
(two independent centres at 24.2066185899 ± 0.0005)
forces a measured-block centre jet demand of
max|ds2| = **295.9646969428398**, a **14.64x fall** vs
standing D_stand = 4333.209365626311 (gate: >= 2x,
threshold 2166.6046828131555), with every original
footprint centre radius and both split-centre radii clean
at beta = 1.025. A priced construction is posed below.
Arm L (re-placed knots R1, gate-selected) moved the slice
37 -> **34/187** with footprint held **0/300 bad at GRID
strength**, but the all-in marginal rate decayed
9,973 -> 29,920 -> 0 screens/state, so Arm L alone meets
neither K1p (<= 18/187 at <= 5k/state) nor K2's stall
line as a pair with Arm W. Evals-to-clean unmeasured.
Spend {4 audits / 103,553 screens / 2,678 refined} vs
caps {40 / 150,000 / 4,000}; stage-0 spend
{0 / 12,956 / 0} inside sub-cap {4 / 20,000 / 600}; no
guard softened; no pickle; results ~1.8 MB.

Scope on the face: the Arm W demand read is at the
measured block (beta = 1.025) over centre radii only, as
registered. It is not a slice, footprint, or continuum
result. The split2 state's other jets are bound-active
(dsg2 at its registered cap 3837.769332766884, da2/dm2 at
the 500 bound), so demand may relocate rather than
vanish; the priced construction below carries all-jet
demand guards for exactly that reason.

## Entry controls

EC-1167-ARM2-BEST reproduced through 1167's own
eval_dense at diff 0.0: bad 37 (36 test + 1 extra),
centre_bad 0, score -101686.35209129938 (diff 0.0),
worst finite -7372.192924580675, non-finite 2, bad-state
keys exact. EC-DEMAND: Arm E ds2 at the test centre,
measured block beta = 1.025: 4300.72072899667; knot
maximum 4333.209365626311 at beta = 1.015; both exact vs
registered values.

## Stage 0 and gate dispositions

Arm L seed reads (187 screens each, 1167 Arm 2 perts
verbatim unless stated):

| seed | form | bad/187 | centre_bad | worst finite | non-finite | movable |
|---|---|---|---|---|---|---|
| L1 width 1.15->0.85 | W | 72 | 0 | -19546.98 | 5 | yes |
| L2 width 0.85->1.15 | W | 67 | 0 | -11385.58 | 6 | yes |
| L3 width U | W | 75 | 0 | -9589.13 | 11 | yes |
| L4 width inverted U | W | 66 | 0 | -19546.98 | 5 | yes |
| L5 width sine wave | W | 67 | 1 | -10003.82 | 4 | yes |
| R1 knots clustered low (u^1.35) | R | 38 | 0 | -7372.19 | 4 | yes |
| R2 knots clustered high (u^0.7) | R | 39 | 0 | -7372.19 | 2 | yes |
| R3 knots clustered mid | R | 39 | 0 | -7372.19 | 4 | yes |

Gate: **passed** on survivor movability (no seed beat
37); argmin seed R1 (38/187) selected, so stage 1 ran
the re-placed-knot form. Caveat on the face: beta-
dependent width was kill-tested only as seed transplant
of bump-optimised perts under new width laws (all
catastrophic, 66-75/187, the same transplant disease as
1167's flat-top); width variables jointly optimised from
the incumbent were not run, because the registered gate
argmin selected R1. That remains a distinct, unpriced
form if a future charge wants it.

Arm W demand reads (measured block beta = 1.025;
D_stand = 4333.209365626311, gate threshold
2166.6046828131555):

| profile | feasible | demand max\|ds2\| | ratio | gate |
|---|---|---|---|---|
| W-SLOW-EARLY beta=1+0.045 s^1.5 | image read | 4333.208799436679 | 1.00000013 | no |
| W-SLOW-LATE beta=1+0.045(1-(1-s)^1.5) | image read | 4333.208818054161 | 1.00000013 | no |
| W-SPLIT2 centres c±0.0005 | yes, 0 bad states | 295.9646969428398 | 14.641 | **yes** |
| W-SPLIT3 centres c, c±0.00075 | no, 1 bad state (test centre, 26 dirs) | 38.74411037159059 (infeasible) | — | no |
| W-SHIFT centre c+0.0015 | no, 1 bad state (shifted centre, 26 dirs) | 7.330567898060074 (infeasible) | — | no |

Slow ramps change nothing: both profiles have image
[1.0, 1.045], so the frozen demand maximum over the
image is the standing demand. Ramp speed alone cannot
lower it; only the centre set (or the shape path) can.

W-SPLIT2 best state (600 evals x 6 states): centres
24.2061185899 / 24.2071185899, ds2 = 295.9646969428398 /
120.36495583769499, max|dsg2| = 3837.769332766884 (at
the registered cap), da2/dm2 bound-active at 500 on the
left centre. Read radii all clean with large margins:
min_mm_ec 2.316 at 24.2036185899, 693.66 at
24.2061185899, 223.92 at the test centre 24.2066185899,
335.11 at 24.2071185899, 1.920 at 24.2096185899, 1.036
at 24.2126185899. The ds2 demand is therefore not
intrinsic to a clean centre state: two split centres
plus the other jet channels supply it at 1/14.6 of the
standing ds2. W-SPLIT3 and W-SHIFT show the converse:
tiny ds2 is easy, feasibility is what binds — each
stalled with exactly one bad state at budget.

## Arm L trajectory (count, depth, all-in marginal rate)

3,121 banked candidate evaluations. R1 knots
[1.0, 1.00201, 1.00512, 1.00886, 1.01306, 1.01765,
1.02258, 1.02780, 1.03330, 1.03903, 1.045], width w*
fixed, 242 vars, block DE 80 evals/knot/cycle at
34 states/eval.

- Seed R1: 38/187 (score -105532.7 at first knot read).
- Cycle 1: 38 -> 35 (29,920 screens, 9,973/state).
- Cycle 2: 35 -> 34 (29,920 screens, 29,920/state).
- Cycle 3: 34 -> 34 (29,920 screens, no removal,
  score-only gain to -93116.18268907291). Stopped as
  registered.

Best state: 34/187 (33 test + 1 extra), centre_bad 0,
worst finite -6712.979105293823 (depth improved vs
start -7372.19), non-finite 3 (vs 2 at start).
Survivors by radius: 24.2057783482 bad at 11/11 betas,
24.2074588316 at 11/11, 24.2078789525 at 9/11,
24.2053582273 at 2, 24.2071289525 at 1 (extra). The
three invariant radii survive re-placed knots too;
count moved only at their margins (37 -> 34) at a
decaying rate. Re-placed knots are schedule-sensitive
in the same weak sense as denser knots (1167 Arm 2),
not a cure.

## Best state final evaluation (Arm L, 34/187)

Morph-route slice agreement exact (34 bad, same keys).
Footprint **0/300 bad at GRID strength** (worst
+1.0555846747063067e-07, the invariant transplant
state). Offsets 2/48 bad — both at the interpolated
footprint beta 1.016746824526945, radii
24.2061185899 / 24.2071185899 (worst -421.85): the
re-placed-knot blend breaks near offsets between knots
even though slice betas read clean there, a regression
vs 1167 Arm 2's 0/48. Interiors 20/102 bad at mp (six
original knot betas), worst mp -6712.979105293831.
Flank clean f64 0/12 and mp +2.2366671446669317e-05.
Zero unadjudicated hairline directions.

## Priced construction posed (Arm W gate pass)

Construction target: the W-SPLIT2 centre set as the
segment's centre decomposition at this address — two
independent centres at 24.2066185899 ± 0.0005 replacing
the single test centre, width w*, dense knots, other
centres unchanged. Kill-test first, per discipline:

1. **Stage-0 demand extension (kill-test):** demand-min
   solves as here at betas {1.0, 1.025, 1.045}
   (3 x 600 evals x 6 states = 10,800 screens) with
   all-jet demand guards registered on the face
   (max|ds2| <= 1000, max|dsg2| <= 3837.769332766884,
   |da2|, |dm2| <= 500), then a slice seed read
   (187 screens) of the beta-interpolated split perts.
   Gate: feasible at all three betas under the guards
   AND (slice seed < 34/187 OR survivor reads movable).
2. **Construction (only on kill-test pass):** demand-min
   per remaining slice beta (8 x 3,600 = 28,800
   screens), joint slice solve on the split-centre form
   (2 block cycles at 1167 Arm 2 scale = 59,840 screens
   + half-budget reserve 14,960), final evaluation
   (~650 screens / 2,678 refined). Total construction
   ~104k screens + kill-test ~11k, inside a standard
   {40 / 150,000 / 4,000} cap set; no campaign beyond
   this centre is priced until the slice rate is
   measured.

If the kill-test fails on the all-jet guards, the
demand has relocated into bound-active channels and the
remaining arms are changed segment geometry,
from-scratch non-bump construction, and higher-order
write family (logical and wild both), as registered for
K2. Arm L's width-variable joint form (section 5
caveat) is an additional unpriced logical arm.

## Incidents

- Inherited p752 RuntimeWarning throughout; no deciding
  read affected (EC exactness and morph-agreement
  evidence).
- No other incidents. No tranche pre-charge was lost;
  all-in rates above include every charged screen.

Ledger not touched.
