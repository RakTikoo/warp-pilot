# Phase 1286 — Memo: THE ANCHORS IN THE BAND — the offset geometry against a non-tail balance (stage-0 front scoping)

**Verdict: K1p POSITIVE** — at both k = 1 and k = 4, all 21
aimed points convert simultaneously (21/21, against the
≥ 11 bar), all interiors clean, the closed set's median
margin no worse than the reference. The offset geometry is
not a tail phenomenon: conversion is uniform across the
whole scale range of the u = 0.98 closed set's D-failing
points, s from 6.49e-5 (tail) to 6.37e-3 (band centre) —
a factor ~100 — because the anchor's delivered lift
(+0.29 minimum margin at k = 1) exceeds even the largest
local deficit scale among the 21 by ~50×. Zero
interference; where supports overlap, the lifts add.

## Entry controls — ALL PASS at diff 0.0

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0, as banked.
- EC-U98 (REPRODUCTION, p1276_lib route verbatim): all
  120 grid rows at diff 0.0, 0 mismatches; assertions
  exact — 44 Type-I, best min_margin
  −6.327799305413324e-05, median min_margin
  −3.0150620293409357e-3 == the reference.
- EC-1283 (REPRODUCTION, p1279_lib.placed_host verbatim
  with 1283's tiling centre list): all 454 of 1283's
  tiling rows (grid + probe union, k ∈ {1, 4}) at
  diff 0.0, 0 mismatches.
- Static spec check (no charge): the band composition's
  specs are exactly 21 copies of 1279's pair specs modulo
  centres (42 groups); every alone control's specs are
  exactly 1279's pair specs modulo centres.

## The 21 aimed points (named in the plan before reading)

From 1276's banked rows (u = 0.98, ε = 0.04, β = 1.0):
Type-I with D3n < F — exactly 21 of the 44 Type-I points
(the other 23 are D-healthy and all fail on margins).
No-write state (s = local block scale):

| group | radii | s range | min_margin range | D3n range |
|---|---|---|---|---|
| inner (14) | 24.18275 … 24.18925 | 1.96e-4 … 1.24e-3 | −1.99e-3 … −2.97e-4 | 7.4e-13 … 7.3e-9 |
| centre (2) | 24.20475, 24.20525 | 5.57e-3, 6.37e-3 | −5.57e-3, −6.40e-3 | 5.2e-9, 7.9e-9 |
| tail (5) | 24.23275 … 24.23475 | 6.488e-5 … 6.490e-5 | −7.46e-5 … −6.33e-5 | 1.1e-9 … 4.5e-9 |

**Tail-like scale line (stated in the plan before
reading, from 1283's record): s ≤ 1.0e-4.** 1283's ten
aimed points all sat at s ≈ 6.49e-5; among the 21, the
five tail points have s ∈ [6.488e-5, 6.490e-5] and the
smallest non-tail scale is 1.958e-4 (r = 24.18275) — the
line sits in the empty gap and selects exactly the five
tail points.

## The pose

The u = 0.98 spin-cancelled host verbatim plus
pair-placement anchor groups (1279's placement: two
banked narrow HDN groups, width 0.0002 verbatim, jets
× k, bracketing each aimed point at ±1e-4) at all 21
aimed points at once — 42 groups — at k ∈ {1, 4}. Reads:
the full 120-point grid plus the 225-radius probe union
of all groups, θ = π/2, β = 1.0, dps 50. Alone controls:
the pair placement alone at each aimed point (its
11-radius probe union), for the interference census;
24.23475's alone baseline is 1279's banked pair rows.

## The reads

**Conversions: 21/21 at k = 1 and 21/21 at k = 4, in
composition — and 21/21 alone at both k.** All 16
non-tail points convert, including both band-centre
points at the largest scales. Aimed-point composition
reads (both k): min_margin +0.293…+0.325 at k = 1,
+1.175…+1.298 at k = 4; D3n 3.92e-3…4.96e-3 at k = 1,
6.66e-2…7.95e-2 at k = 4. Every aimed point's composition
read is bit-identical to its alone read on the slim
fields — at the aimed points the pairs do not reach each
other. Exactly the 21 aimed grid rows differ from
no-write at each k; grid passes 0 → 21; the closed set's
Type-I count is unchanged at 44 (all 21 were already
Type-I; they now pass).

**Interiors: all 225 probe radii are full passes at
both k** (primary bar), and margins-clean as well —
0 failures. The 1186 interior property and 1279's offset
geometry hold across the whole band composition.

**Closed set:** Type-I 44 (unchanged); median min_margin
−2.389035028438409e-3 vs the reference
−3.0150620293409357e-3 — no worse (better by 6.26e-4,
from the converted points' positive margins entering the
statistic; identical at both k, the median being set by
the non-aimed Type-I rows).

**Interference census (a deciding read; per-owner, both
k): 0 hits, 0 reverse moves.** 36 radii per k — shared
probes in the overlap zones between neighbouring pairs —
change numerically in composition and ALL still pass,
all constructively (e.g. r = 24.183 at k = 1: alone
margin +0.18458 / D3n 1.568e-3 → composition +0.36693 /
6.517e-3) — where supports overlap, the lifts add, as in
1283.

## Verdict basis

K1p fires at both k (21/21 ≥ 11 convert simultaneously,
interiors clean, median no worse) → the offset geometry
is not a tail phenomenon, and the composition front is
scoped with this band map as its starting record. K2
fires on neither limb (21 > 3 convert at both k; 16 of
the conversions are at non-tail scales). The
conversion-vs-scale map is banked in full in
p1286_verdict.json: conversion does not track the scale
anywhere inside the closed set — the test's dynamic
range is bounded by the set itself (largest closed-set
scale 7.43e-3 at a non-aimed point; largest aimed scale
6.37e-3, ~2% of the k = 1 delivered margin). The scale
question would bite only at points whose s approaches
the delivered lift (~0.3 at k = 1); no such point exists
in the u = 0.98 closed set.

## Spend

{0 audits / 0 screens / 1,704 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's projection
(EC 574 + alone controls 440 + composition 690). One
append-only spend file (this phase's own, verified
before first charge), guard inside every charge path,
never fired. No incidents.

## What remains

Banked, not charged here: (i) the 23 D-healthy Type-I
points of the closed set all fail on margins alone —
the same pair pose aimed at them is the front's next
scoping question (the anchor delivers margin as well as
D lift at every point read so far); (ii) the 76
non-Type-I grid points — the flux-pair problem — where
1283's inward five did flip Type-I under their pairs,
but no band claim is made here; (iii) everything in
this phase is sampled strength on the smooth host — not
a member, not a continuum statement. 1283's ten-point
tail pass stands as banked. 1271's pass remains a
screen. BREP and 982's member remain NOT FTL-legal at
every outcome; the Gate-69 refusal is untouched.
