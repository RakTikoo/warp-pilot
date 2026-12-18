# Phase 1008 — Memo: THE SPH-MC CONSTRUCTION

Charge (entry 2065, from 1004's P verdict): construct a
prolate spheroidal MC member at ε = +0.5 carrying the
areal χ sector, in a jets-carrying analytic form, audited
in the extended form under the continuum discipline, with
the areal cone as a deciding clause. Verdict: **D2 — the
construction is bounded** (see `p1008_verdict.md`).

## Registration (written before building)

`work/p1008_registration.md` (E-1008-1..10). ε = +0.5
fixed from 1004's record. Profiles are functions of Σ
alone on the Σ-foliation: g_00 = −exp(2a(Σ)),
g_0x = −βS(Σ), γ = I + ψ(Σ)NN + χ(Σ)(I − NN). Host =
943's terminal member transplanted pointwise (Σ ↔ r)
through its own spline jets. Writes (χ, δa, δψ) are C^∞
compact bumps exp(−u²/(1−u²)) supported in [4.14, 4.96],
widths ≥ 0.05; S = S_host unwritten (registered decision:
1004's caveat (ii) is faced as a named risk, not inherited
silently). Deciding set: 78 Σ values (lattice + midpoint +
irrational-offset families over [4.2, 4.9]) × 26 directions
× β ∈ {0.1363, 1.0}. Clauses: (i) cone min (1 + χ) ≥ 0.02
over the whole profile; (ii) zone audit decided-bad = 0
(965's uniform form, true frame, mp adjudication of
|margin| < 1e-9 points); (iii) margin-variation
certificate, every cell certified, thinnest ≥ F = 1e-08;
(iv) whole-profile no-new-debt control vs the pure
transplant on the 1,627-radius extended set.

## Stage 0 — instrument validation (all pass)

Banked: `results/p1008_stage0.json`. C1 transplant
reproduction exact (zero writes at R_DOOR: min D3(1) =
−4.553151325915189e-05, dir 19 — 1004's number). C2 the
winning jet reproduced bit-exactly at β ∈ {0, 1}
(min D3(1) = 157981.3405198455, worst margin
+0.36154410360931877; β = 0 worst +3.265262341902286).
C3 frame vs frame-free spectrum test: 60/60 agree (after
I-1008-1). C4 mp route vs f64: max |Δmargin| =
1.2434497875801753e-14, max relative ΔD3n =
1.0316329703286184e-10, Type-I verdicts identical at all
60 points. C5 spherical limit ε = 0 exact.

## Stage 1 — per-radius jet solves (three designs)

All in 1004's primary subset (c0, c1, c2, dψ1, da1, da2)
and box, full-26-direction verified:

- Stage 1 (margin-maximising, capped): feasible 29/30 —
  but the capped score let the polish settle on ONE
  plateau jet at every radius (χ triple
  (−0.766, −1.594, −70.198), da2 = +71.083; worst
  margins ≈ 1.01–1.12). A constant jet field with
  χ'' = −70 sustained is not a function.
- Stage 1b (minimum-norm at margin floor 0.02): feasible
  29/30; field nearly constant and small (c0 ≈ −0.011,
  c1 ≈ −0.1, c2 ≈ −7.2, da2 ≈ +4.4; centre c2 = −31.5);
  verified margins ≈ 0.04–0.05.
- Stage 1c (minimum-norm at margin floor 0.5): feasible
  29/30; field demands c2 ≈ −70, da2 ≈ +36 sustained at
  every radius, flat host included.

Σ = 4.30 is infeasible in all three designs (host
S''(4.30) = +632.43; see verdict, binder 2).

## Stage 2 — realisation rounds

- Round 1 (stage 2, fit of the stage-1 plateau field):
  fit residuals χ 50.78 / δa 51.43 — the inconsistency
  measured; dense verify 623 / 536 decided-bad per
  scope, worst margins −66.2 / −28.2.
- Round 2a (stage 2b, fit of the 1b field): residuals
  5.06 / 3.04 / 0.002; cone min 1 + χ = 0.9631; dense
  verify 520 / 522 decided-bad per scope, failures at
  non-design radii throughout the zone.
- Round 2b (stage 2c, fit of the 1c field): residuals
  45.35 / 27.01 / 0.033; cone 0.7262; dense verify
  545 / 565 bad.
- Round 3 (stages 2d/2e, coefficient-space polish from
  the 2b profile; 34 coefficients; residuals = margin
  shortfalls below 0.03 on 42 Σ × 4 dirs × 2 β; soft_l1):
  sumsq 118.5 → 104 → 97.6 → 96.07 → 96.07 (converged),
  150/336 sample points violated at the stall, worst
  −3.74. Dense verify of the polished profile: 507 /
  499 bad per scope, worst margins −3.785 / −3.804;
  bad rows 43/156, spread over midpoints and irrational
  radii zone-wide plus the S-spike window
  [4.287, 4.326]; cone min 1 + χ = 0.9630 at Σ = 4.17.

Registered repair rounds are exhausted (3). Clauses
(iii) and (iv) were not run: no candidate passed clause
(ii), so there was nothing to certify or control —
recorded here rather than silently skipped.

## Spend

Append-only file `results/p1008_spend.jsonl`, mirrored
after every stage. Final: 742,932 points = 7,430 screens
(cap 85,000), 120 refined (cap 5,000), 0
certificate-refined (governor 15,500, unused), 0 audits
(cap 180). Within caps on every counter.

## Files

- `work/p1008_registration.md` — the registration.
- `work/p1008_lib.py` — the spheroidal instrument
  (spend guard, transplant, bump jets f64+mp, true-frame
  reads, mp point route, 986-form cell certificate).
- `work/p1008_stage{0,1,1b,1c,2,2b,2c,2d,2e}.py` — stage
  drivers; `results/p1008_stage*.json` — banked records;
  `results/p1008_stage2e_ckpt.json` — the round-3
  checkpoint trail.
- `results/p1008_verdict.md` — the verdict (D2), the
  anatomy, the reopening conditions, the incidents
  (I-1008-1/2/3).

No member record: nothing banks. No ledger append.
