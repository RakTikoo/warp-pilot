# Phase 1199 memo — the coverage-preserving softening of B-G2/B-G4 + the council objection-closure reads

**Verdict: K2 FAIL** (continuum line). Charged at ledger entry 2336. Registration: `p1199_registration.md`. Spend: **0 audits / 16,352 screens / 385 refined** against caps {20 / 40,000 / 12,000} and stage-0 sub-caps {6 / 20,000 / 8,000} — inside on every axis. This phase ran VM-serial by design (registration §7); Phase 1198's files and spend were not touched.

## 1. Entry controls — PASS, both, at diff 0.0

- **EC-A** (146 refined): the 8 deciding cells on BRED3-HDN-4 reproduce the banked base on every leg field, certified flag false throughout. Binding maxima stand as charged: sub-row [24.2165, 24.218] B_m 34.93498584258513 / B_D 154.23208363914196; sub-row [24.218, 24.2195] B_m 94.7063539569871 / B_D 23.65471386315007.
- **EC-B** (42 refined): both removal-builder payer cells reproduce 1197's banked Arm R records exactly — slack_min −15.471486743164762 (BRED3-MINUS-G2) and −15.47309053446229 (BRED3-MINUS-G4), with the sampled legs at vacuum (sampled_D 3.06e-14 / 3.15e-14). The payer picture the charge rests on is exact.

## 2. Arm S — the softening loses coverage and raises B (K2 anatomy)

The registered form replaced each payer group (4 writes, width 0.0002) with a 7-sub-bump composite (width 0.00015, spacing 0.00015, support ±0.0006) per channel, solved by equality-constrained least squares against a width-0.0006 target carrying the same centre jet, with hard equalities on (i) the centre jet at the anchor and (ii) the carrier **value** at the sub-row's centre sample radius r_pin. Construction cost 7,360 screens per anchor.

**The fit gate passed at both anchors.** Equality residuals ≤ ~1e-13 of row scale; pin values achieved to ~1e-13; composite value exactly 0 at both outer sample radii; the cross-cell decoupling check reproduced the neighbouring sub-row at diff 0.0. Centre jets are held. The envelope argument was sound.

**The deciding reads refuse anyway, and the refusal is the finding.** At L15 the softened builder reads sampled_m = **−36.43565643785574** (base +1.8277514397894894) and binding **B_m 719.4016186787998 / B_D 3841.5056626393343** (base 34.93 / 154.23) — B *rose* 21×/25×. At L16: sampled_m = **−38.21917074375156** (base +4.981884682895432), binding **B_m 753.5825401023309 / B_D 548.5792852599528** (base 94.71 / 23.65). Long-leg "falls": 0.040× (L15, D leg) and 0.126× (L16, m leg) — negative progress on both payers. No signal at either anchor; the between-bars form (which requires coverage/jets held) is not met; **stage 1 row verification was not run**.

**Why.** The deciding reads are jet reads, and the registered hold was value-level. A charged f64 diagnostic (I-1199-2) localised it exactly: at all three grid radii the composite's carrier **values** are identical to the base (diff 0.0), but at r_pin the **derivatives** are not held — d2 moved by up to **8.6e3** (channel _m), d1 by up to 5.3e-3. The point read at the centre sample radius therefore sees a different field, sampled_m collapses, and B — which prices jet sharpness through the stencil — prices the composite as *sharper* than the spike it replaced. The LSQ fit itself shows why: against the wide target, the composite's relative residuals are v ≈ 0.51, d1 ≈ 3.1, d2 ≈ 7.6 — under the centre-jet and pin equalities, the 21-dimensional sub-bump basis does not track the wide bump's derivative profile at all. This is the 1184/1193 lesson in a third dress: a hold stated at value level is invisible-blind to the jet the certificate actually reads. The softening idea is not convicted in principle — the *hold set* was. A jet-pinned form (pin (v, d1, d2) at r_pin per channel; target tracked over the stencil neighbourhood, not just at the centre) is the corrected construction; it is a new form, priced in §5, **not run** under this registration.

## 3. Arm C — partial: one objection closed with a number, two controls failed honestly

Arm C is not a verdict limb. It halted at its first point's consistency control; what was banked before the halt stands, and the failures are anatomised, not worked around.

