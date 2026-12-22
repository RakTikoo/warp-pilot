# Phase 1270 — The Radial (River-Model) Shift — MEMO

**Verdict: K2 FAIL.** The radial shift does not pass a single
point — **0/120 full passes at every (ε, δ)** on the sampled grid
(120 radii, θ = π/2, β = 1.0, dps 50) — and margins are negative
at **every** Type-I point at every δ≠0 in both arms (K2 limb 1).
The anatomy is not a rescaling: the channel genuinely delivers
what entry 2478 asked for in form — stress at the spin-cancelled
points from a new channel; pair closure grows 54 → 100/120 and
the block scale rises ~6× — but the stress it delivers is
margin-negative in proportion to its scale. Registration:
`p1270_registration.md`; statement before running:
`p1270_plan.json` (+ addendum for two entry-control incidents).
Spend: ONE append-only file, `p1270_spend.jsonl`, verified as
this phase's own inside `charge()`; guards hard.

## 1. Novelty control — PASS to proceed

Ledger greps re-run this phase: "radial shift" 0, "beta_r" 0,
"inflow" 0. Phase 253 (entry 648) named "expansion-permitted
shifts" as the exterior after the divergence-free shear/transport
lock; never taken up. Entry 2478's reopening condition — stress
at the cancelled points from a channel other than the shift and
other than the diagonal carriers' jets — is exactly what a
spherically symmetric radial shift β = δ·f(r)·r̂ offers
(K_rr, K_rθ jet structure). Bolívar–Vasilev–Abellán
(arXiv:2609.36211, index-level) cited as a lead only.

## 2. Entry controls — ALL PASS

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 / 1.14.0.
- **EC-JET** (comparison, cross path): analytic dg/d2 of the new
  assembly at δ≠0 (6 points, both arms, off-plane included) vs
  central FD of the directly-defined metric: dg normalised diff
  ≤1.14e-16, d2 ≤8.59e-8 at h=1e-6, halving cleanly (÷4) at
  h=5e-7 — truncation-scale agreement, derivative derivation
  validated where δ=0 controls cannot see.
- **EC-CANCEL** (reproduction, same path): δ=0, ε=+0.04
  reproduces 1267's banked cancellation grid, 120 rows, every
  field, **diff 0.0**.
- **EC-HOST0** (reproduction, same path): δ=0, ε=0 reproduces
  1253's banked β=1.0 grid, 120 rows, every field, **diff 0.0**.
- Host cache tag `p1270_radial_v1` read back and asserted
  (I-1251-2).

## 3. Object and reads

1253 host verbatim + spin ε ∈ {+0.04, 0} + radial covector
u = u_rot + δ·f(r)·n̂, f(r) = sech²((r−24.205)/0.0075)
(= −S′ normalised, peak 1 at band centre, fixed before running),
g_tt = −E + Δ_rot + Δ_rad, Δ_rad = (h² − 2βSh·n_x)/B, h = δf —
the ADM lapse-fixed correction (γ⁻¹ form, 1144 precedent;
derivation in the plan). δ ∈ {0, ±0.01, ±0.03, ±0.1}, β=1.0,
1252's grid. 1,680 rows banked in `p1270_reads.json`. Results
are sign-symmetric in δ to 3.6e-15 at this plane.

| ε | \|δ\| | pass | Type-I | D3n-ok | best min_margin (cancelled set) | median margin (cancelled) | s median |
|---|---|---|---|---|---|---|---|
| +0.04 | 0 | 0 | 54 | 52 | −1.368e-3 | −0.0438 | 0.0248 |
| +0.04 | 0.01 | 0 | 59 | 57 | −1.370e-3 | −0.0454 | 0.0251 |
| +0.04 | 0.03 | 0 | 70 | 68 | −1.382e-3 | −0.0575 | 0.0278 |
| +0.04 | 0.1 | 0 | 100 | 96 | −1.517e-3 | −0.1754 | 0.1443 |
| 0 | 0 | 0 | 0 | 0 | — | — | 0.4376 |
| 0 | 0.01 | 0 | 0 | 0 | — | — | 0.4376 |
| 0 | 0.03 | 0 | 2 | 2 | −0.891 | −0.895 | 0.4955 |
| 0 | 0.1 | 0 | 8 | 8 | −5.480 | −6.805 | 0.4955 |

