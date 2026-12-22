# Phase 1275 — Memo: the counter-rotating wall (differential rotation with a zero crossing)

**Verdict: K2 FAIL.** Spend {0 audits / 0 screens / 1,326 refined}
vs caps {40 / 120,000 / 6,000}. Records: `p1275_plan.json`
(stated before reading), `p1275_entry_controls.json`,
`p1275_ec_rows.json`, `p1275_reads.json`,
`p1275_summary.json`, `p1275_verdict.json`,
`p1275_spend.jsonl`.

## 1. Novelty control — PASS

A free-profile / sign-changing / differential-rotation pose has
never been run on any host or member. Ledger-wide greps
("differential rotation", "counter-rotat*", "zero crossing",
"Omega(r) = Omega0", "tanh((r"), registration/memo greps across
`phase*/results`, and entry 1833 read in full. Every prior
rotation read is one of:

- **Constant dose on the member genus**: 1144/Gate-68
  (eps = +2e-3); Phases 802/805/806, whose "counter-rotation" is
  a *uniform* eps = −2e-3 — one sign applied to the whole
  object, "counter" naming the dose's sign, not a radial sign
  change; Phase 824's constant-dose scoping.
- **Slaved profile on the smooth host**: 1267/1268's
  Omega = eps·S(r) — single-signed on the band (S > 0), zero
  only where S itself dies, its gradient slaved to S′.
- The Phase ~123 "counter-rotating bed" is counter-streaming
  *matter* in the wormhole-era line — a different object (1271's
  own novelty control characterised the counter-rotat* hits the
  same way).

No pose gives Omega an independent radial profile, and none has
an in-band zero crossing. The pose is new.

## 2. Entry controls — ALL PASS at diff 0.0

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — identical to the banked record.
- **EC-ROT0**: Omega ≡ 0 through `_tcov_mp_free` reproduces
  1253's banked grid, 240 rows, every banked field, 0
  mismatches.
- **EC-1267**: Omega = +0.04·S(r) (spec mode epsS) reproduces
  1267's banked eps = +0.04 rows, 240 rows, every shared field,
  0 mismatches. The free-profile transcription reduces to the
  slaved assembly exactly, jets included.

## 3. The pose (stated in the plan before reading)

1144's assembly (`_tcov_mp987`'s body) with the shift covector
u = (−β·S(r) + Ω(r)·Y, −Ω(r)·X, 0) and
g_tt = −E + Ω·(−2β·S·Y + Ω·(X²+Y²)) (= |u|² − β²S²; the γ⁻¹
correction cancels identically since n·u = −β·S·n_x exactly).
All jets analytic, including the Ω′ and Ω″ terms the slaved
case hides in the carrier jets. Profile
Ω(r) = Ω0·tanh((r − 24.205)/w_Ω), so Ω = 0 at the band centre
with |Ω′| maximal there (= Ω0/w_Ω). **Orientation**: Ω0 > 0 on
every rung — Ω < 0 inside the band centre, > 0 outside:
counter-rotating against 1267's positive-eps sense inside,
agreeing outside. Host: 1253's all-carrier host verbatim.
Grid: 1252's 120 points, θ = π/2, dps 50. Ladder: Ω0 ∈
{0.02, 0.04, 0.08} × w_Ω ∈ {0.00375, 0.0075} at β = 1.0; the
best rung (R6 by the stated rule) also read at β = 0.1363.

## 4. The reads

| rung | Ω0 | w | passes | Type-I | best min_margin | crossing n | crossing pair-closed | crossing at K1p margin | best crossing pair-closed margin |
|------|-----|------|--------|--------|-----------------|-----------|----------------------|------------------------|----------------------------------|
| R1 | 0.02 | 0.00375 | 0 | 4 | −516.36 | 16 | 4 | 0 | −516.36 |
| R2 | 0.02 | 0.0075 | 0 | 10 | −64.09 | 30 | 10 | 0 | −64.09 |
| R3 | 0.04 | 0.00375 | 0 | 8 | −1136.74 | 16 | 8 | 0 | −1136.74 |
| R4 | 0.04 | 0.0075 | 0 | 18 | −19.07 | 30 | 18 | 0 | −19.07 |
| R5 | 0.08 | 0.00375 | 0 | 14 | −453.44 | 16 | 14 | 0 | −453.44 |
| R6 | 0.08 | 0.0075 | 0 | 26 | −299.0 (grid) | 30 | 26 | 0 | −299.0 |
| R6 @ β=0.1363 | 0.08 | 0.0075 | 0 | 26 | −285.41 | 30 | 26 | 0 | −285.41 |