**C1 (BREP, r = 24.245, θ = π/2, β = 1.0) — M3 invariants banked.** The §5a transcription control passed at **0.0** (the transcribed metric jet's Einstein tensor is bit-identical to the sound route's 8π·T_cov at dps 50). At the D-dust radius: **Kretschmann K = 9.397070263354767e-06, Weyl² = 1.5468222479838192e-07, Ricci² = 5.237845927472334e-06, R = 0.002569014463094303**; the point is Type-I with min_margin +7.92131633171768e-05. Reading, at objection-closure strength only: the curvature invariants at the dust radius are small and finite — no invariant blow-up, no singularity signature; the D-leg dust is an eigenvalue-gap property of a smooth, low-curvature field. This answers Gemini's M3 objection with a number; it certifies nothing.

**I-1199-4 — the D3n consistency control failed as registered, anatomy proven.** point_mp_theta (that_mp987 route) reads D3n = 2.5476146630040813e-11 against the banked 2.5476040827463215e-11 — relative difference 4.153e-06, over the registered 1e-6 bar. One charged diagnostic read (1179's own block_mp_pt, true adapted frame, identical pt, identical builder) reproduces the banked value at **diff 0.0**, gap-product form agreeing. The failure is a cross-route disagreement at a hairline value (block scale s = 9.095e-05): the registered bar sat below the two frame routes' hairline disagreement — entry 2134's territory, now measured for D3n at a dust point: **4.15e-6 relative**. Per the registration, Arm C halted; C2–C8 and the G1-formal comparison were **not run**. Their completion is priced in §5 under a corrected registration (consistency controls read through the banked values' own route, or bars set at the measured cross-route scale).

**I-1199-5 — the M(c) optical read at C1 is void at its own control.** The Eulerian vorticity reads ω² = 1.1332645595398461e-08, not 0 as the hypersurface-orthogonal congruence requires. The shear number (σ² = 3.138726310339244e-08) is therefore **not banked as clean**; θ_E = −8.859829279829665e-21, with the trace and divergence forms agreeing exactly, is reported as provisional only. The M3 invariants do not use the optical construction and are unaffected. A corrected optical construction is a successor item (§5).

## 4. Incidents

- **I-1199-1**: inherited p752 RuntimeWarning (invalid value in log) on builder construction; no deciding read affected (standing, as in 1197's I-1197-3).
- **I-1199-2**: the Arm S diagnostic carrier evals ran before their charge line; charged in the same stage-0 block (1,632 screens at the construction counting convention) before any further spend; no deciding read affected.
- **I-1199-3**: first Arm C driver run crashed on the `_tcov_mp987` return signature (3 values, driver expected 2) after the C1 metric jet had been evaluated; that 1 refined evaluation is charged; no read was taken from it.
- **I-1199-4**: Arm C consistency control failure — §3 above.
- **I-1199-5**: C1 optical vorticity control failure — §3 above.

## 5. What remains (priced, not run)

Logical:
1. **Jet-pinned softening** (the corrected Arm S form): pin the full jet (v, d1, d2) at r_pin per channel (6 equality rows per channel), target tracked over the stencil neighbourhood. Construction ≈15k screens + deciding reads ≈0.2k refined. This is the direct successor to this phase's anatomy.
2. **Arm C completion** under a corrected registration: C2–C8 (21 refined) + G1-formal (~22 refined) + the corrected optical construction. ≈0.05k refined total.
3. **Hard-constrained J2 form** (s ≥ F imposed, q maximised): ≈2.5k refined, priced by 1197.
4. **994-form valley realisation**: ≈20k screens + reads per valley, priced by 1197.

Wild:
5. **Paired-anchor broadening + angular D support** (registered unrun since entry 2323): scoping ≈0.5k refined.
6. **Council G3 via the realisation route** (smooth auxiliary scalar as global D support, posed through 994/1040 sourceability): ≈2–5k screens + reads, scoping registered at entry 2334.

The anchor line's state after 1199: the payer groups B-G2/B-G4 remain the sole sampled cover at their sub-rows and the binding B payers; removal is convicted (1179/1197), value-level softening is convicted (this phase), and the bound still pays for the resident lattice anchors' jet sharpness at fixed coverage. The next lever on this line is the jet-level hold (item 1) or a different carrier altogether (items 4–6). The recount/acceptance guard for any redesigned builder remains unread (carried open item, as for BRED3-HDN-4).

## 6. Deliverables

`p1199_registration.md`, `p1199_entry_controls.json`, `p1199_armS.json` (+ `p1199_writes_SOFT.json`), `p1199_armC.json`, `p1199_stage0.json`, `p1199_verdict.json`, `p1199_spend.jsonl`, this memo. Results footprint < 1 MB. No pickle anywhere. The ledger entry is the parent's to write from the coordinator's report.