## 4. What the reads say

**Pair closure and scale: delivered.** On the ε=+0.04 arm the
Type-I set grows monotonically with |δ| (54 → 59 → 70 → 100;
the 1268 erosion signature does not appear — the opposite), the
cancelled 54 stay Type-I at every δ, D3n-healthy reaches 96/100,
band-median s rises 0.0248 → 0.1443, and the anatomy point
(r=24.20025, non-Type-I in 1267/1268 at every rung) closes at
|δ| ≥ 0.03 (im_over_scale 0.622 → 0.460 → 0). Even the ε=0 arm
(channel alone) creates Type-I points on the non-rotating host
for the first time on this grid: 2 at |δ|=0.03, 8 at |δ|=0.1,
at band centre.

**Margins: worsened in proportion.** Every Type-I point fails a
margin at every δ (SEC-led on the spin arm, 86/100 at δ=0.1;
DEC-bound on the ε=0 arm). Where f is appreciable the margin
degrades monotonically: median min_margin on the fixed cancelled
set −0.0438 → −0.1754; at band centre (r=24.20525, δ=0.1)
min_margin = −7.205 against s = 7.205 — the delivered stress is
margin-negative at ~100% of its own scale. The best min_margin
stays pinned at the innermost radius (r=24.17525, f=0.00143,
channel essentially off) and still worsens, −1.368e-3 →
−1.517e-3. There is no margin lift at any δ; the K1p margin
limb's threshold (−1.37e-4) is missed by an order of magnitude
in the wrong direction.

## 5. Verdict basis

- **K1p points limb** (≥12/120 passes at some δ≠0): 0 everywhere.
  **Not met.**
- **K1p margin limb** (best cancelled-set margin > −1.37e-4 with
  Type-I ≥28): best is −1.370e-3 at |δ|=0.01, worsening with
  |δ|. **Not met.**
- **K2 limb 1** (margins negative at every Type-I point at every
  δ, both arms): holds exactly. **Fires.**
- K2 limb 2 (monotonic reopening) does not fire — closure grows.

Hence **K2 FAIL**. Structural reading: the radial channel breaks
the type/scale half of 2478's pointwise trade and immediately
re-presents it as a margin-sign trade — the new channel's stress
at the cancelled points is real, large, and SEC/DEC-negative in
proportion to scale. Sharpness, flux, unwinding, carrier
strength, and now radial inflow: each route that removes one
obstruction presents the next at the same address.

## 6. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 0 | 60,000 |
| refined | 1,770 | 4,000 |

1,770 = 1,686 projected + 84 incident re-charges; no guard fired.

- **I-1270-1**: first EC-JET run (6 refined, charges stand)
  failed its g-exact sub-bar on association-order rounding
  (diffs 0 to 2.7e-51; dg/d2 passed 1e-7 everywhere). Corrected
  by addendum to a comparison bar (g < 1e-40) with FD halving
  check; deciding bars untouched; no deciding read taken yet.
- **I-1270-2**: EC-CANCEL crashed in tranche 2 (72 refined
  charged, charges stand) on KeyError `block_evals` (1267's
  anatomy row carries the extra field). `read_radial` now emits
  it at the anatomy radius as 1267 did; full EC script re-run
  for one clean record (EC-JET re-charged 6).

## 7. What remains / reopening

The radial shift with this f(r) closes at kill-test depth on the
smooth host; no successor pricing is licensed. Not decided, not
charged here: other f(r) profiles (sign-changing, wider/narrower,
offset centre), radial composed with other carriers, β≠1,
off-plane behaviour. Any such proposal is a new registration;
its starting record is the banked rows here — in particular the
fact that closure/scale respond strongly and margins respond
negatively in proportion, so a successor must name a mechanism
that changes the delivered stress's margin sign, not merely its
amount or placement. Nothing is FTL-legal at any outcome; BREP
and 982's member remain NOT FTL-legal; Gate-68 standings
untouched.

No ledger append by the coordinator; this memo and
`p1270_verdict.json` are the record.
