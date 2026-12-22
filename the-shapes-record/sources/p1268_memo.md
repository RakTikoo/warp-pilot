# Phase 1268 — Spin With the Strength Held Up — MEMO

**Verdict: K2 FAIL.** The composition does not pass a
single point at any rung — **0/120 full passes at ×1, ×3,
×10 and ×30** (β = 1.0) — and it fails on its premise:
amplifying the diagonal carriers does **not** hold the
block's scale up. Band-median s never rises across the
ladder (0.02481 / 0.02481 / 0.02456 / 0.02229, standard
median), while the margins stay negative at **every**
Type-I point at every rung. Per the registered bars, K2
fires on its second limb throughout, with the per-rung
anatomy banked below. Charged in ledger entry 2476 as
the follow-up the failure rule requires on Phase 1267's
between-bars landing. Registration:
`p1268_registration.md`; statement before running:
`p1268_plan.json` (novelty control, amplification form,
ladder, charge table, break-direction rule). Spend: ONE
append-only file, `p1268_spend.jsonl`; cap guards hard,
read inside `charge()` before every tranche.

## 1. Novelty control — PASS to proceed

The composition (frame-drag carrier at 1267's
cancellation scale composed with amplified diagonal
carriers on the smooth host) appears in no phase record:

- **1267** posed rotation alone, carriers at ×1, and
  named this exact composition as not decided and not
  charged there (its memo §7: "rotation composed with
  diagonal content at non-base amplitudes… is NOT
  decided by this phase"). Entry 2476 charges it here.
- **1253** measured the carriers at ×1 with no rotation
  and the pair open everywhere — no Type-I points
  existed to supply margins to; a different regime.
- **1266** shapes a non-rotating host by angle; **1264**
  poses the σ sector without rotation. Neither composes
  rotation with carrier amplification.
- Ledger grep: all 30 "amplif" hits are in unrelated
  senses (write/dose/Hermite/taper amplitude scalings on
  other lines). Route-use: `_tcov_mp_rot` has exactly
  two consumers on the record — 1144's member and
  1267's host at ×1 carriers.

## 2. Entry controls — ALL PASS

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 /
  1.14.0 — matches the 1252/1253/1267 record.
- **EC-ROT0** (1267's zero-amplitude control redux):
  this phase's ×1 host at ε = 0 through
  `_tcov_mp_rot` reproduces **1267's banked ε = 0 rows —
  240 rows, both betas, every banked field including
  block, diag and block_evals — at diff 0.0, zero
  mismatches**.
- **EC-CANCEL**: the ×1 host at ε = +0.04, β = 1.0
  reproduces **1267's banked cancellation grid — 120
  rows, every field — at diff 0.0, zero mismatches**.
  These rows double as the ladder's ×1 rung.

*Reporting note:* 1267's memo quotes the ε = +0.04
band-median s as 0.02563; that is the upper of the two
middle values of its s set. The standard median of the
identical rows (EC-CANCEL: diff 0.0) is 0.02481. A
summary-convention difference in the predecessor's
reporting; no deciding read is affected. This phase
uses the standard median throughout.

## 3. The host and the ladder, as stated before running

1267's host verbatim at ε = +0.04 (frame-drag carrier
in 1144's form, u = (S(r)(−β + εY), −εS(r)X, 0),
Ω(r) = εS(r)) plus the diagonal carriers amplified.
**Amplification form** (stated in the plan): each
Taylor mode's derivative jets scale by the rung factor,
anchor values held verbatim — (a0, k·a1, k·a2),
(m0, k·m1, k·m2). The anchor values are the host's base
state (lapse level; compactness 2m0/r = 0.5014):
scaling them would change the host rather than amplify
its carriers (k ≥ 3 would collapse exp(2a0); k ≥ 2
would flip the sign of 1 − 2m/r). _S is not amplified —
it is the shift carrier whose unwinding closes the
pair. _sigma ≡ 0 verbatim; the σ sector is not used as
an additional carrier here. Ladder **×1 (control), ×3,
×10, ×30** at β = 1.0 on 1252's grid verbatim (120
radii, θ = π/2, dps 50, one assembly evaluation per
point); control row β = 0.1363 at the best rung.

## 4. The reads, per rung (β = 1.0; 1267 baselines in brackets)

| rung | pass [0] | Type-I [54] | D3n-healthy [52] | best min margin [−1.37e-3] | band-median s [0.026] |
|---|---|---|---|---|---|
| ×1 | 0 | 54 | 52 | −1.3681e-3 | 0.02481 |
| ×3 | 0 | 54 | **54** | −1.2524e-3 | 0.02481 |
| ×10 | 0 | 45 | 45 | −2.5221e-3 | 0.02456 |
| ×30 | 0 | 54 | 52 | −3.2053e-3 | 0.02229 |

