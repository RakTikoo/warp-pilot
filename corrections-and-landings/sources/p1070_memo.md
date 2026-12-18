# Phase 1070 — Memo: the wave-cone kill-test

Charge: ledger entry 2140, from the external-model
consultation (convex integration / Tartar wave cone
against the joining wall). Caps 10,000 screens +
1,000 refined. Registration (with Amendments
A1–A3) at `p1070_registration.md`, filed before
any charged read. Verdict: **W1 at reduced
strength** — see `p1070_verdict.md`; this memo is
the computation in order, with incidents on its
face.

## 1. Zone and states

One banked failed zone, selected by a deterministic
registered rule over 987's certificate re-audit
bank: the band_left window at β = 1.0, the cell
r ∈ [12.30, 12.34], θ ∈ [π/8, π/4]. Its m leg is
certified (sampled 1.1356e-04, B 2.2265e-06,
floor +1.1134e-04); its D leg is the failure
(sampled 1.3168e-11, B 2.3387e-11, floor
**−1.0219e-11**). The other banked windows were
degenerate instances for this test (thin_sec is
vacuum with sampled_D ≈ 0 throughout; the doorway
hairline carries B_m = inf) and were recorded, not
used. States: p⁻ = (12.30, 3π/16), p⁺ = (12.34,
3π/16) — the cell's r-endpoints at its θ-midpoint,
both locally feasible on the true route
(that_mp987; min margins 1.1521e-04 and 1.1634e-04,
D3n 2.684e-11 and 2.745e-11).

Entry controls (stage 0, `p1070_stage0.json`):
EC-A the selection rule re-derives the registered
cell from the bank, floors exact; EC-B a live
re-read of the cell reproduces both banked legs
digit-exact (differences 0.0 — reproduction class,
stronger than its comparison bar); EC-C both states
feasible on the true route, above the banked cell
minima as required; EC-D 12 foreign spend files
md5-unchanged, own file advanced exactly the 21
refined reads made.

## 2. The jump (stage 1)

M = ∂g(p⁺) − ∂g(p⁻) in the derivs algebra
(PAIRS10 × (t,x,y,z)), built in mp (dps 50); the
transcription cross-checks the f64 lineage route
at ≤ 4.1e-16 relative at both states. Singular
values (9.7443e-04, 2.7454e-04, 2.0403e-04, 0):
**rank 3**, no grey zone. The t column is exactly
zero; the z column is not (∂_z g_xz, ∂_z g_yz ≠ 0
at z = 0) — Amendment A1 corrects the
registration's expectation on this point. The
0-jet difference Δg is reported for scale only
(the cone constrains gradient jumps).

## 3. The symbol and the cone (stage 2)

The linearised Ricci principal symbol A_R(ξ) was
derived in sympy from the second-derivative part
of R_μν, in the PAIRS10 basis with symbolic ξ and
ḡ⁻¹. Self-checks: S1 pure-gauge amplitudes are
annihilated identically (exact, at a generic
rational metric); S2 at Minkowski, dim ker A_R = 4
at non-null ξ and 6 at null ξ, as registered; S3
dim ker A_G = dim ker A_R at sample ξ of both
kinds, where A_G is the trace-reversed form —
this is what licenses the registered reduction R1
(the deciding block is the Einstein block; the
matter amplitudes are free variables because the
background matter jets are not banked at the zone,
so no coupled compensation can be either used or
excluded by this phase — stated as a limit, §6).
Span exhibition: the 10 basis symmetric tensors
are each pure-gauge at their own coordinate
covectors, so span(Λ) is the full symmetric space
— no linear functional separates amplitudes, and
W2 could never have been certified from the
amplitude side. Sector symbols: the Dirac
principal symbol's determinant is (ξ·ξ)² exactly
(kernel iff ξ null, as registered); scalar, Proca
and the algebraic f(R) form contribute kernels
only at null ξ under the programme's carrying, so
at the non-null normals that actually occur (§4)
the Einstein block decides.

