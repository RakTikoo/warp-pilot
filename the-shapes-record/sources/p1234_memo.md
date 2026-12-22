# Phase 1234 — The angle control and the contour test at L13 (theorem line)

**VERDICT: K1 PASS** (mechanical, from the banked records, against the bars in `p1234_registration.md`, never amended). Both arms complete with stated outcomes: Arm A's π/4 slice at L13 is fully decided and its excluded set **equals** the π/2 set {9, 13, 14}; Arm W's contour test is decided at both betas — the P_sec = 0 contour of the seed margin field does **not** separate the excluded set under the registered centre rule (13/16 at both betas, mismatches {5, 10, 15} named, one-directional, with the anatomy measured below).

Scope, stated once and applying to everything below: these are solver-strength statements about the joint polynomial systems on the named slices, and (Arm W) about the seed margin field and the banked carve at L13 only — not proofs, not spectral-margin statements, not a genus theorem. They defend no member. BREP's continuum refusal stands exactly as banked; the Gate-70 trigger is unchanged.

## Entry controls — all pass

- EC-STACK: cvxpy 1.10.0 / SCS 3.4.0 / Clarabel 0.11.1; native-route interfaces import-tested; SDPB absent.
- EC-JOINT: 1222's joint condition re-verified on the 44 banked states (10 PASS / 34 FAIL, separates, P_sec violated at 34/34, zero mismatches; max rel diff vs banked values 4.58e-08).
- EC-CARVE: L15 box 5 certificate re-verified; fresh centre read at diff 0.0 on min margin and D3n.
- NATIVE-CONTROL: box 5 verified through both native solvers at Gram 28 — the native route is validated (I-1224-2 standing note).
- EC-ANGLE: 1228's slice B (L15, β = 1.0, π/4) reproduced through this phase's machinery — census exact (2 PASS / 9 FAIL, all 11 labels, per-point |Δ min margin| and |Δ D3n| ≤ 1e-9) and the separation outcome at its banked values (separates-completely, P_sec violated at 9/9 fails, frame/spectrum gap 1.0e-5 vs banked 1.00389e-5).
- EC-L13: 1233's L13 β = 1.0 slice reproduced — census exact (6 PASS / 5 FAIL, labels exact, diffs ≤ 1e-9), separation at its banked values (separates-completely, P_sec at 4/5 fails, frame gap 8.18e-7), and all three banked exclusions re-verified from their banked Gram matrices at their banked verification numbers with fresh centre read-backs reproducing the banked FAILs at |Δ| ≤ 1e-9.

Accounting form, stated before running (I-1229-4 / I-1226-1) and followed throughout: EC reads charge to the stage-0 sub-cap; Arm A slice reads and Arm W field reads charge to the phase caps; phase caps are checked on the total on every call.

## Arm A — the π/4 angle control at L13

No new construction: the slice reads phase1233's banked L13 data (the repaired Arm J2 construction — the extended-margin stencil, 31 extension fires logged on `p1233_construction.json`) at θ = π/4 through the standing route.

