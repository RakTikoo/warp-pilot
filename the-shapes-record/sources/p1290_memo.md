# Phase 1290 memo — THE GENTLE WALL: A WIDTH LADDER (MEMBER LINE, STAGE-0)

**VERDICT: K2 FAIL.** Making the slope gentler does not move
the failure — it shrinks it, in exact proportion, toward flat
space. Across w × {1, 2, 4, 8} the cure ratio never leaves
0.021–0.029 at its best point and its median is a constant of
the channel (0.014493, identical to ~10 significant figures
at every width and at R × 4); no point is Type-I and no point
passes at any rung; the block scale falls on the predicted
w^-2 law. A larger sphere at fixed width is the same host to
~2e-4 relative. Spend {0 audits / 0 screens / 1,444 refined}
vs caps {40 / 120,000 / 6,000} — inside on every axis; no
guard softened; no pickle. Ledger not touched.

The question (Rakshit, 2026-12-21 ~20:10 PT, entry 2516):
"Can we just make the slope gentler? A larger sphere?" The
fingerprint theory (entries 2493/2510/2514) predicts no —
the delivered stress is quadratic in the slope, so gentleness
shrinks block and deficit together and the ratio margin/s is
a constant of the channel; the zero-slope limit is flat
space. That prediction had been measured on other directions
(1274/1276 compactness, 1285's value ladders) but never on
the width axis itself. This phase measures the width axis,
plus one larger-sphere control rung.

## 1. Entry controls

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — matches 1252's banked stack.
- EC-1252: PASS at diff 0.0. This phase's parameterised host
  at the banked parameters (w = 0.0075, R = 24.205) reproduces
  all 120 banked grid rows of p1252_reads.json at β = 1.0
  field-by-field (typeI, D3n, min_margin, s, im_over_scale,
  pass), 0 mismatches; the banked assertions reproduce
  (0/120 Type-I, 0 passes, s median 0.617701297572119,
  im/s median 0.9998662262967404, D3n negative 120/120).
  The host construction is arithmetically identical to
  p1252_lib._S_jets at the banked parameters (same mp
  strings), so diff 0.0 is the correct same-path bar.
  A one-point smoke read preceded the rung (charged, see
  I-1290-1) and reproduced the anatomy point's banked row
  and 1253's cure ratio (0.02261) exactly.

## 2. The pose (stated in p1290_plan.json before reading)

1252's shift-only host verbatim, parameterised in (w, R):
_S(r) = S0 (1 − tanh((r − R)/w)) / 2, S0 =
0.028988964551345586; _a ≡ _m ≡ _σ ≡ 0. Rungs: w × {1, 2, 4,
8} (w = 0.0075, 0.015, 0.03, 0.06) at R = 24.205, plus the
larger-sphere control R × 4 = 96.82 at w × 1 with the grid
re-centred. Reads: the 120-point banked grid (identical
float radii for the w rungs; re-centred floats for R4),
θ = π/2, β = 1.0, dps 50, point_mp_pt + the block route per
point (2 refined, the 1253 convention); β = 0.1363 at the
w × 4 rung as the control. Per point the deciding fields
plus gap02/flux02 and the cure ratio |gap02|/(2|flux02|)
(1253's statistic, grid-wide as in 1253). Pass := Type-I
AND D3n ≥ F = 1e-08 AND min_margin ≥ 0.

## 3. The deciding reads (β = 1.0)

| rung | Type-I | pass | s med | s max | D3n med | D3n max | cure med | cure max | im/s med |
|---|---|---|---|---|---|---|---|---|---|
| w × 1 | 0/120 | 0 | 0.6177 | 3.9421 | −1.5314 | −8.61e-04 | 0.014493 | 0.028966 | 0.99987 |
| w × 2 | 0/120 | 0 | 0.6003 | 0.9869 | −1.4414 | −6.93e-03 | 0.014493 | 0.028439 | 0.99987 |
| w × 4 | 0/120 | 0 | 0.2176 | 0.2469 | −0.1894 | −9.51e-05 | 0.014493 | 0.025474 | 0.99987 |
| w × 8 | 0/120 | 0 | 0.0369 | 0.0582 | −0.00544 | −2.76e-07 | 0.014493 | 0.021140 | 0.99985 |
| R × 4 (w × 1) | 0/120 | 0 | 0.6177 | 3.9413 | −1.5314 | −8.61e-04 | 0.014493 | 0.028966 | 0.99987 |

Three measured facts:

1. **The ratio never moves.** The cure-ratio median is
   0.01449295487… at every rung — identical to ~10
   significant figures across a factor 8 in width and a
   factor 4 in radius. Its grid maximum slightly DECREASES
   with w (0.02897 → 0.02844 → 0.02547 → 0.02114): at its
   best point, gentleness moves the ratio away from the
   cure line (1.0), not toward it. No point is Type-I at
   any rung, so margin/s has no instances — the failure
   stays upstream of margins, in the type/flux leg, at
   every width.
2. **The scale falls on the predicted law.** The grid
   s_max (the flux peak, a fixed-u feature at |u| ≈ 0.66)
   fits s ∝ w^−2.02 (max log resid 0.024; per-doubling
   ratios 3.99, 4.00, 4.24 — the last step's excess is
   the fixed window clipping the peak to |u| ≤ 0.5 at
   w × 8). At the fixed centre-adjacent radius
   (r = 24.20475) the fall is steeper, w^−2.87: the point
   also slides toward u = 0 as w grows, where the second
   jet — the flux's carrier, per 1280's correction —
   vanishes ~ u, compounding the w^−2. The s-median track
   (exponent −1.37) is not a fixed-u statistic (the fixed
   window covers |u| ≤ 4 at w × 1 but only |u| ≤ 0.5 at
   w × 8) and is reported for completeness only.
3. **The limit is vacuum, approached and never crossed.**
   D3n is negative at 120/120 points at every rung; its
   maximum climbs toward 0 (−8.6e-04 → −2.8e-07) as the
   block shrinks. Gentleness buys a smaller violation,
   never a legal point — the Visser–Kar–Dadhich infimum
   behaviour (survey, entry 2371: the infimum of violating
   matter is 0 but never attained), measured on the width
   axis.

**β = 0.1363 control (w × 4):** the same character —
0/120 Type-I, 0 passes, cure-ratio median 0.00198 / max
0.00347 (further from the cure line than at β = 1.0),
im/s median 0.999998. Not a β = 1 effect.

## 4. The larger-sphere rung, on its own line

R = 96.82 at w = 0.0075, grid re-centred on the new R:
statistically indistinguishable from the banked-width rung
at R = 24.205. s median 0.617696 vs 0.617701 (7.8e-6
relative), s max 3.94125 vs 3.94207 (2.1e-4 relative),
cure-ratio median identical to 10 significant figures,
D3n median −1.53140 vs −1.53144, 0 Type-I, 0 passes. At
fixed width the wall slope S′ does not depend on R at all;
R enters only through the curvature/trace terms, here
measured end-to-end at the 2e-5..2e-4 relative level —
1287's trace-sector measurement confirmed directly on the
sphere itself. A larger sphere alone is not a lever.

## 5. Verdict basis

K1p's bar (cure ratio ≥ 0.25 at some rung, or any full
pass) is met nowhere: the best cure ratio on any rung is
0.02897, ~9× below the K1p line and ~35× below the cure
line, and it falls as w grows; passes are 0 in 720 reads.
K2 fires on every limb: the cure ratio stays ≤ 0.05 at
every rung; no point passes; s falls with the predicted
scaling (w^−2.02 on the fixed-u track) while the ratio
statistics hold in the fingerprint band (cure-ratio median
constant; im/s median 0.99987 throughout; flux dominance
total at every width). The wall-width direction closes on
the smooth genus with the scaling law banked: gentleness
is a shrinkage direction, and its limit is flat space —
no bubble at all.

## 6. What remains

Any future gentle-wall proposal must answer this record:
on this host the cure ratio is a w- and R-invariant
constant of the channel (median 0.014493, max ≤ 0.0290),
and widening the wall only rescales the violation toward
the vacuum limit. Width and radius join the directions
already priced as shrinkage-only (1274/1276 compactness,
1285's value ladders). The smooth genus's other standings
are untouched; nothing here is a member or a continuum
statement. BREP and 982's member remain NOT FTL-legal at
every outcome.

## Incidents

- I-1290-1: the first one-point smoke comparison snippet
  crashed on an exact-float radius lookup AFTER its
  charged read had completed; the retry selected the
  banked float radius and reproduced the banked row at
  diff 0.0 on every field. Both smoke reads stand charged
  (2 + 2 refined, on the spend file's face); total spend
  1,444 = the plan's 1,440 projection + 4 smoke. No
  deciding read affected.
- The inherited p752 RuntimeWarning appeared in run logs
  (lineage-known); no deciding read affected — the EC at
  diff 0.0 is the standing evidence.

Ledger not touched.
