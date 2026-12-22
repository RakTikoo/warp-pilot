# Phase 1202 memo — the jet-pinned softening (Arm S2) + Arm C completion (Arm C2)

**Verdict: K2 FAIL** (continuum line). Charged at ledger entry 2342. Registration: `p1202_registration.md`. Spend: **0 audits / 14,720 screens / 437 refined** against caps {20 / 40,000 / 10,000} and stage-0 sub-cap {6 / 20,000 / 6,000} — inside on every axis; no guard softened; no pickle. This phase ran VM-serial by design (registration §8); Phase 1201's files and spend were not touched.

## 1. Entry controls — PASS, both, at diff 0.0

- **EC-A** (146 refined): the 8 deciding cells on BRED3-HDN-4 reproduce the banked base on every leg field. Binding maxima stand as charged: sub-row [24.2165, 24.218] B_m 34.93498584258513 / B_D 154.23208363914196; sub-row [24.218, 24.2195] B_m 94.7063539569871 / B_D 23.65471386315007.
- **EC-B** (42 refined): both removal-builder payer cells reproduce 1197's banked Arm R records exactly — slack_min −15.471486743164762 (BRED3-MINUS-G2) and −15.47309053446229 (BRED3-MINUS-G4).

## 2. Arm S2 — the jets and the coverage hold together; B does not fall (K2 anatomy)

The jet-pinned form is 1199's softening with the hold corrected: per channel, six hard equality rows — the centre jet (v, d1, d2) at the anchor **and the full jet (v, d1, d2) at r_pin** — with the same 7-sub-bump basis (width 0.00015, support ±0.0006) and the same width-0.0006 target. Construction 7,360 screens per anchor, as at 1199.

**The corrected hold works exactly as designed.** The fit gate passes at both anchors: equality residuals ≤ ~5e-13 of row scale; pin-jet relative errors ≤ 4.5e-13 in every channel; envelope exact (G2); cross-cell decoupling at diff 0.0. And the deciding reads confirm what 1199's could not: **sampled coverage is held at jet level at both anchors** — |Δsampled| ≤ 1.24e-09 on both legs at all 8 deciding cells (criterion ≤ 1e-6), no vacuum. The 1199 coverage collapse (+1.83 → −36.44) is cured, and its anatomy is confirmed by the cure: the deciding reads are jet reads, and only a jet-level hold preserves them.

**B still does not fall — it rises.** At L15 the softened builder reads binding **B_m 249.14 / B_D 187.24** (base 34.93 / 154.23): long-leg (D) fall **0.824×**, short leg (m) worsened 7.1×. At L16: binding **B_m 323.15 / B_D 26.84** (base 94.71 / 23.65): long-leg (m) fall **0.293×**, short leg (D) worsened. All 8 deciding cells refuse B-bound; no cell floor-certifies; **stage 1 row verification was not run** (no signal at either anchor).

**Why.** The fit record shows the mechanism. With six hard rows, the 21-dimensional sub-bump basis must reproduce the spike's jet at two radii 1.31e-4 apart (anchor and r_pin) while least-squares-tracking a 3×-wider target; it does the first exactly and the second far worse than 1199's 4-row form did — relative residuals vs target: v ≈ 2.9, d1 ≈ 22, **d2 ≈ 89** (1199: 0.51 / 3.1 / 7.6). The composite is pinned at the two jets and oscillates between and around them; the certificate's stencil prices exactly that intra-cell oscillation, so B — a variation bound, not a width measure — reads the "softened" group as sharper than the spike on three of four leg readings and no better on the fourth. Pinning more jets in this basis buys exactness at the pins at the price of variation everywhere else. Combined with 1199, the softening direction in the bump-sub-write basis is convicted in both hold variants: value-pinned loses the coverage, jet-pinned keeps the coverage and loses the bound. The payer groups' B contribution is not an artefact of a mis-stated hold; at fixed sampled coverage and fixed centre/pin jets, this basis cannot express a lower-variation profile.

## 3. Arm C2 — completion: all three council objections now closed with numbers (not a verdict limb)

**Consistency control, corrected (§5b) — PASS.** 1179's true-frame route (`block_mp_pt`) reproduces the banked D3n at **diff 0.0** at all four banked points: C1R 2.5476040827463215e-11, C3 3.3685163798485797e-14, C4 2.9360201938328075e-12, C5 0.8774738854303471. The that_mp987-route reads are recorded beside them; the cross-route relative differences are measured facts on the record's face: 4.153e-06 at C1R, 2.961e-06 at C5, and exactly 0.0 at C3/C4 (the two routes agree bit-exactly at the inter-anchor dust points; the disagreement lives at the spike-influenced radii). Entry 2134's hairline rule is now quantified for D3n on this member. Transcription controls (§5a) pass at all 8 points (max rel dev 0.0 to 7.2e-53).

