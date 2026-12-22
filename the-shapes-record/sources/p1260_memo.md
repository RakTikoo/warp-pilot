# Phase 1260 memo — the forward assembly (field-first kill-test, drive side)

## Verdict: K2 FAIL

Both K1p clauses fail at β = 1.0. (1) No bubble-like shift
region assembles: the assembled state's shift-analogue
profile is a sign-changing slab that fills the band, not a
wall. (2) Type-I blocks with all margins non-negative and
D3n ≥ F = 1e-08 hold at 1 of 120 off-sample band points
(0.83%, bar 50%). The blocks fail by a third mechanism,
named below — neither dust collapse nor flux dominance.
The forward direction closes at kill-test depth, and the
jet-shape theory (entry 2457) stands unrefuted from this
side too. Scope: a kill-test on one smooth field input,
not a theorem. BREP, the pair background and 982's member
remain NOT FTL-legal at every outcome.

## Novelty control — PASS (the forward direction is new)

Verified from the record before any assembly (full basis
in `p1260_plan.json`). Every consumer of the 994-lineage
assembly on the record uses it inversely or
diagnostically: 994 (per-knot z solves against the member
target), 1002, 1005 (collocation solve), 1009, 1040
(batched solves), 1048/1050 (diagnostics of banked
solves), 1206/1210 (TRF solves on the transplant),
1211/1213 (corrected-route diagnostics of banked solves),
1231/1241/1245/1256 (realisation solves against 982's
target geometry). Distinguished, not forward runs: sector
cone evaluations at free point jets (633, 990, 1239 —
algebraic span tests, no profile, no state read); Phase
46 (entry 53 — a Proca field prescribed on a prescribed
geometry, coverage read, designer-sustained); Phase 94 T1
(entry 129 — a null-flow stress prescribed, sourcing an
exact Vaidya segment; a stress prescription, not a field
z); Phases 253/257 (a Dirac superposition matched
inversely to T_req pointwise); Phase 249 (entry 638 —
channels prescribed at read level only). The wormhole
leg's field-first work — Phases 47/74/77 (entries 54–60,
82, 219): k-essence and Einstein–Dirac(–Maxwell) systems
with field content prescribed and geometry solved
jointly — is a different leg (paused), a different
question (wormhole throat clauses), and different
machinery; cited and distinguished per the charge.

## Entry control — EC-ASSEMBLY PASS at diff 0.0