- **Structure**: all ten That components exactly quadratic on the π/4 slice (worst rel residual 3.04909e-12, the lineage's rounding floor; T03/T13/T23 identically zero). Basis-order gate passes (worst 3.05e-12 vs the 1e-6 bar).
- **Pool census**: 6 PASS / 5 FAIL — the same census as the π/2 slice, with the same label pattern.
- **Separation**: separates-completely; P_sec violated at 4 of 5 fails, the fifth being the (0,0) dust hairline (D-leg only), exactly as at π/2. Frame/spectrum gap 4.09e-7, at the (0,0) state.
- **Carve: 16 of 16 boxes decided; 3 EXCLUDED — boxes 9, 13, 14**, the same three as at π/2:

| box | λ | μ | certificate | centre read-back |
|---|---|---|---|---|
| 9 | [0.5, 1.0] | [0.5, 0.75] | Clarabel Gram-28: τ_D 3.832, Gram eig +6.61e-10, identity resid 1.06e-09 | FAIL, min margin −0.9453432711 |
| 13 | [0.5, 1.0] | [0.75, 1.0] | SCS Gram-28: τ_D 3.49e-11, Gram eig −2.43e-06, identity resid 2.67e-09 | FAIL, min margin −1.7192008423 |
| 14 | [1.0, 1.5] | [0.75, 1.0] | SCS Gram-28: τ_D −2.95e-16, Gram eig −4.23e-08, identity resid 7.45e-11 | FAIL, min margin −1.0597253777 |

Every certificate verifies independently at the registered tolerances; every excluded box's centre read back fresh as a true FAIL. The 13 NOT EXCLUDED boxes carry named obstructions (8 by banked-pool true passes in the box closure, 5 by grid-confirmed true passes). NOT EXCLUDED is not reported feasible anywhere. Total solver CPU 58.2 s, recorded per attempt.

- **Machinery event (not an incident)**: at box 9 the first (SCS-native) certificate **failed** independent verification (Gram eig −2.87e-04, below the −1e-5 tolerance) and was rejected under the registered certificate rule; the Clarabel attempt produced the verified certificate above. This is 1233's box-9 precedent repeating at the new angle, and the decision order working as registered.

**Angle answer**: the π/4 excluded set at L13 (β = 1.0) **equals** the π/2 set {9, 13, 14}. L13's excluded block is a property of the centre, not an artefact of the π/2 plane — one angle at one centre/β, a control, scoped as such (the same control at L15 in 1228 found the same agreement in kind).

## Arm W — the contour test

The prediction was banked in `p1234_armw_prediction.json` **before any Arm W read**: the excluded set at L13 is {9, 13, 14} at both betas (1233's carve); the hypothesis was that the P_sec = 0 contour of the seed's own margin field separates that set from the other 13 boxes at both betas, scored by the registered centre rule (a box is predicted EXCLUDED iff P_sec at its centre < 0), with each box's 3×3 interior node signs reported alongside.

The field was read fresh — P_sec = T00+T11+T22+T33 of the true adapted-frame That read at L13, θ = π/2 — on the registered grid (λ ∈ {0.5, …, 2.5} step 0.25 × μ ∈ {0, …, 1} step 0.125; 81 nodes per beta, 162 reads, charged). The contour is marching squares over the read values only; no carve output and no polynomial fed it. (Labelled cross-check, not an input: 1233's banked stage-1 P_sec polynomial evaluated on the same grid agrees with the reads to max 5.5e-11 at both betas — the reads and the assembled polynomial are the same field, as the basis-order gate already established.)

**Result: the contour does NOT separate, at either beta. Score 13/16 at β = 1.0 and 13/16 at β = 0.1363; the mismatches are the same three boxes at both betas: 5, 10, 15.** The field itself is nearly β-identical at this centre (centre values agree to ~6 digits between betas), so the two scores are one measurement read twice, not two independent ones.

The measured anatomy, stated exactly:

- The three excluded boxes are predicted correctly, and they are distinguished in the field not by their centres but by their interiors: boxes 9, 13, 14 are the **only** boxes negative at all 9 of their interior grid nodes (0 positive / 9 negative each) and the only boxes the contour does not cross.
- Each mismatch is one-directional — a box whose centre is P_sec-negative but which is **not** excluded, because it contains passes: box 5 (centre −0.171, nodes 3+/6−, contour crosses; banked obstruction: pool passes in its closure), box 10 (centre −0.286, nodes 3+/6−, contour crosses; grid-confirmed pass), box 15 (centre −0.400, nodes 1+/8−, contour crosses; grid-confirmed pass). No banked-excluded box is missed by the centre rule; the rule over-predicts by exactly the contour-crossed, centre-negative boxes.
- So the boundary of L13's excluded block is **not** the P_sec = 0 contour read at box centres. What the field does say, at grid strength: the excluded block is the set of boxes the negative region covers **entirely** — the contour separates passes from fails pointwise (it is the pool's separating condition, 1233), but box exclusion is a whole-box property, and the block's edge is where the contour stops crossing boxes, one box in from where it stops crossing centres. That whole-box reading is an observation on this record, measured on the registered grid — it is **not** the registered score and is not banked as a new rule; a phase that wants it as a criterion must register it and test it at another centre.

**Hairline disposition** (named on the prediction record before the reads, and here): the (0,0) pool state lies outside the carve square (λ ≥ 0.5) and is not a node of this test. On 1233's banked record its P_sec is positive at both betas (+7.54e-5) while the state FAILs on the D leg alone (D3n ≈ 1.2e-10 < F, inside the D-sandwich gap) — a D-leg point event, not a margin-field event. The contour test neither touches it nor claims it.

**Scope**: a separating contour would have been a candidate closed-form boundary at L13 only; the decided negative is likewise L13-scoped. Nothing here generalises to the genus, and nothing here defends a member.

## Spend

Phase totals {0 audits / 0 screens / 207 refined} against caps {20 / 60,000 / 8,000}; stage-0 sub-cap usage {0 / 0 / 26 refined} against {6 / 20,000 / 2,000}. No guard tripped; no cap approached. Solver CPU recorded per attempt (Arm A carve 58.2 s total).

## Incidents

None. The box-9 SCS certificate rejection is the registered decision order working as designed (recorded above as a machinery event, per the 1233 precedent).

## What remains

- **The theorem map at L13 is now closed at both registered angles** (π/2 in 1233, π/4 here), and the wild contour hypothesis is decided negatively at its home centre. The map over L13–L18 at θ = π/2, β ∈ {1.0, 0.1363} stands as banked in 1222–1233, with L13's block now known to be a centre property, not a plane artefact.
- **Logical remainders** (priced, optional, declining value — none charged): further betas at L13/L18; L19+ on the high side; a π/4 control at a second new centre.
- **Wild remainder, registered here for the parent's disposition**: the whole-box form of the contour observation — "a box is excluded iff the seed margin field is negative at every grid node of the box" — held exactly on all 16 boxes at both betas of L13 under the registered grid. It is one centre and one grid; as a criterion it would need registration and an out-of-sample centre (L17, whose single excluded box 13 is the cheapest test: the rule predicts its box 13 is all-negative and every other box has a positive node). Priced as a scoping read on banked constructions, no new construction.
- **The (0,0) D-sandwich hairline** remains the carried methods question (now measured at three centres: L13, L14, L18): pool-level separation at pass-rich and edge centres is limited by the sandwich gap at D3n ~ 1e-9–1e-10.
- The continuum and pose lines are untouched by this phase; BREP stands as successor candidate; the Gate-70 trigger is unchanged.
