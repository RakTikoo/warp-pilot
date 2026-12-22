# Phase 1333 — The diagonal carrier, coverage pose — MEMO

**Verdict: K2 FAIL.** No stated profile beats the control's 10
points, and no profile converts any point outside the banked
bump's support [24.20375, 24.20825]. Per the registered K2
letter the coverage obstruction is characterised — and the
characterisation is sharper than the registration's hypothesis:
**the tail sign-flip is not the obstruction, and neither is
reach. The obstruction is direction.** Within the
sin²θ-diagonal family the delivered diagonal is everywhere one
fixed direction, [1, 0, −½, −½] up to sign, while 1271's priced
direction rotates across the point set — COMBO-like on the
support block (cosine +0.79…+0.82, the 10 passes) and DUST-like
in the tail (cosine ±0.29…0.32). No radial profile of this
family rotates the delivered direction, so no profile of this
family can convert the tail. The carrier line rests on this
characterisation. 1330's candidate stands exactly where it
stood: a genuine metric carrier paying 10 of 54 priced points.
This is a stage-0 screen result on a fixed host, not a
construction; 1271's pass remains a screen; BREP and 982's
member remain NOT FTL-legal. Ledger untouched.

## 1. Entry controls — ALL PASS (banked before the pose)
- **EC-STACK:** 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0, exact.
- **EC-CANCEL:** amps = 0, profile (a), 120 radii vs 1267's
  banked rows — **diff 0.0, 0 mismatches**.
- **EC-JET:** per profile (a)/(b)/(c), analytic dg/d2 vs FD of
  the direct metric at 3 points: dg err ≤ 9.1e-10, d2-diag err
  ≤ 2.1e-7, halving-invariant (the FD floor; a summed-bump jet
  sign error would read O(1)).
- **EC-PRICE:** 1271's table at diff 0.0 (max dev min_margin
  2.78e-17, D3n 8.13e-20 — 1330's values); all 54 certificates
  re-verified as totals.
- **EC-1330:** profile (a) re-reads 1330's 38 banked pass rows
  through this phase's summed-profile route — **every field at
  diff 0.0**. The generalised instrument is 1330's instrument.
- **Gauge pre-checks:** profile (b) at κ=+3e-6:
  |ΔThat|_F/κ = 52.3 at r = 24.20775 (naive 42.7) and 16.7 at
  r = 24.17525 (naive 13.6) — GENUINE. Profile (c)'s pure tail
  direction (amps [0, +3e-6]): 211.9 at r = 24.18225 (naive
  173.7) and 72.9 at r = 24.17525 — GENUINE. Both ladders spent.

