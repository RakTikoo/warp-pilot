# Phase 1009 — The Join-Native Field Construction: Memo

Charge: ledger entry 2066 (phase 1002's priced successor).
Verdict: **F3 — INCOMPLETE** (see p1009_verdict.md). The knot-level
construction is complete and clean; the join at off-knot samples in the
load clusters is not closed, and the remainder is priced. No ledger
append is made by this phase.

## What was posed

The doorway zone [4.2, 4.9] as ONE global collocation problem
(registration SS0, filed before any deciding computation): the four
field profiles (ξ-NMC φ, minimal ψ, areal χ, HD σ — 994/1002's family)
as a single function-space unknown Z ∈ R^{42×11} at the 42 extended
radii, with (a) each supply's field equation — E2 (□σ = 0) included —
as ODE constraint rows across the zone, (b) the sourced SET legal at
the audit addresses and at off-knot samples, continuum discipline as
design target (floor F = 1e-08, target 5e-08), (c) branch coherence
imposed by the pose. Warm start: 1002's per-knot solutions. Acceptance
(SS1): extended-form audit at the 42 radii + registered-density
off-knot sampling against the floor. NAMED GAP, faced in the
registration: the 986/987 margin-variation certificate is defined on
the analytic build form, not on field profiles — it is NOT claimed;
the certificate-for-fields instrument is named as a priced successor.

## Entry controls (stage 0 — all pass, banked)

- EC-1009-1 PASS at diff 0.0 (994 doorway knot via 1002's route).
- EC-1009-3 PASS exactly (the joined read of the banked 42-knot profile
  reproduces 1002 stage 2: 15 bad of 123, worst −183,745.51465695794 at
  4.29579625945).
- EC-1009-2 PASS as amended (A1): the single-knot degeneration
  reproduces a load radius's field-first margin (3.078148, E ≤ 3e-5)
  under 1002's own start and tiered discipline. The originally
  registered perturbed-start form FAILED, and diagnostics showed
  1002's own solver also fails from 2–10% perturbed starts (diagnostic
  D-EC2b: the per-radius feasible points sit in narrow basins — 994's
  conditioning wall at solver level).

## The anatomy, in the order it was measured

1. **The EOM ratio is a 0/0 form where a sector vanishes (A3).** The ψ
   sector carries ~1e-11 jets at the load knots; the Hermite
   interpolant amplifies endpoint derivative perturbations ~1/h into
   midpoint second derivatives, so at off-knot points E_ψ and its
   scale are both ~1e-9 while their ratio is O(1) and swings by O(1)
   under 1e-9 perturbations (FD Jacobian norms ∝ 1/h: 1.3e9 / 1.3e12 /
   1.2e14 at h = 1e-6 / 1e-9 / 1e-11 × WIDTH; determinism exact,
   re-evaluation diff 0.0). Repair: floored scales at off-knot points
   (max(sc, 1e-4·(1+‖diag‖))), knots unfloored — filed as amendment A3
   before any acceptance read. The ψ "failures" at samples were this
   artefact: absolute E_ψ is ~1e-9 everywhere in the window.

2. **The sample EOM ratios have a rigid signature.** At every
   off-knot sample in the load intervals (banked profile): E_φ/sc_φ ≈
   1.00, E_ψ/sc_ψ = 0.50, E_σ/sc_σ ≈ 0.50 (0.86 at the fat midpoint),
   at sourced scales 3e3–3e5 with margins −2,953…−183,746. The sample
   jets are dominated by single-endpoint Hermite contributions whose
   box saturates its own scale.

3. **The vacuum is a trap, twice (I-1009-4, I-1009-5).** Untiered and
   coarsely-ranked tiered marches both walked the load knots to the
   vacuum (sourced scale 0.0 vs required 6.54/6.05/5.08) — the vacuum
   is a degenerate stationary point of the tier-1 cost (the sourced
   scale is second-order in the jets at z = 0), and a legal vacuum
   reads "clean" on any verify that omits the carrying clause. Both
   collapses were caught by the carrying read, banked, and excluded
   from evidence (archived under results/march_vacuum/, march_v5/).
   Repairs: 1002's tiering inside every local solve (A5), clause-wise
   ranking — scale clause first (A6).

4. **The EOM layer is satisfiable in the fat window (A9).** Linear
   analysis (sample jets are exactly linear in endpoint jets; E_φ,
   E_ψ exactly linear in sample jets; E_σ FD-linearised): φ floor
   1.7e-08 absolute (from 5.7e4), ψ floor ~1e-25, σ floor 0.125
   absolute (rank-deficient by one combination; against sc_σ ~ 4e2 at
   the samples that is a ratio ~3e-4, under the 1e-3 bar if the scale
   holds). The TRF/GN stalls were formulation effects (ratio rows,
   staircase acceptance — I-1009-10), not pose inconsistency.

5. **The step test: the two corners of the window (the decisive
   local measurement).** Iterated least squares on the window's EOMs
   alone (z_6 free, z_5 at its banked ≈0): max|E| 57,140 → 2.48 →
   3.8e-4 → 4.8e-8 → 6e-12 in four iterations (2,483 screens total).
   Sample scales collapse 2.1e4–5.4e4 → 18.8/258/274; sample margins
   become +1.99 / +8.01 / **−358.7**; BUT the load knot's carrying
   scale falls 1.0000 → **0.3269**× required and its φ sector is
   extinguished in the EOM combinations (its residual ratios read the
   degenerate 1.00/0.50/0.51 signature at ~1e-12 absolute). Measured
   from both sides: the carrying corner (knot exact: ratio 1.0000,
   margin 3.078) has the samples at EOM ratio ~1.0 and margins
   −1.5e4…−2.5e4; the EOM corner has the samples on-shell and the
   knot at 0.327× carrying. Joint iterations (all clause rows) from
   the carrying corner descend the combined merit ~40% (37,624 →
   21,141) without moving any clause count, in both the GN and the
   joint-lstsq engines, deterministically reproducing each other's
   trajectories digit-for-digit.

6. **The member's doorway load is three spikes, not a bump.** The
   refinement arm's new midpoint knots read scale_req = 1e-6 (dust):
   the member's target SET between the load knots is dust-scale. The
   fields must spike to 5–6.5 at three radii and return to ~1e-6
   within Δr ≈ 0.005–0.0125 — the narrowness is the member's own, and
   it is what the join must reproduce.

## Final banked state and acceptance (stage 3)

The joined record (results/p1009_field_record.json) is the 47-knot
profile: the 42 extended radii plus midpoint knots at the five
load-touching intervals of the original form (A7). Its solved parts:
all dust stretches at the exact zero branch; the first midpoint knot
(4.2781185899) solved clean in the march; the three load knots at
1002's banked solutions.

- **Audit at the 42 extended radii: 0 flagged.** Every knot radius
  reads legal in the true frame (f64), EOM ratios ≤ 3.4e-5, carrying
  ratios 1.00000005 / 1.00000200 / 0.99999998 at the three load radii
  with margins 3.078 / 0.987 / 2.798. The knot-level field-first
  construction is complete.
- **Off-knot acceptance family (OFF_ACC × 46 intervals = 230
  points): 45 bad**, exactly 5 per interval in exactly the 9
  load-touching intervals (47-form intervals 5–9 and 31–34), all
  confirmed at mp precision (45 refined reads, none overturned).
  Worst non-vacuum margin −237,255.60036712262 at r = 4.2996795116125
  (fat-pair interval). Minimum non-vacuum margin against F = 1e-08:
  not met — the floor fails exactly and only where the interpolant
  crosses between a load spike and the dust target.
- EOM clause at off-knot samples (A3-floored): fails at the same
  addresses (ratios ~1.0, the signature of item 2).

## Engines spent on the join (all banked, none hidden)

Global chord-LM on the full Z (v1 killed on price, v2/v3 Phase A: no
verified progress — I-1009-1/2/3); sequential march, untiered (v4,
vacuum — I-1009-4); tiered march (v5, vacuum banked by ranking —
I-1009-5); window march (v6, pair TRF priced at hours/start —
I-1009-6/7); refined 47-knot march (v7/v7.1, knot 5 clean, knot 6
stall — I-1009-8/9); Gauss-Newton on absolute residuals (v8, merit
descent without clause movement); joint iterated lstsq (the step
test's engine, all rows: merit descent, clause counts unmoved when
stopped). Three runtime restarts killed runs mid-solve; every loss
was reconciled in the spend file as a disclosed upper-leaning
estimate, and A8 hardened the march (in-run mirrors every ~150
evals, per-window partial banking, scored start ordering).

## Spend (append-only file: results/p1009_spend.jsonl)

Final: **627,897 screens / 1 audit / 45 refined** against caps
650,000 / 250 / 25,000 — within caps on all three. (The audit count
was booked as its own line, stage3_audit_count.)

## What is NOT claimed

- No continuum defence: the off-knot family fails at 45 points; the
  986/987 certificate is not claimed for field profiles (named gap).
- No pose bound: F2 is not established — the EOM layer is provably
  satisfiable in the fat window and the joint iteration was still
  descending when the spend ran out; two cluster windows and the
  whole second cluster were never run with the final engine.
- The step-test's EOM-corner profile is not a construction: it
  breaks the carrying anchor (0.327×) and one sample margin (−358.7).
