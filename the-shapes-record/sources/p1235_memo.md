# Phase 1235 — The whole-box contour rule, out-of-sample at every decided centre (theorem line)

**VERDICT: K1p POSITIVE** (mechanical, from the banked records, against the bars in `p1235_registration.md`, never amended). The rule reproduces the banked excluded set **exactly at 8 of the 10 out-of-sample slice-instances — 158 of 160 box outcomes**. The only mismatch in the entire test set is one box at one centre, identical at both betas: **box 16 at L16, a missed exclusion**. K1 is not met (not exact at all ten). K2 does not fire (missed exclusions at one centre only, against the ≥2-centre bar; false exclusions at zero slice-instances, against the ≥3 bar). K1p's letter is met exactly: ≥8 of 10 exact, every mismatch named and classified, the pattern characterised below.

Scope, stated once and applying to everything below: this certifies a correspondence between the seed field's sign pattern and the banked solver-strength carves on the decided map (centres L13–L18, β ∈ {1.0, 0.1363}, θ = π/2) — not a proof that the carves are correct, and not a statement off the decided centres/betas/angle. The carves remain the deciding record; the rule is a boundary formula for reading them. Nothing here defends a member. BREP's continuum refusal stands exactly as banked; the Gate-70 trigger is unchanged.

## The rule and the route (as registered, unmodified)

A box is predicted EXCLUDED iff the seed state's P_sec is negative at **all 9** of the box's grid nodes (the 3×3 nodes with λ in the box's λ range and μ in the box's μ range, endpoints included — the p1234_armw node convention). The field was read fresh at every slice-instance: P_sec = T00+T11+T22+T33 of the true adapted-frame That read (that_mp987, p1204 J3-form build; jets(θ) = λ·S2 + μ·(E−S2) at the read centre, pair partner at its RAY seed) through `read_at` carried from p1234_mach, on the grid λ ∈ {0.5, …, 2.5} step 0.25 × μ ∈ {0, …, 1} step 0.125 (81 nodes per slice-instance), 1 refined charged per read. No new carve ran; no field read fed any carve; the comparison is against the banked carve outcomes only (1222 stage-2 + 1224 for L16's boxes 11/12/16; 1229; 1232; 1233). The NO-FIT RULE was held: the rule's form was never modified, and no variant is scored anywhere in this phase.

## Entry controls — all pass

- **EC-RULE-L13 (the in-sample control)**: the rule, run through this phase's own read route (the identical code path the test then used), reproduces L13's banked outcome **exactly at both betas** — 16/16 each, predicted excluded {9, 13, 14} = banked {9, 13, 14}. Route confirmation beyond the control's own terms: this phase's L13 grid reads reproduce phase 1234's banked Arm W grid at **max abs diff 0.0** at both betas.
- **EC-JOINT**: 1222's joint condition re-verified on the original 44 banked states — 10 pass / 34 fail, non-vacuous, separating, P_sec violated at 34/34, zero violated-set mismatches, max rel diff vs banked values 4.58e-08. Uncharged analysis (banked rational coefficients, the 1234 precedent).
- **EC-STACK**: cvxpy 1.10.0 / SCS / Clarabel import-tested with versions recorded; native-route interfaces import-tested; SDPB absent. No carve runs in this phase; the control is for the record's completeness.

Accounting form, stated before running (I-1229-4 / I-1226-1) and followed throughout: EC-RULE-L13 reads → stage-0 sub-cap; test reads → phase caps; phase caps checked on the total on every call; the cap guard projected before every read.

## Per-slice outcomes

| slice | predicted excluded | banked excluded | score |
|---|---|---|---|
| L14 β=1.0 | — (none) | — (none) | 16/16 exact |
| L14 β=0.1363 | — (none) | — (none) | 16/16 exact |
| L15 β=1.0 | 5–16 | 5–16 | 16/16 exact |
| L15 β=0.1363 | 5–16 | 5–16 | 16/16 exact |
| L16 β=1.0 | 5, 9, 10, 13, 14, 15 | 5, 9, 10, 13, 14, 15, **16** | 15/16 — box 16 missed |
| L16 β=0.1363 | 5, 9, 10, 13, 14, 15 | 5, 9, 10, 13, 14, 15, **16** | 15/16 — box 16 missed |
| L17 β=1.0 | 13 | 13 | 16/16 exact |
| L17 β=0.1363 | 13 | 13 | 16/16 exact |
| L18 β=1.0 | 1–16 (all) | 1–16 (all) | 16/16 exact |
| L18 β=0.1363 | 1–16 (all) | 1–16 (all) | 16/16 exact |

The rule is exact at the pass-rich centre (L14, empty set), at the island centres' heavy side (L15, twelve boxes), at the single-box centre (L17 — the cheapest named test from 1234's memo, passed), and at the total centre (L18, all sixteen). As at L13 in 1234, the two betas at each centre are near-identical fields, so the ten slice-instances are five centres read twice, not ten independent measurements.

