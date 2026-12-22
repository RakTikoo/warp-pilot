# Phase 1280 — Memo: the box profile — a flat slope with rounded corners

**Verdict: BETWEEN BARS.** Spend {0 audits / 0 screens / 960
refined} vs caps {40 / 120,000 / 6,000} — exactly the plan's
projection. Records: `p1280_plan.json` (stated before reading),
`p1280_entry_controls.json`, `p1280_reads.json`,
`p1280_zone_census.json`, `p1280_verdict.json`,
`p1280_spend.jsonl`.

## 1. Novelty control — PASS

No flat-slope (boxcar-derivative / trapezoidal) host profile
exists anywhere in the record. Ledger greps: "boxcar" 0;
"trapezoid" 10 hits, all trapezoidal *quadrature* rules in
unrelated phases; "flat slope" / "linear ramp" 1 hit each —
entry 2497 itself (this phase's charge). Memo greps over
`phase*/results/*.md`: "trapezoidal" hits are all quadrature
(phases 121, 1217, 1226, 124, 270). The standing host is the
tanh (1252/1253: slope nowhere constant, second jet
sign-changing across the whole transition); the write family's
bumps have peaked derivatives, not boxcar derivatives. The
pose is new.

## 2. Entry controls — ALL PASS

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — identical to the banked record.
- **EC-PROFILE**: the box profile's construction checks at
  dps 50, all exact: S(a) = S0 and S(b) = 0 (deviation 0.0);
  total drop = S0 (deviation 0.0, and an independent mp.quad
  of −S′ over [a, b] reproduces S0 with deviation 0.0);
  S′(a) = S′(b) = 0; S′ = −q exactly at three mid-ramp points,
  q = S0/0.0135 = 2.1473307075070804444; S″ = 0 at the mid-ramp
  points and at all four breakpoints.
- **EC-ROUTE**: 1253's tanh host read through this phase's
  route over the full 240-point grid reproduces every banked
  field of `p1253_reads.json` (typeI, D3n, min_margin, s,
  im_over_scale, the 3×3 block, flux02, flux20, gap02,
  cure_ratio, nec/wec/sec/dec/rho, pass) at **diff 0.0 — 0
  mismatches in 240 points**.

## 3. The pose (stated in the plan before reading)

1253's all-carrier host verbatim except the shift profile:
S_box with S0 = 0.028988964551345586, centre R = 24.205, the
transition spanning [R − w, R + w] = [24.1975, 24.2125]
(2w = 0.015 as 1252). |S′| rises 0 → q across the inner
corner [24.1975, 24.199] and falls q → 0 across the outer
corner [24.211, 24.2125] following the cubic smoothstep
φ(x) = 3x² − 2x³ (corner width c = 0.0015 = 20% of the
half-width each side); |S′| = q constant across the mid-ramp
[24.199, 24.211]. S is C² at every breakpoint; S″ ≡ 0 on the
plateaux and the mid-ramp, surviving only in the two corner
zones. Analytic jets throughout. Zones: inner plateau 45
points, inner corner 3, mid-ramp 24, outer corner 3, outer
plateau 45.

## 4. The reads — the box relocates the fingerprint

Passes: **0/120 at β = 1.0 and 0/120 at β = 0.1363.** Type-I:
90/120 at each beta — every plateau point, and **no point of
the transition** (corners or mid-ramp) at either beta.

| zone | n | Type-I | im_over_scale (β=1, med) | what fails |
|------|---|--------|--------------------------|------------|
| inner plateau | 45 | 45 | 0 | D3n dust only (D3n ≈ 3.0–3.7e-12; margins + , ratio +0.72) |
| inner corner | 3 | 0 | 0.9992 | pure flux (s ≈ 16.8–30.2, cure ratio ≈ 0.04) |
| mid-ramp | 24 | 0 | 0.0220 | residual flux + D3n dust (−9.0e-9…−7.4e-12) |
| outer corner | 3 | 0 | 1.0000 | pure flux (cure ratio ≈ 0.0004) |
| outer plateau | 45 | 45 | 0 | D3n dust only (D3n ≈ 2.4–2.9e-12; ratio +0.77) |

β = 0.1363 is the same picture (mid-ramp im_over_scale median
0.0624; corners ≈ 1.0000; plateaux Type-I, D-dust only).

The decisive comparison is against the tanh over the same
radial window [24.1975, 24.2125) at β = 1.0: the tanh's median
im_over_scale there is **0.9997**; the box's is **0.0251**. At
1252's anatomy address r = 24.20025 (a mid-ramp point), the
tanh read flux02 = 3.942071, s = 3.942071, im/s = 0.9998; the
box reads flux02 = 0.004380, s = 0.046128, im/s = 0.0317, with
diagonals (0.046128, 0.046046, 0.045872) — a nearly isotropic
block. Removing the second jet from the band's bulk collapses
the flux dominance there by ~40×. What it does not do is
close the pair: the mid-ramp cure ratio (gap02 / 2|flux02|)
is 0.0152 median (0.0292 at the anatomy address) — the
diagonal gap still cures only ~1.5–3% of the residual flux —
and D3n is negative dust at every mid-ramp point. The
corners, where the second jet now concentrates, are the
worst points on the grid (im_over_scale 0.999–1.000 at both
betas; at r = 24.19825, flux02 = s = 30.245).

## 5. Verdict basis

- **K1p does not fire.** Passes 0 at both betas; mid-ramp
  Type-I points with min_margin/s ≥ −0.5: 0 (no mid-ramp
  point is Type-I; its margins are undefined).
- **K2 does not fire as stated.** Its pass clause fires
  (0 passes at both betas), but its ratio clause does not:
  the mid-ramp carries no margin/s to sit inside the
  −1.3…−1.6 band — its failure is a near-closed pair plus
  dust-negative D3n, a weaker and different failure; and the
  plateau ratio is +0.72/+0.77, not the band. The "corners
  no better" expectation holds in the type sense (corners
  are pure flux, the grid's worst).
- **BETWEEN BARS.** The box neither breaks the fingerprint
  (K1p) nor leaves it untouched (K2): it *relocates* it —
  out of the band's bulk, where pure constant slope nearly
  closes the pair, and into the corners, where it is total.

**The parent's pre-stated prediction (entry 2497), assessed
explicitly.** Held: the verdict direction (the box opens
nothing — no pass, no Type-I point in the transition, at
either beta) and "the corners are worse" (they are the worst
points measured). Failed: the mechanism clause. The mid-ramp
does not re-form the −1.3…−1.6 fingerprint margin ratio; it
has no margin ratio, and its flux dominance collapsed ~40×
once the second jet left the bulk. In the band, the
fingerprint's flux dominance was largely second-jet-carried.
The theory stands corrected on the record to that extent:
the first jet alone leaves a near-closed pair (cure ratio
~0.015) with dust-negative D3n — not a pass, but not the
predicted ratio either.

## 6. Incidents

None. One append-only spend file, this phase's own, verified
before first charge; the guard sat inside every charge path
and never fired; tranches banked as they completed (EC-ROUTE
480 + reads 480 = 960 refined, exactly the projection).

## 7. What remains

The mid-ramp's near-closed block is a new quantitative fact:
under pure constant slope the demanded block is nearly
isotropic with a residual flux the diagonal gap cures only
at ~1.5–3% — the 1253 gap anatomy restated at a far smaller
scale. No new gap channel is posed by this phase. The
plateau points fail only on the standing carrier-set D dust
(~3e-12). The literal box-shaped bubble (Door 2 of entry
2493) is untouched by this phase, as registered. 1271's pass
remains a screen; BREP and 982's member remain NOT FTL-legal;
no standing moved.