## 2. Pose (as stated in the plan before reading)
1267's host, 1330's frame route, measures and miss rule
verbatim. Carrier γ_ij += sin²θ·δ_ij·F(r) with F a stated sum
of sech² bumps: **(a)** the banked bump (c = 24.205, w =
0.0075), 1330's 16-rung signed ladder; **(b)** the widened bump
(w = 0.03), same ladder; **(c)** the composite — banked bump
(amplitude κ₁ ∈ {3e-4, 1e-3, 3e-3, 1e-2}) plus a tail bump
(c = 24.186, w = 0.0125, the tail span's midpoint) with
independently signed κ₂ ∈ {0, ±3e-4, ±1e-3, ±3e-3, ±1e-2}
(36 combos). All 54 points per rung: 3,672 rows. The
delivered-shape cosine to 1271's priced shape is banked per
point per profile (every row; summary in
`p1333_cosine_table.json`).

## 3. Reads — same 10 points under every profile
| profile | rows | pass rows | pass points | outside passes |
|---|---|---|---|---|
| (a) control | 864 | 38 | 10 | 0 |
| (b) widened | 864 | 16 | 10 | 0 |
| (c) composite | 1,944 | 318 | 10 | 0 |

Profile (a)'s miss anatomy reproduces 1330's exactly (SHAPE
680, PAIR 104, SCALE 36, MARGIN-RESIDUAL 6). Profile (b)
passes only at κ ∈ {3e-3, 1e-2} — the gentler jets need more
amplitude to reach scale — and its SHAPE count is 683.
Profile (c)'s support passes are robust across the whole
(κ₁, κ₂) grid (318 rows; every κ₂ value passes): the tail bump
neither helps nor harms the support. Pair-blocked near-passes
outside the support (margins/D3n met, Type-I failed): **zero**
under every profile — the between-case does not arise.

## 4. The characterisation (the deciding reads)
- **One delivered direction.** At the support (profile (a),
  κ=1e-3) the delivered diagonal is [+0.7013, −0.0, −0.3507,
  −0.3507]; at the far tail (profile (c), amps [1e-3, −1e-2])
  it is [+0.6011, +0.0009, −0.3012, −0.3012] — the same
  [1, 0, −½, −½] direction. The radial profile sets the sign
  and the scale of the delivery at each point; it does not set
  its direction.
- **The priced direction rotates.** On the support block the
  priced form is COMBO-like and the fixed delivered direction
  aligns (cosine +0.79…+0.82). In the tail the priced form is
  DUST-like ([1, 0.05, 0.91, 0.05]-proportioned at the dust
  points) and the same delivered direction reads cosine
  ±0.29…0.32. Across all **2,992 outside-support rows** of the
  three profiles, **zero** reach cosine ≥ 0.5; the best outside
  cosine anywhere is +0.317, and the best outside min_margin
  is −0.00128 — the dust point's own deficit scale, never
  approached.
- **The sign-flip is not the obstruction.** κ₂ < 0 flips the
  far-tail cosine from −0.317 to **+0.317**, as designed — and
  those rows still fail SHAPE, with min_margin ≈ −0.0017 at
  scale_ratios up to 558. 1330's anti-aligned tail was a sign;
  flipping it changes nothing that binds.
- **Reach is not the obstruction.** Profile (c) delivers
  scale_ratio up to ~560 at the far tail with the pair held
  closed (Type-I) and D3n healthy (2.3e-2 at the dust point).
  The carrier delivers ample stress at the tail; it is the
  wrong shape there.
- **Widening is inert on direction.** Profile (b)'s far-tail
  cosines equal profile (a)'s to three decimals at every tail
  point (−0.317, −0.313, −0.309, …): a wider bump of the same
  form delivers the same direction, more smoothly.

**Answer to the registration's named question:** the tail
sign-flip is not structural in the sense that matters — it is
freely flippable by an independently-signed tail bump. What
*is* structural to the sin²θ-diagonal family is the delivered
direction itself: fixed, point-independent, and misaligned
with the priced direction everywhere off the support block.
Converting the tail would need a carrier whose delivered
direction varies with r — a different carrier form, not
another radial profile of this one.

## 5. Spend and incidents
{0 audits / 108 screens / 3,812 refined} vs caps {40 /
120,000 / 6,000} — exactly the plan's projection (EC 180 +
pre-checks 4, of which (b)'s 2 rows are reused by its ladder,
+ reads 3,632 new of 3,672 total). One append-only spend file
verified as this phase's own before first charge; guard
inside charge() on every path; reads banked per tranche as
JSONL appends with fsync; drivers detached under setsid.
- **I-1333-1:** first EC launch crashed in EC-JET on a lib
  transcription defect (metric_direct referenced Fv before
  its definition insert landed) after EC-CANCEL had passed.
  Lib fixed; spend file reset; EC stage re-run clean
  end-to-end. No pose read had run.
- **I-1333-2:** second EC run crashed in the (b) pre-check on
  a float-key mismatch (banked radius 24.207749999999997 vs
  the decimal literal — the I-1273-1 mechanism), after
  EC-CANCEL/EC-JET/EC-PRICE/EC-1330 had all passed. Repaired
  with tolerance key lookup; spend file reset; EC stage
  re-run clean end-to-end (all controls at diff 0.0 in the
  final run). No deciding read affected by either incident.

## 6. What remains
Per the K2 letter the carrier line rests on this
characterisation. 1330's candidate (10 of 54 points paid by a
genuine metric carrier) stands; its open items are unchanged
in kind — carrier realisation (what field sector carries a
θ-shaped diagonal γ) and scope (other angles, the β sweep,
the continuum defence) — and this phase adds the directional
constraint any successor carrier must meet: its delivered
diagonal direction must be able to rotate with r to follow
1271's priced direction (COMBO-like on the block, DUST-like
in the tail). No successor is charged here. BREP and 982's
member remain NOT FTL-legal at every outcome.