## The one mismatch, characterised

**Box 16 at L16 (λ ∈ [2.0, 2.5], μ ∈ [0.75, 1.0]), both betas: banked EXCLUDED, rule predicts NOT EXCLUDED — a missed exclusion.** Eight of its nine nodes are P_sec-negative; the ninth, the box's far corner node (λ = 2.5, μ = 0.75), reads **+0.08194725632219055217** (β = 1.0) / **+0.081947339248808597816** (β = 0.1363) — positive, and not a hairline: it is a firm positive node, ~8e-2 above zero, two orders above the field's read precision (the labelled polynomial cross-checks below bound route disagreement at ≤ 6.7e-11 at this centre).

The banked anatomy of this box is on the record from 1224: box 16 was the carve's stubborn box, excluded only at Gram 45, and its certificate **re-verifies with τ_D := 0 exactly** — the exclusion is carried by σ0 and the margin/box multipliers alone, with no P_D contribution. It is the only decided box in the map with that certificate form. The correspondence the test establishes is therefore sharp in both directions: **every decided exclusion except this one is carried by the seed P_sec field's whole-box sign pattern, and the single exception is the map's one τ_D-free exclusion.** That is a measured correspondence on this record, stated as such — not a mechanism proof.

**Pattern**: the mismatch set is one box, one centre, both betas, one direction. There are **no false exclusions anywhere** in the 160 outcomes — the rule never over-predicts exclusion on the decided map; its only failure mode is this single under-prediction, at the one box whose exclusion the seed field does not carry.

## Labelled cross-checks (consistency only, never inputs)

Each slice's banked stage-1 P_sec polynomial, evaluated on the read grid, agrees with the fresh reads to max |poly − read| ≤ 6.7e-11 at nine slice-instances and 4.47e-9 at L18's two — the reads and the assembled polynomials are the same field at every centre, as the basis-order gates established. The scoring rests on the reads alone.

## Hairline disposition (named, not scored)

The (0,0) pool state lies outside the carve square (λ ≥ 0.5); it is not a node of this test, was not read by it, and is not scored. From the banked stage-1 verification rows: at L13, L14, L17 and L18 the (0,0) state has P_sec > 0 (small positive, 4.4e-5…9.4e-5) while FAILing on the D leg alone (D3n 1.2e-10…3.0e-9 < F) — the D-sandwich hairline, a D-leg point event, not a margin-field event. At L15 and L16 the (0,0) state instead has P_sec ≈ −1.319 < 0 with D3n ≈ 0.082 ≥ F — it fails on the margin side itself. Neither form touches the box rule, which speaks only about the 16 carve boxes.

## New hypothesis (reported only — not scored, per the NO-FIT RULE)

The reads suggest one, registered here for a later phase's disposition and **not** tested here: the decided exclusions split into a field-visible class (carried by the seed P_sec whole-box sign pattern — every decided box except L16 box 16) and a τ_D-free class (exclusions whose certificates carry τ_D = 0, of which the map has exactly one instance). Whether the τ_D-free class is detectable from a second field quantity — and so whether a two-component boundary formula can be exact on the whole map — is untested and unpriced.

## Spend

Phase totals {0 audits / 0 screens / 972 refined} against caps {20 / 60,000 / 8,000}; stage-0 sub-cap usage {0 / 0 / 162 refined} against {6 / 20,000 / 2,000}. No guard tripped; no cap approached.

## Incidents

None. No read-site guard fired silently anywhere; no certificate was produced or needed (no carve ran).

## What remains

- **The theorem map now has a boundary formula that is exact at 8 of 10 slice-instances and 158 of 160 boxes**, with its single exception named and anatomised: the excluded ground of the decided map is read off the seed's own SEC field, box by box, with no solver in the loop — except at the map's one τ_D-free exclusion. The formula question Rakshit posed is answered to that extent, at this genus, on this map.
- **Logical remainders** (priced, optional, declining value — none charged): further betas at the decided centres; L19+ on the high side; a π/4 control at a second centre; the τ_D-free-detection hypothesis above, if the parent wants it registered and tested.
- **The (0,0) D-sandwich hairline** remains the carried methods question, now with its (0,0) dispositions banked at all six centres (D-leg form at L13/L14/L17/L18; margin form at L15/L16).
- The continuum and pose lines are untouched by this phase; BREP stands as successor candidate; the Gate-70 trigger is unchanged.