Through the ADOPTED corrected route
(`p1213_lib.build_radius1210` + `deciding_read_corr`,
entry 2363's basis — not the convicted lib read), at the
diagnosis knot r = 24.218 with 1210's banked v5 z:
dev_rel = 0.004757339436861002, E_over_sc = [0.0,
4.117459191447339e-17, 0.247670531344183], T_scale =
39.70309444844888 — each at diff 0.0 against 1213's
restated adoption read. Profile jets verified against
finite differences (worst relative error 3.1e-08). The
phase adjudication wrapper was cross-checked against
`p1213_lib.adjudicate` at 4 points (2 radii × 2 betas):
identical on every deciding scalar.

## The input (stated in p1260_plan.json before assembling)

Smooth few-mode profiles over the wall band, one mode per
sector, four modes total. Nothing solved, nothing fitted.
With R = 24.205, ℓ = 0.015, P(r) = (1 − tanh((r−R)/ℓ))/2
(plateau/step), W(r) = sech²((r−R)/ℓ) (wall bump):

- φ(r) = A_φ·P(r), A_φ = +0.038694534714470465
- ψ(r) = A_ψ·P(r), A_ψ = +0.00015711350641143957 (set so
  peak |ψ′| = 0.005237116880381319)
- χ(r) = A_χ·W(r), A_χ = +1.1903682656342651
- σ(r) = A_σ·P(r), A_σ = −0.4999999999000024

Amplitudes are 1231's banked realisation z values
(`p1231_field_record.json`): the value components at the
wall record r = 24.2009739290 (nearest the wall centre),
cross-checked against the strict-band records at
24.1906185899 and 24.2156185899. Each sector's z jets are
the prescribed profile's own analytic derivatives — a
real field's jets are slaved to its values. As stated in
the plan, the smooth second jets therefore exceed the
banked point-solve jets by orders of magnitude (c2 peak
10,581 vs banked band max 0.00597; s2 peak 855 vs
0.00179): the banked z's are free per-knot parameters,
untied to neighbouring values. That difference is the
experiment. Width ℓ = 0.015 is twice 1252's w — the
widest wall the band admits with plateau (P = 0.982 at
24.175) and tail (P = 0.018 at 24.235) both inside.

Base: BRED3-HDN-4 (the corrected route's adopted base),
derivs evaluated at the read β; `assemble_corr` verbatim.

## The reads (120-point grid, 1252's form, both betas)

Grid r_k = 24.205 + (k+½)·0.0005, k = −60..59
(24.17525…24.23475); every point off-sample (analytic
profile, no lattice). Shift-analogue read form, stated
before reading: ρ_asm(r) = −That[0,0] of the assembled
tensor in the assembly's adapted frame, judged against
the record's bubble criterion translated to the stress
side (argmax in the central half; edges ≤ 10% of max;
half-max set ≤ 60 points).

**β = 1.0:** Type-I 120/120. D3n healthy everywhere:
min +0.00106, median 75.5, no negatives. Block scale s
never collapses: [9.31, 108.2], median 58.7. Flux
negligible: flux/s median 0.0023, max 0.023; blocks
essentially diagonal. Margins: pass at 1/120 points
(r = 24.21575, min margin +2.082, SEC binding);
min-margin median −63.6, worst −161.7 (r = 24.18925, DEC
binding). At the wall centre (r = 24.20525): margins
nec/wec/dec −11.72, sec −85.06; D3n +298.1; s = 100.9.

**β = 0.1363 (control):** identical outcome — Type-I
120/120, pass 1/120 at the same radius, D3n min
+0.00106, s min 9.31, min-margin median −63.6, flux/s max
0.0031. β-independence, as the theory states.

**Bubble test:** fails. |ρ_asm| max = 108.2 at
r = 24.18925 — the inner shoulder, just outside the
stated central-half window [24.19, 24.22] (criterion (i)
fails on the letter by 0.00075 in r). Edges are not
quiet: |ρ| = 41.1 at the first point and 18.3 at the
last; the outer-5 maxima are 47% and 23% of the band max
against the 10% bar (criterion (ii) fails decisively, so
the verdict does not hinge on (i)). The half-max set is
exactly 60 points (criterion (iii) passes on the
letter). The profile changes sign across the band:
+41.1 (24.17525), +108.2 (24.18925), −89.2 (24.20525),
+18.3 (24.23475) — a sign-changing slab, not a wall.

## Anatomy — why the blocks fail

Not dust: s ≥ 9.31 everywhere (median 58.7). Not flux:
flux/s ≤ 0.023. The assembled tensor is Type-I with a
healthy discriminant at every point — and its eigenvalues
are wrong-signed at O(10–100) depth at 119/120 points.
The carrier is the χ sector's second jet (sector split at
the wall centre, β = 1.0, diagonals T00/T11/T22/T33):
χ contributes (+95.76, +0.017, −104.85, −104.85) of the
total (+89.18, +27.56, −100.89, −100.89); σ contributes
(−6.71, +27.13, +4.09, +4.09); ξ is O(0.4), ψ O(1e-5).
A smooth χ profile at the wall width carries
W″(R) = −2/ℓ², so its assembled stress is set by
A_χ/ℓ² in scale and by the profile's curvature in sign;
the second jets of P and W change sign across the wall,
so the assembled stress oscillates in sign on the wall's
own scale and the margins — value audits of the resulting
tensor — fail almost everywhere. Secondary read: dev_rel
against the base's T_req is ~1.8e7 at the wall centre
(the base requires ~5.7e-06 in the diagonal channels
there): the forward field does not accidentally
reproduce the member's stress either.

In the theory's terms: prescribing a value-shaped field
does not put the design on the right side of the
mismatch, because the assembled stress is still
jet-carried — the field's own derivatives, slaved to its
values at any wall-admitting width, land as large,
sign-alternating stresses that the value-shaped audit
refuses nearly everywhere. The one passing point
(r = 24.21575, both betas) sits on the wall's outer
slope where the sector stresses happen to align.

## Spend

{audits 0, screens 2442, refined 245} against caps
{40, 200,000, 6,000}. Charge table in `p1260_plan.json`;
every charge went through the guard on the phase's own
cumulative file (`p1260_spend.jsonl`, verified as this
phase's own before the first charge).

## Incidents

1. First EC script run crashed on a wrong key into
   `p1213_adoption.json` (the banked z lives in
   `p1211_diagnosis.json`, per the adoption's z_source)
   after the grounding charge; grounding was charged
   twice (2 screens total). No deciding read affected;
   EC then passed at diff 0.0.
2. First forward-driver launch crashed before any charge
   on an `analytic_derivs980` input-shape mismatch
   (points must be a (1,3) array — derivs_at's form);
   fixed to the lineage calling form and verified with a
   one-point smoke test (10 screens + 1 refined, charged,
   not banked as a grid record) before the full run.
3. The analysis script's first run had a
   dict-comprehension bug (no charges; it reads banked
   records only); fixed and re-run.

## Records

`p1260_plan.json` (novelty control, charge table, input,
read forms, bars — all stated before running),
`p1260_ec.json`, `p1260_reads.jsonl` (240 point records),
`p1260_summary.json`, `p1260_sector_anatomy.json`,
`p1260_crosscheck.json`, `p1260_spend.jsonl`,
`p1260_verdict.json`, this memo. Drivers and lib in
`phase1260/work/` (resumable from the banked reads).