**×3 — break direction (ii), margins hold.** The Type-I
set is *identical* to ×1 (the same 54 radii,
24.17525–24.20825), and the D leg completes: every
Type-I point is now D3n-healthy (54/54; the two
dust-D3n points at ×1 clear the floor). But every
Type-I point still fails a margin — SEC binding at 44,
DEC at 10, exactly as at ×1 — and the best margin
improves only ~8% (−1.3681e-3 → −1.2524e-3, at the
innermost radius in both cases). The scale does not
move (median s −0.02%).

**×10 — break direction (ii) dominant, with a partial
inner-edge reopening.** The pair reopens at the 9
innermost radii (24.17525–24.17925 leave the Type-I
set; Type-I 54 → 45, all 45 D3n-healthy). Per the
pre-registered rule the reopening clause does not fire
(45 ≥ 28; anatomy im_over_scale 0.630 < 0.9), so the
dominant break is the margins: still negative at every
Type-I point, best worsened to −2.5221e-3. Scale flat.

**×30 — break direction (ii) dominant, with (iii)
scale falls further.** The Type-I count returns to 54
but the set migrates: 17 mid-band radii
(24.18075–24.18825, 24.19675) are lost and 17 outer
radii (24.22675–24.23475) gained. The binding margin
flips SEC-led → DEC-led (38 DEC / 16 SEC). Best margin
worsens to −3.2053e-3; band-median s falls 10.2%
against ×1.

**The anatomy point** (r = 24.20025, non-Type-I at
every rung, as in 1267): the pair's closure erodes
monotonically as the carriers grow — im_over_scale
0.6223 (×1) → 0.6232 (×3) → 0.6303 (×10) → 0.6900
(×30) — while flux02 barely moves (0.08711 → 0.08666)
and s falls (0.10913 → 0.10178).

**Control row** (β = 0.1363 at the best rung, ×3 —
best by the stated rule: all rungs pass 0; Type-I
54/54/45/54; ×3's best margin the shallowest):
**0/120 Type-I, 0 passes**, D3n_max −3.0e-4. As in
1267, the cancellation is a β = 1 phenomenon; at
β = 0.1363 the same ε overwhelms the boost and the
amplified carriers change nothing.

## 5. What the reads say

The composition's premise was that the carriers could
hold the block's scale up while rotation holds the pair
closed. The measurement refuses the premise at its
first step: **thirty-fold amplification of the diagonal
carriers' jets does not raise the block's scale at
all** — the median is flat through ×10 and falls at
×30. The added diagonal stress does not reach the
block's scale in the pair-closed regime. This is 1253's
lesson — diagonal content does not reach the block —
repeating in the new regime, where this time there
*were* Type-I points waiting for the supply.

What the carriers do reach is the D leg's dust: at ×3
and ×10 the D leg is healthy at every Type-I point.
But D3n_max is unmoved (~2.78e-4 at every rung) and
the margin/D3n anti-correlation of 1267 persists
unchanged — where D3n is largest (r = 24.20775) the
margin is −0.215 at every rung. The margins, the
actually-binding condition, respond ~8% at ×3 and then
degrade monotonically; and the pair's closure itself
erodes as the carriers grow (anatomy im_over_scale
rising, the inner edge reopening at ×10, the Type-I
set migrating at ×30). Rotation holds the pair closed
only near base carrier amplitude — and at base
amplitude there is no strength to hold up. The
pair/scale trade-off is structural in this composition.

## 6. Verdict basis

- **K1p**: ≥ 12/120 full passes at some rung. Read:
  0 at every rung. **Not met.**
- **K2**: at every rung the composition breaks one way
  or the other. The margins stay negative at every
  Type-I point at **every** rung (the bar's second
  limb, verbatim), and the first limb engages partially
  (inner-edge reopening at ×10; set migration at ×30)
  without the Type-I count ever collapsing toward 0.
  Per-rung anatomy banked in §4 and in
  `p1268_verdict.json`. **K2 fires.**

## 7. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 0 | 200,000 |
| refined | 840 | 6,000 |

840 refined is exactly the projected total in the
plan's charge table (EC-ROT0 240 + EC-CANCEL/×1 120 +
ladder 360 + control row 120). No incidents. The
§2 reporting note (1267's median convention) affected
no deciding read.

## 8. What remains

The registered question is decided at kill-test depth:
the rotation × amplified-diagonal-carrier composition
does not pass points, and its premise is refuted by
measurement. Not decided here, and not charged: a
radially profiled ε(r) cancelling the shift only where
the flux binds (1267's other named remainder), and any
composition on a different host genus. 1267's
structural finding — the flux obstruction is breakable
by a frame-drag carrier — stands untouched, as do
Gate-68's standings. BREP and 982's member remain NOT
FTL-legal at every outcome.

No ledger append by the coordinator; this memo and
`p1268_verdict.json` are the record.
