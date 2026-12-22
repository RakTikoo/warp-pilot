# Phase 1285 — Memo: the fixed DEC deficit — the value content against a constant

**Verdict: K2 FAIL** — on limb 2, with limb 1 refuted by
measurement. The value content reaches the deficit's
magnitude on both ladders — it moves, monotonically, up to
86% of the way to zero — but it never cancels it as an
offset: at every point at every rung of both ladders,
min_margin ≈ −s with margin/s = −1.0011 (within ±0.002
everywhere). The deficit is not a constant added to the
block; it IS the block's scale, read on the DEC leg. The
value ladders shrink the block (s median 0.1844 → 0.0316
on the _m ladder, → 0.0250 on the _a ladder) and the
deficit follows s down in exact proportion, while the D
leg — healthy at 21/24 at the control — bleeds
monotonically and is below F at all 24 points at both top
rungs. The deficit closes at no point anywhere. The
mid-ramp is priced: pair closable (spin, untouched by the
value content), and one DEC deficit identical to the
block scale, closable only in the vacuum limit where the
D leg is dust. The box line's mid-ramp closes with its
number named: margin/s = −1.0011.

Registration: `p1285_registration.md` (ledger entry 2507).
Plan (pose, ECs, charge table, response estimate, the
(b) trigger, best-rung rule, bars with their
operationalisation — all stated before reading):
`p1285_plan.json`.

## 1. Entry controls — ALL PASS

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — match.
- **EC-BOXSPIN** (24 refined): 1282's box+spin host at
  ε = +0.04 through this phase's route (1280's box host
  wrapped `'p1282_rot'`, `read_rot`) reproduces 1282's
  banked ε = +0.04 mid-ramp rows at **diff 0.0 on every
  field of all 24 rows** (REPRODUCTION, same code path).
  Assertions exact: Type-I 24/24, D3n ≥ F at 21/24, the
  deficit statistic (median min_margin) recomputed from
  the banked rows = **−0.18464425638335755**, range
  [−0.18481, −0.18425] — the banked ~0.1845.

## 2. The pose and ladders (as stated in the plan before reading)

1282's box+spin host at ε = +0.04 verbatim (ε held; the
spin dose is not varied), plus the value content on two
ladders, one at a time, jets verbatim throughout (1274's
pose):

- **(a) the _m anchor** raised by Δ ∈ {0.05, 0.2, 0.8,
  3.2, 5.0}. Sizing (stated in the plan): the B-channel
  estimate dB/dΔ = 2B²/r ≈ 0.333 per unit Δ puts an
  O(1)-responding cancelling Δ at ~0.55; the ladder
  brackets it by >1 decade on both sides; 1274's measured
  pointwise response (~2.2e-4 per unit Δ, dust margins,
  tanh host) was stated as the pessimistic anchor.
- **(b) the _a anchor** raised by Δa ∈ {0.05, 0.15,
  0.45, 1.0} (lapse-factor multipliers e^{2Δa} = 1.105 /
  1.350 / 2.460 / 7.389), from the unshifted host.
  **Trigger (stated before reading): (b) runs iff (a)
  produces no K1p rung.** (a) produced none, so (b) ran
  in full.

Reads: the 24 mid-ramp points, θ = π/2, β = 1.0, dps 50,
one `read_rot` evaluation per point, the three legs
reported separately at every rung.

## 3. The reads — the three legs separated

Pair leg: **closed at every rung of both ladders** —
Type-I 24/24 everywhere, im_over_scale max = 0.0000
everywhere. The value content never disturbs spin's
closure. min_margin is DEC-bound at all 24 points at
every rung.

| rung | deficit median | moved | D3n ≥ F (of 24) | s median | margin/s (all 24) |
|---|---|---|---|---|---|
| EC (Δ=0) | −0.18464 | — | 21 | 0.1844 | −1.0011 |
| (a) Δ=0.05 | −0.18311 | 0.8% | 21 | 0.1829 | −1.0011 |
| (a) Δ=0.2 | −0.17852 | 3.3% | 20 | 0.1783 | −1.0011 |
| (a) Δ=0.8 | −0.16017 | 13.3% | 20 | 0.1600 | −1.0011 |
| (a) Δ=3.2 | −0.08673 | 53.0% | 15 | 0.0866 | −1.0011 |
| (a) Δ=5.0 | −0.03165 | 82.9% | 0 | 0.0316 | −1.0009 |
| (b) Δa=0.05 | −0.16709 | 9.5% | 20 | 0.1669 | −1.0011 |
| (b) Δa=0.15 | −0.13684 | 25.9% | 19 | 0.1367 | −1.0012 |
| (b) Δa=0.45 | −0.07515 | 59.3% | 13 | 0.0750 | −1.0016 |
| (b) Δa=1.0 | −0.02506 | 86.4% | 0 | 0.0250 | −1.0033 |