**M3 invariants — the dust radii are low-curvature; the anchor carries the curvature.** At the dust and inter-anchor points (C1R, C2, C3, C4, C6, C7, C8): Kretschmann 6.42e-06…9.50e-06, Weyl² 1.55e-07…6.65e-06, Ricci² ≤ 5.26e-06, R ≤ 2.57e-03 — small and finite everywhere, extending 1199's C1 spot check across the set. At the anchor point C5 (r = 24.24, on a resident spike): K = 131215.10, Weyl² = 46172.18, Ricci² = 32457.61, R = 135.58 — large, and finite: the curvature lives in the carriers themselves, not in the gaps between them. Gemini's "coordinate artefact" objection is closed with the contrast on one table: no invariant blow-up at any dust radius.

**M(c) optical scalars — the corrected construction closes I-1199-5.** 1199's vorticity failure was a construction defect (variance mixing in the projection), as §5c registered: the corrected (0,2) double projection reads **ω² at roundoff scale at all 8 points** (|ω²| ≤ 7.6e-106, dps 50; exactly 0.0 at C3), θ trace/divergence forms agree at every point. The banked optical picture at the dust radii: θ_E ≈ 0 (−8.9e-21…−6.5e-21 at θ = π/2; −7.23e-05 at the C8 direction check), shear² small and finite (1.07e-08…2.01e-08 at β = 1.0 dust points; ~2e-10 at β = 0.1363). At C1 the corrected shear² = 2.0054617414635257e-08 replaces 1199's voided 3.14e-08. No expansion, no shear blow-up: the Eulerian congruence is smooth at the bad radii — Gemini's bubble-vs-shock question is answered with numbers (neither; a smooth low-curvature field whose D-leg dust is an eigenvalue-gap property).

**G1-formal — the interpolant does not see what the bound prices.** On the deciding cell (sub-row [24.2165, 24.218], col [π/2, 3π/5], β = 1.0), θ = π/2 line: m leg — sampled 1.8277514397894894, Hermite minimum **1.8268682840450534** (the interpolant dips 0.05% below sampled), located minimum over 13 interior radii **−27.3600335809807**; D leg — sampled 7.779542309510025, Hermite minimum **7.778829869866365**, located minimum **3.0217204689983945e-14** (inter-anchor dust, on the line). Against B (34.93 / 154.23): the Hermite form Groq posed would read this cell as nearly clean on both legs, while located point reads find a deep negative m point and D dust inside it. The bound is conservative in the right direction — it refuses a cell whose interior genuinely contains what it prices. G1 is closed in the exact form posed; the interpolant is not a certificate substitute (consistent with the closed continuum-first route, entry 2195).

## 4. Incidents

- **I-1202-1**: first Arm C2 driver run crashed on the `block_mp_pt` return signature (it returns a `spectrum` dict; the driver expected `min_margin` keys) after C1R's jet + transcription control + both route reads (4 refined) had been evaluated. Those 4 refined are charged as an incident line; no read was banked from the crashed run; the driver was fixed and re-run in full (1199's I-1199-3 precedent).
- **I-1202-2**: inherited p752 RuntimeWarning (invalid value in log) on builder construction; no deciding read affected (standing, as at 1199's I-1199-1).

## 5. What remains (priced, not run)

The anchor line's state after 1202: the payer groups B-G2/B-G4 remain the sole sampled cover at their sub-rows and the binding B payers; removal is convicted (1179/1197), value-level softening is convicted (1199), jet-pinned softening is convicted (this phase) — at fixed coverage and jets, the bump basis cannot express a lower-variation profile, and the certificate's bound is honestly pricing intra-cell variation (Arm C2's G1 record shows the same pricing is warranted one cell over). The levers that remain change the carrier or the problem, not the hold:

Logical:
1. **Hard-constrained J2 form** (s ≥ F imposed, q maximised; 1197's undecided form): ≈2.5k refined.
2. **994-form valley realisation** (a smooth on-equation field realising the geometry, replacing placed carriers at the valley): ≈20k screens + reads per valley, priced by 1197/1199.
3. **Council G3 via the realisation route** (smooth auxiliary scalar as global D support, posed through 994/1040 sourceability): ≈2–5k screens + reads, scoping registered at entry 2334.

Wild:
4. **Paired-anchor broadening + angular D support** (registered unrun since entry 2323): scoping ≈0.5k refined. Arm C2's C8 read (θ = π/3 at the dust radius: D3n 2.5021181945361394e-11, invariants at dust scale) is a first data point that the dust is not a π/2-line artefact.

The recount/acceptance guard for any redesigned builder remains unread (carried open item, as for BRED3-HDN-4). BREP stands.

## 6. Deliverables

`p1202_registration.md`, `p1202_entry_controls.json`, `p1202_armS2.json` (+ `p1202_writes_SOFT2.json`), `p1202_armC2.json`, `p1202_stage0.json`, `p1202_verdict.json`, `p1202_spend.jsonl`, this memo. Results footprint < 1 MB. No pickle anywhere. The ledger entry is the parent's to write from the coordinator's report.