## 5. Anatomy — the exemption is real; the delivered shape is the wall

Three measured facts:

1. **The pair closes only at the crossing.** At every rung,
   *every* Type-I point lies inside the crossing neighbourhood
   |r − r_c| ≤ w_Ω (max offset < w_Ω in each rung), and the
   pair never comes close outside (R6's non-Type-I points have
   im_over_scale ≥ 0.576). The stress carried by the gradient
   of the cancelling field is indeed free where the field
   vanishes — as a pair-closer, the mechanism works exactly
   where posed, and the β = 0.1363 control shows the same
   character (26 Type-I, all in the crossing), so it is not a
   β = 1 cancellation artefact like 1267's.
2. **The scale does not collapse — it grows as Ω′².** At the
   innermost crossing points, s/(Ω0/w_Ω)² = 17.6–18.6 across
   all six rungs: the delivered stress is carried by the
   gradient squared, at full and even enormous scale
   (s up to ~8,000 at R5's innermost points, vs 1267's
   collapsed median 0.026). D3n is healthy at all 80 Type-I
   points (0 below F).
3. **The margins fail in exact proportion to that scale.**
   The block at the innermost points has a fixed shape,
   diag ≈ (+s/3, +s/3, −s) with flux02 ≈ ±(0.06–0.13)s, and
   min_margin/s = −1.31…−1.33 at all 12 innermost points
   (NEC-bound at all 12; NEC 67 / SEC 13 over the 80 Type-I
   points). Scaling the slope scales the stress and the
   failure together; the best crossing pair-closed margin
   anywhere is −19.07 (R4), ~7,000× worse than the K2 line
   and ~14,000× worse than 1267's baseline.

The trade-off has moved, not broken: 1267 paid for pair
closure with scale collapse; 1270's river shift delivered
scale with margins negative in proportion; the gradient
carrier delivers scale *and* pair closure, and pays with a
fixed wrong-shaped block. The scarce commodity is still the
margin structure of the delivered stress, not its type, its
scale, or its location.

## 6. Verdict basis

K1p fails on both limbs (0 passes everywhere; 0 crossing
points at the −1.37e-4 margin line vs the ≥ 12 bar). K2 fires
on both clauses: 0 passes at every rung, and no crossing
pair-closed point with margin better than 2× the 1267
baseline (best −19.07 vs the −2.736e-3 line). Differential
rotation with a zero crossing is priced and closed at
kill-test depth on the smooth host.

## 7. Incidents

- **I-1275-1**: the first smoke read used a decimal-literal
  radius (24.20025) instead of the grid float
  (24.200249999999997); the ~1e-13 field mismatches were the
  1-ulp point shift amplified by the wall's radial jets, not
  a route error. Resolved by an isolation diagnostic (both
  assemblies on one host at one point: Tcov identical to 30
  digits) and a corrected smoke at the grid float (diff 0.0
  on every field, both specs). Charges 2 + 2 + 2 = 6 refined,
  all in the phase spend file; no deciding read affected —
  the full ECs then passed at diff 0.0 over all 480 rows.
- **I-1275-2**: the first host-driver launch's log redirect
  failed in that shell invocation (its tail reported no log
  file) while the driver itself ran to completion and banked
  all 840 rows; the relaunch found pending 0, charged nothing
  further, and recomputed the rung stats from the banked rows.
  No double charge; totals verified against the registered
  job set (840 rows; spend 1,326 = 486 EC/smoke/diagnostic +
  840 reads).

## 8. What remains

A successor would need a mechanism that changes the *shape*
of the gradient-delivered block (its (+, +, −) pattern with
the negative leg dominant), not its scale, type, or location;
none is posed here. The reversed orientation (Ω0 < 0) was not
read as a ladder — the two straddling points read near-evenly
under Ω → −Ω at every rung (flux02 sign-flipped), but a
reversed ladder is a new registration if pursued. 1271's pass
remains a screen. BREP and 982's member remain NOT FTL-legal;
no standing moved.