Cone at the zone background p\* = (12.32, 3π/16):
dim ker = 4 at a timelike ξ, **6 at an exact
algebraic null ξ** (stage 3's correction of stage
2's printed 4 — incident I-1070-3).

## 4. The per-term test (stage 2)

For each SVD term (a_i, ξ_i), ρ_i = |A_R(ξ_i)a_i|
/ (|A_R|_F · |a_i|) in exact rational arithmetic
on the mp data, at all three backgrounds:

| term | σ | ρ (p⁻ / p\* / p⁺) | \|ξ\|²_ḡ | V0 |
|---|---|---|---|---|
| 0 | 9.744e-04 | 0.0308 / 0.0308 / 0.0308 | 0.435 | FAIL |
| 1 | 2.745e-04 | 0.0397 / 0.0397 / 0.0397 | 0.788 | FAIL |
| 2 | 2.040e-04 | 0.0 / 0.0 / 0.0 | 1.000 | pass |

Terms 0 and 1 fail structurally (ρ ~ 3–4e-2, ten
orders above the structural-zero scale; no grey
zone). Their normals are non-null, so the
registered sensitivity conditions V1 (coupled
scalar) and V2 (dynamical f(R)), which bind only
at null ξ, never engage. **The SVD-minimal
laminate does not connect the two states.**

## 5. The connection test (stage 3)

A per-term failure on one decomposition does not
decide connectability, and for a gauge system the
question must be posed gauge-corrected
(Amendment A2). Stage 3 tested membership of M in
the spans generated inside the (10×4) jump space
J (dim 40) by (G) the pure-gauge rank-one elements
(ξ⊗ζ + ζ⊗ξ)⊗ξ over 16 ξ-directions × 4 ζ's, and
(Nsp) the null-direction cone elements a⊗ξ with
ξ null at the background and a ∈ ker A_R(ξ)
(8 null directions per background, ker dim 6
each, verified). A_mp (the mp form of the symbol)
was cross-validated against the sympy matrix:
max difference 3.8e-30 after incident I-1070-4's
fix.

Gauge anatomy of the SVD terms: distance of a_i
to the gauge space at its own ξ_i is 0.0628
(term 0), 0.0964 (term 1), and **exactly 0.0**
(term 2). So term 2's V0 pass is pure gauge — a
coordinate-wave direction, physically empty — and
terms 0/1 are mostly gauge in amplitude (94% /
90% by norm) with a non-gauge core that the symbol
sees and rejects at their normals.

Span result, at all three backgrounds:
**rank(span G) = 40 = dim J** (float residuals
~4.1e-15 for the least-squares representation of
M). At p\* the membership was verified in mp: 40
pivoted gauge generators solve for M with
residual **0.0** and max coefficient 3.7e-04.
span(G + Nsp) is then full a fortiori. The result
is a property of the operator at these backgrounds,
not of this particular M: **the linear span of the
ungauged Einstein wave cone is the entire jump
space, so no gradient difference can be obstructed
by the cone, and W2 is unreachable at these
backgrounds.** A first mp verification attempt via
normal equations on the full dependent support was
singular and was replaced by the pivoted square
solve above.

## 6. What the verdict does and does not cover

W1's strength is exactly this: Tartar's necessary
condition for a laminate connection — membership
of the difference in the wave cone's generated
set — is satisfied in its weakest (linear-span)
form, and the cone itself is shown to impose no
obstruction for this operator at all. NOT decided:
(i) whether a laminate TREE exists whose
intermediate states are admissible — the
intermediate jet is off-ansatz and its second jets
are undetermined by anything banked; this is the
Λ-convex-hull question for the admissible set K,
and it is where the joining wall now provably
lives; (ii) nonlinear and lower-order (subsolution)
control; (iii) coupled matter compensation of
individual terms (reduction R1: background matter
jets are not banked at the zone, so matter
amplitudes entered as free variables; sourcing
them is a priced item below). The pointwise
no-exotic standard is untouched by this phase:
nothing was constructed, and no margin was claimed
for any non-banked state.

Handling of the standing requirements, for the
successor's design: the no-exotic standard is
pointwise in the total stress, so every layer
state of a laminate must be audited on the true
route in its own right — the certificate machinery
applies to layer states unchanged, but its
variation bounds scale with the gradient jump
across the oscillation wavelength, so a
construction must carry wavelength ≪ zone size
with the B-terms re-derived, not assumed. The
certificate also presumes C² margins; a laminate
is Lipschitz in ∂g, so the continuum defence would
need a piecewise form (per-layer certificates plus
interface terms) that does not yet exist. Both are
part of the successor's price, not details.

## 7. Successor, priced

**Phase 1072 — the admissibility pose** (stage-0
kill-test; suggested caps 10,000 screens + 1,000
refined, same discipline): decide whether the
first-jet path from p⁻ to p⁺ admits intermediate
states that can be admissible at all. Stage 0:
(a) source the background matter jets at p⁻, p\*,
p⁺ through the 990 jet algebra (closes reduction
R1's gap and makes coupled compensation testable);
(b) search a discretised tree of intermediate
1-jets between the states (layer normals from the
stage-3 generator set), scoring each node by the
strongest necessary admissibility conditions
computable from the 1-jet plus the sourced sector
jets, on the true route; (c) verdict: an admissible
chain exists (price the full laminate construction,
including the piecewise certificate of §6) or a
node-level separation is exhibited (the genus
closes at the admissibility layer, with the
separating condition named). If (b)'s necessary
conditions prove too weak to decide either way at
the cap, the phase lands W3-style with the exact
missing condition priced.

## 8. Incidents

- **I-1070-1** (stage 1, first run): the
  reconstruction check omitted the σ factor and
  the stored terms were unit amplitudes. Diagnosed
  on the persisted M (eigen-residuals 0, |Mξ| = σ
  exact); singular values, rank and M unaffected;
  corrected rerun; recorded in `p1070_stage1.json`.
- **I-1070-2** (stage 2, first run): my
  hand-written ℓ_R formula had the opposite sign
  to tr(A_R), so the coded A_G had kernel dims
  3 / 5 instead of 4 / 6. Caught by the registered
  self-check S3 before any use; fixed by building
  ℓ_R by contracting A_R itself, consistent by
  construction; rerun clean (S3: 4/4, 6/6).
- **I-1070-3** (stage 2 cone characterisation):
  dim ker at the constructed "null" ξ printed 4 —
  an artifact of rationalising an algebraic (√)
  direction to 30 digits, which exact rank over ℚ
  cannot see as null. Stage 3 recomputed with the
  direction kept algebraic: **6**, as theory
  requires. The per-term tests were unaffected
  (their ξ are non-null by 0.43 and 0.79 in |ξ|²).
- **I-1070-4** (stage 3, first validation): the
  hand-coded mp symbol double-counted the diagonal
  basis elements (the two index-match conditions
  coincide at α = β). Caught by the registered
  sympy cross-validation (max diff 1.19); rewritten
  by applying the tensor formula to explicit basis
  matrices; post-fix agreement 3.8e-30.
- **I-1070-5** (Amendment A2's reasoning): A2
  supposed M ∈ span(G) alone would contradict the
  states' distinct margins. It does not — gauge
  jumps at different layer normals do not compose
  into one coordinate transformation. Corrected by
  Amendment A3, filed after stage 3's scout and
  before this verdict, with the case analysis
  restated and all bars unmoved. The deciding
  computations were unaffected; the correction
  changes only how the span result reads.

## 9. Spend

Stage 0: 21 refined (entry-control re-reads).
Stage 1: 4 screens + 6 refined (the states' reads
and the midpoint). Stages 2–3: pure algebra on
persisted data, no charged reads. **Total:
4 screens + 27 refined against caps 10,000 +
1,000**, in the single append-only file
`phase1070/results/p1070_spend.jsonl`, verified
at registration and mirrored at every stage.
