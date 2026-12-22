# Phase 1276 — Memo: the heavy core, high-u extension

**Verdict: K1p POSITIVE** — on the registered bar's own terms.
The best-point trend crosses the 10× margin line at u = 0.98
before any registered collapse limb fires, and it crosses with
the closed set's median margin *improved*, not degraded. The
crossing is real and set-level on the margin statistic — and
it crosses into the D leg: at the points that crossed, D3n is
still dust below the F floor, the set's scale is 14.4× below
baseline, and D-health clears its collapse line by one point.
No point passes anywhere. Nothing here is a construction.

## Entry controls — ALL PASS at diff 0.0

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — matches the banked record.
- EC-CANCEL-U90 (REPRODUCTION, same path): 1274's best rung
  (u = 0.90, ε = +0.04, β = 1.0), 120 rows through this phase's
  route (1274's pose verbatim) vs 1274's banked rows — diff 0.0,
  0 mismatches on every compared field (incl. block and diag);
  summary assertions met exactly (52 Type-I, best min_margin
  −0.0002841579501300935). The EC rows also fix the u = 0.90
  reference statistics at diff 0.0, including the median
  min_margin −0.009826471235963252.
- Spend through the EC: 120 refined, exactly the plan's
  projection. The spend file was verified as this phase's own
  (absent before first charge; path asserted in the driver).

## The pose (as stated in p1276_plan.json before running)

1274's pose verbatim: 1253's host with the _m anchor a0 raised
by the constant Δ (jets verbatim), Δ = 5.0663654128254145126804 /
5.3084154128254145126804 / 5.5504654128254145126804 /
5.7925154128254145126804 for u = 0.92 / 0.94 / 0.96 / 0.98,
crossed with ε ∈ {0.02, 0.04, 0.06} through 1267's `read_rot`
verbatim; reads on 1252's grid, θ = π/2, β = 1.0, dps 50,
1 refined per point.

## The reads (β = 1.0)

The pair closes **only at ε = +0.04, at every extension u**
(0 Type-I at ε ∈ {0.02, 0.06} for all four u values) — the
cancelling ε is immobile across the whole 0.60–0.98 range.
The contingency never triggered.

At ε = +0.04 (pair-closed set = Type-I points):

| u | Type-I | passes | D-healthy | best min_margin | median min_margin | median s |
|---|---|---|---|---|---|---|
| 0.90 (ref) | 52 | 0 | 37 | −2.841580e-04 | −9.826471e-03 | 6.130269e-03 |
| 0.92 | 50 | 0 | 35 | −2.965328e-04 | −8.836633e-03 | 5.524682e-03 |
| 0.94 | 48 | 0 | 33 | −2.783405e-04 | −7.423477e-03 | 4.652952e-03 |
| 0.96 | 45 | 0 | 29 | −2.609124e-04 | −5.825845e-03 | 3.668826e-03 |
| 0.98 | 44 | 0 | 23 | **−6.327799e-05** | −3.015062e-03 | 1.901221e-03 |

**β = 0.1363 control** at the best rung (u = 0.98, ε = +0.04,
selected by the plan-stated rule): 0/120 Type-I, 0 passes —
the cancellation remains a β = 1 phenomenon at every
compactness in the extension.

**Failures: none.** 0 failure rows in 1,800 reads. Max 2m/r
on the grid rises 0.9010 / 0.9210 / 0.9411 / 0.9611 / 0.9811
for u = 0.90…0.98 (innermost radius) — inside the regular
range at every rung; the host survives to u = 0.98 and the
scan has no boundary failure to bank.

## Verdict basis

- **K1p fires** at u = 0.98, ε = +0.04: best min_margin
  −6.327799305413324e-05 ≥ the exact 10× line
  −0.00013680554064962965 (21.6× vs the 1267 banked baseline),
  with 44 ≥ 28 pair-closed Type-I points, and median
  min_margin −0.0030150620293409357 ≥ the u = 0.90 reference
  −0.009826471235963252 (3.3× better). All three registered
  conditions met on one rung.
- **K2 does not fire.** Trend limb: the line *was* reached,
  so the limb's premise fails (the B sequence itself
  plateaus first — see anatomy — but the bar's limb is
  stated on reaching the line, and it was reached).
  Collapse limbs: Type-I 44 ≥ 28 at every extension u;
  D-healthy ≥ half the closed set at every u (at u = 0.98,
  23 of 44 — above the line by exactly one point); the
  median margin *improves* monotonically across the whole
  extension, the opposite of the registered degradation.

## Anatomy — which side of the crossing race won, and how

The margin side won the race as registered — but the win has
a specific shape that must not be read as 1274's trend simply
maturing:

1. **The inner best-point trend plateaued.** B(u) at the
   inner-edge points is −2.84e-4 / −2.97e-4 / −2.78e-4 /
   −2.61e-4 for u = 0.90…0.96 — a slight reversal at
   u = 0.92 (step ×0.958), then two ~×1.07 steps. Those
   points (r ≈ 24.176–24.180) carry dust D3n (~1e-12).
2. **The crossing came from the outer edge.** At u = 0.98
   the best point jumps to r = 24.23475, where a cluster of
   5 Type-I points crosses the 10× line (margins −6.33e-5
   to −7.46e-5, the final B step ×4.12). At all five,
   nec = wec = sec = dec — the density leg binds uniformly —
   with s ≈ 6.5e-5 and D3n 1.1e-9…4.5e-9.
3. **The D leg is the wall at the crossing points.** Their
   D3n (≤ 4.5e-9) is below the F = 1e-8 floor: they are past
   the margin line but not D-healthy, and they fail a full
   pass on both counts (margin still negative; D3n < F).
4. **The set's margin genuinely strengthened.** The median
   margin improves at every extension step and is 3.3×
   better than at u = 0.90 — the u = 0.98 margin gain is a
   set-level margin effect, unlike 1274's best-point-only
   pattern on this statistic.
5. **The bill is unchanged in kind.** Median scale falls
   monotonically to 1.901e-3 (÷3.2 across the extension,
   ÷14.4 vs the 1267 baseline) and D-health falls
   37 → 23, clearing its collapse line at u = 0.98 by one
   point. Compactness keeps buying margin with scale and
   D-health — but in this range the margin side of the
   ledger, best point *and* median, outran every registered
   collapse line.

## Spend and incidents

Spend {0 audits / 0 screens / 1,680 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's base projection
(EC 120 + scan 1,440 + control 120; contingency untriggered).
One append-only spend file, verified as this phase's own
before first charge; the cap guard read the cumulative file
inside every charge path; no guard fired. Incidents: none.

## What remains

The value direction crosses the registered 10× margin line
at set level at u = 0.98, the top of the registered
extension — and crosses into the D leg: D3n dust at the
crossing points, D-health one point above its collapse
line, scale still collapsing. Whether the D leg can be
lifted at high u without surrendering the margin gain
(composition with a D-carrying channel), whether the
crossing survives u beyond 0.98 toward the trapping edge
(max 2m/r already 0.9811), and whether the outer-edge
crossing cluster is a band-edge artefact of the host's
profile support, are new-registration questions; no
extrapolation past u = 0.98 is charged or implied.
1271's price table stands as the target; its pass remains
a screen. BREP and 982's member remain NOT FTL-legal;
no member standing moved.