Full passes: **0 at every rung**. The deficit closes at
**no point at any rung** (the closest point anywhere is
the innermost mid-ramp point at (b) Δa = 1.0:
min_margin −0.02506 against its own s = 0.0250, D3n
7.86e-9 < F).

Three measured facts:

1. **The deficit is movable — limb 1 is refuted.** Both
   value channels move it monotonically and
   substantially (the _a channel faster per rung: 86.4%
   at Δa = 1.0; the _m channel 82.9% at Δ = 5.0). The
   response is far above 1274's pessimistic anchor and
   in the B-channel estimate's regime. A constant
   deficit was the right shape to aim a value term at —
   and the value term does reach it.
2. **But it is not an offset — it is the scale.**
   margin/s = −1.0011 at every one of the 240 ladder
   points (medians per rung −1.0009…−1.0033; the full
   range across both ladders is within ±0.002 of the EC
   value). The ladders do not subtract anything from
   the deficit; they shrink the whole block, and the
   deficit — identically −s on the DEC leg at this
   address — shrinks with it. There is no rung, and no
   point, at which the ratio moves. Cancelling the
   deficit by this route is the vacuum limit itself.
3. **The D leg pays for the shrinkage, monotonically.**
   D3n ≥ F falls 21 → 20 → 20 → 15 → 0 along ladder (a)
   and 20 → 19 → 13 → 0 along ladder (b); the D3n range
   compresses downward throughout (EC: 6.24e-9…6.13e-8;
   (a) Δ=5.0: 4.09e-9…8.66e-9 — every point below F).
   Already at the second rung of each ladder the D leg
   is below its EC health while the deficit has moved
   only 3–10%. The DEC recovery and the D health never
   coexist: as in 1274/1276, the margin gain is a
   shrinkage race, and here the D leg loses it before
   the deficit closes — the deficit in fact never
   closes at all.

### Plateau guard (best rung (b) Δa = 1.0, by the stated rule)

90/90 Type-I, 90/90 margins ≥ 0 (min_margin
+4.27e-6…+4.35e-6, DEC-bound), margin/s median +0.751,
D3n ≥ F at 0/90 (max 4.01e-12) — the plateau character
is exactly 1280's banked character (Type-I, margins
positive at ~+0.72/+0.77 of scale, failing only on the
standing carrier-set D dust). The winning rung's value
shift neither gains nor damages the plateaux.

## 4. Verdict basis

- **K1p does not fire.** No rung has ≥ 6 (or any) full
  passes; the count is 0 at all nine ladder rungs.
- **K2 fires on limb 2.** At every rung, the D leg is
  degraded below its EC health (D3n ≥ F < 21) from the
  second rung onward on both ladders, and at the first
  rungs — where the D leg is still at EC health — the
  deficit closes at no point; there is no rung at which
  the deficit closes at even one point with the pair
  closed at all 24 and the D leg at its EC health. The
  D leg breaks before the deficit closes at every rung,
  in the bar's own terms.
- **Limb 1 does not fire** — stated plainly, since the
  bar's gloss ("a fixed DEC offset no local value
  content reaches") is refined by this measurement:
  the value content DOES reach the deficit's magnitude.
  What it cannot do is cancel it as an offset, because
  the deficit is not an offset: it is the block's own
  scale on the DEC leg (margin/s = −1.0011 at all 240
  points), and the only direction the value content
  moves it is the shrinkage direction, which the D leg
  does not survive. The mid-ramp closes with its number
  named: **−s, margin/s = −1.0011, invariant under both
  value ladders**.

## 5. Spend

{0 audits / 0 screens / 330 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's projection
(EC-BOXSPIN 24 + ladder (a) 120 + ladder (b) 96 +
plateau guard 90). One append-only spend file
(`p1285_spend.jsonl`, this phase's own, verified before
first charge); the cap guard read the cumulative file
inside `charge()` before every point read; never fired.
Every row banked to disk immediately after its read.

## 6. Incidents

None. No read errors were banked at any rung (0 error
rows in 240 ladder reads, 90 guard reads, 24 EC reads);
no driver required repair or relaunch.

## 7. What remains

- The box line's mid-ramp is closed with its anatomy
  complete: pair closable by spin (1282), D liftable by
  spin (1282), and the DEC deficit identical to the
  block scale — a value offset does not exist at this
  address for the value content to cancel. What would
  reopen it is a mechanism that changes the block's
  margin/s ratio itself at the mid-ramp — the
  fingerprint quantity — not a larger dose of anything
  priced here. Not charged.
- The corners stand as 1282 left them (pure flux except
  the inner corner's ε = +0.04 state); the plateaux
  stand as 1280 left them (D-dust only). Neither was
  this phase's address.
- 1282's K2 and 1280's BETWEEN BARS stand untouched.
  1271's pass remains a screen; nothing here is a
  construction or a continuum statement. BREP and 982's
  member remain NOT FTL-legal.
