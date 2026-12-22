# Phase 1222 memo — THEOREM LINE: THE QUADRATIC PROMOTION AND THE JOINT CONDITION

**VERDICT: K1 PASS, on both registered limbs
independently.** Stage 0 settles the component
question affirmatively: **every That component is
exactly quadratic in θ on the slice** (worst mp
least-squares residual 5.08e-12, on T00; every
other component ≤ 4.7e-16, and the out-of-plane
column is identically zero). Stage 1 assembles
the **joint polynomial condition in closed form**
— the exact degree-12 discriminant P_D(θ) ≥ 0
together with the margin-side component
conditions (sec first) — and verifies it against
all 44 banked slice states: **non-vacuous** (all
10 banked passes satisfy every condition) and
**separating** (all 34 banked failures violate at
least one condition; P_sec alone is violated at
all 34, while P_D alone separates nothing, as
banked by 1219). Stage 2 therefore opened, and
the carve banks **36 verified SOS/Farkas dual
certificates** excluding named boxes under the
joint conditions (12/16 boxes on each L15 slice,
6/16 on each L16 slice), each certificate
verified independently of the solver and each
excluded box's centre read back as a true failure
on fresh reads. All certificates are
solver-strength statements about the joint
polynomial system, never proofs. Spend {0 audits
/ 0 screens / 80 refined} vs caps {20 / 40,000 /
8,000} and stage-0 sub-cap {6 / 15,000 / 4,000} —
inside on every axis; no guard softened; no
pickle. Ledger not touched.

## Entry controls — all pass

- **EC-LAW-REDUX PASS.** 1217's identity fit
  recomputed from the banked record: max relative
  residual 3.38942526835456e-16, identical to the
  banked value.
- **EC-QUAD PASS.** 1219's quadratic block fit
  recomputed from the banked stage-1 raw reads:
  all four (centre, beta) quadratic residuals and
  affine LS residuals reproduce the banked values
  to every printed digit (quadratic max
  7.621309287134789e-12; affine LS 5.52e-6 — the
  affine failure reproduced beside it).
- **EC-CONFIRM PASS.** 1219's stage-0
  confirmations recomputed from their banked
  reads: segment affinity errors
  5.779909884040535e-11 (L15) /
  4.065414671572398e-10 (L16), identical to
  banked; amplitude exponents 1.8498234102748534
  (HDN) / 2.044160830708696 (AMP), identical.

All three controls are pure analysis of banked
records; no charged evaluation.

## 1. Stage 0 — the components are quadratic

Fresh full-That reads (mp, true adapted frame,
the 1219 read route) at the 11 registered slice
points × 2 centres × 2 betas = 44 refined. The
registration priced ~24 fresh refined; 44 were
run because the four components 1219 did not
bank (the out-of-plane column T03/T13/T23/T33)
need reads at every point the fit is judged on,
and the same reads double as a same-path
reproduction of 1219: **every fresh read
reproduces 1219's banked block entries, D3n and
margins at diff 0.0.** The pricing note is on the
stage-0 record's face, written before the reads.

Per-component mp quadratic LS fits (basis 1, λ,
μ, λ², λμ, μ²; adjudication bar: max relative
residual ≤ 1e-9, stated before the reads).
Worst relative residual per component across all
four (centre, beta) combinations:

| component | worst rel residual |
|---|---|
| T00 | 5.081e-12 |
| T01 | 3.411e-32 |
| T02 | 3.065e-16 |
| T03 | 0.0 (identically zero) |
| T11 | 3.975e-16 |
| T12 | 7.849e-36 |
| T13 | 0.0 (identically zero) |
| T22 | 1.948e-16 |
| T23 | 0.0 (identically zero) |
| T33 | 4.666e-16 |

Three structural facts ride along. (i) The
out-of-plane column decouples exactly: T03, T13,
T23 vanish identically at every read, so the
e3 direction is an exact eigendirection of the
adapted-frame SET on the slice. (ii) T01 and T12
are numerically zero (≤ 1e-32 fit scale) — the
adapted frame is an eigenframe of the SET at
θ = π/2 to that precision, with T02 (≤ 3.1e-16
residual, values up to ~1.2e-4) the only
material cross term. (iii) The one component at
the 1e-12 scale is T00, at the same value
(5.08e-12) in all four combinations — the
float-jet rounding floor of the build route,
the same scale as the block's 7.62e-12. The
promotion's premise is therefore exact at every
scale the reads can see: **on this slice the
full SET is a quadratic polynomial in θ**, and
every margin condition that is polynomial in
the components is a polynomial condition in θ.

## 2. Stage 1 — the joint condition, closed form

Assembled per centre per beta from the stage-0
fits (sympy, exact rational coefficients):

- **D side:** P_D(θ) = disc(B(θ)) −
  F·||B(θ)||²_F²/81, B the spatial block of the
  quadratic component map. **Degree 12, 91
  terms** — the degree-12 object 1219's memo
  priced. The sympy closed form and the mp
  evaluation of the fitted map agree to
  6.5e-48 relative at the slice states.
- **Margin side** (adapted-frame component
  conditions, sec first — the segment binder):
  P_sec = T00+T11+T22+T33 (the SEC trace branch),
  P_rho = T00, P_nec_i = T00+Tii, P_dec_i =
  T00−Tii (i = 1, 2, 3); each quadratic in θ.
  These are the frame components of the margin
  branches, not the spectral branches: the
  discrepancy is measured in mp at every slice
  state and carried on the record — max
  |P_sec − (ρ + Σp)| = 3.13e-5, attained at the
  near-degenerate S2 states (spectral gaps
  ~1e-4, where frame and spectrum genuinely
  blur); ≤ ~1e-8 at every other state; **no
  sign disagreement at any of the 44 states**.

Verification against the 44 banked slice states
(label PASS iff Type-I, all four spectral
margins ≥ 0, D3n ≥ F): **10 PASS, 34 FAIL. All
10 passes satisfy every P_i** (their shallowest
margin-side value is +1.59e-4; P_D at S2 is the
banked hairline +1.16e-21 ≥ 0). **All 34
failures violate at least one P_i**: P_sec is
violated at 34/34, P_nec_2 and P_nec_3 at 32
each, P_rho/P_nec_1/P_dec_1 at 16 each,
P_dec_2/P_dec_3 at 12 each. P_D alone separates
nothing (≥ 0 at every state, tabulated — 1219's
finding, not re-litigated); the margin side
alone separates completely on the banked
states, and P_sec alone does. The joint
condition is therefore non-vacuous and
separating at the registered letter — K1's
first limb is met without the carve.

## 3. Stage 2 — the carve (Gram dim 28)

Solver environment, as registered: SDPB absent;
the install step was attempted at stage 2 and
**succeeded** — cvxpy 1.10.0 / scs 3.4.0 into the
venv from PyPI (clarabel 0.11.1 came with it and
served as the retry solver). Certificate form
per box: −1 = σ0 + τ_D·P_D + Σ σ_i·P_i +
Σ η_j·g_j with σ0 SOS of degree ≤ 12 (Gram
dim 28), σ_i/η_j SOS of degree ≤ 10 (Gram 21),
τ_D ≥ 0, P_D normalised by its max |coefficient|
(recorded per slice). A box is EXCLUDED only
when the returned Gram matrices verify
independently of the solver: min eigenvalue
≥ −1e-5 and polynomial-identity max relative
residual ≤ 1e-4.

**36 of 64 boxes EXCLUDED**, every certificate
produced by SCS and verified at far better than
the tolerances (worst Gram min eigenvalue
−2.46e-07; worst identity relative residual
9.22e-10):

- L15 (24.2171185899), both betas: boxes 5–16
  (all μ ≥ 0.25) excluded; boxes 1–4 not.
- L16 (24.2186185899), both betas: boxes 5, 9,
  10, 13, 14, 15 excluded; the rest not.

Verification reads: one fresh refined read at
each excluded box's centre (36 refined) — **all
36 true states FAIL**, shallowest min margin
−1.2236. The carve and the true reads agree
everywhere they were both taken.

The 28 NOT EXCLUDED boxes (never feasible —
only "no certificate produced") fall in three
groups. (a) The μ ∈ [0, 0.25] row, boxes 1–4 on
every slice: their closures contain the ray
pass points (1, 0) and (2, 0), so no sound
certificate can exclude them — on the L15
slices the solvers returned infeasible for the
SOS program there, as they should. (b) At L16,
box 7 contains the interior pass (1.7, 0.35)
found by the stage-0 reads, and boxes 6/8
border it. (c) At L16, boxes 11, 12, 16 produced
no verifiable certificate from either solver at
this SOS degree (SCS non-convergence, Clarabel
error) — a degree/SDPB question, priced below,
not a feasibility signal.

Scope, stated plainly: the certificates exclude
boxes for the **joint polynomial system** —
whose D side is the exact discriminant
condition and whose margin side is the
adapted-frame component system of §2, verified
to agree in sign with the spectral margins at
all 44 banked slice states (discrepancy
≤ 3.13e-5, at S2 only). They are
solver-strength statements, not proofs, and
they live on the (λ, μ) slice at the two
centres, two betas, θ = π/2.

## 4. Verdict basis

K1's first limb: met — the joint polynomial
condition in closed form on the slice, verified
non-vacuous (all banked passes satisfy it; all
34 banked failures violate it, against a bar of
at least one). K1's second limb: met
independently — 36 banked SDP dual certificates
excluding named boxes under the joint
conditions, solver-strength as stated. K1p is
subsumed. **Verdict: K1 PASS.**

## 5. What remains

- **The unexcluded L16 boxes 11, 12, 16** (and
  6/8 if the feasible island around (1.7, 0.35)
  does not reach them): a higher-degree carve
  (σ0 at degree 16, Gram dim 45) or an SDPB
  install; solver CPU only, plus ~1 refined per
  newly excluded box for the centre read.
  Unpicked.
- **The frame/spectrum gap on the margin
  side.** The joint condition's margin side is
  the adapted-frame system; pressing the same
  claim to the spectral margins themselves
  needs the 3.13e-5 S2 gap either closed (an
  eigenframe-parametrised slice) or carried as
  a stated tolerance in the certificate. The
  gap is a near-degeneracy effect, not a fit
  defect.
- **Off the slice.** Everything here is the
  (λ, μ) slice at two centres, two betas,
  θ = π/2. Extending the joint condition and
  carve to the deciding cells' full scope is a
  larger object; this phase's rates price the
  per-slice-set cost (44 refined of reads +
  ~15 min solver CPU per 4-slice set).
- The pose-side analogue at the offset block
  (the registration's carried remainder) is
  untouched.
- The cert-side weight question: the
  registration's standing note says it reopens
  on any banked cert pass. This phase banks the
  first slice certificates; whether they are
  the passes that reopen it is the parent's
  call, flagged here.
- BRED3-HDN-4's recount/acceptance guard
  remains UNREAD (carried open item since
  1186; this phase did not touch it).
- BREP stands; no successor candidate arises
  from this phase.

## Incidents

- I-1222-1: the first stage-1 run labelled all
  44 states FAIL — the label test read a
  'typeI' key that the stage-0 spectrum record
  carries only in its non-Type-I branch. All
  polynomial values and violated lists were
  unaffected (they do not use the label); the
  10 states with empty violated lists were
  exactly the true passes. The test was
  corrected to the record's top-level typeI
  field and the run repeated before any verdict
  rested on it. Uncharged analysis; no
  re-reads. (The corrected run's labels match
  the independent stage-0 tabulation exactly:
  10 PASS / 34 FAIL.)
- I-1222-2: inherited p752 RuntimeWarning in
  the stage-0 reads (standing; no deciding
  read affected).

## Records

p1222_entry_controls.json (EC-LAW-REDUX,
EC-QUAD, EC-CONFIRM) · p1222_stage0_components
.json (adjudication rule stated before the
reads, all 44 full-That reads, reproduction vs
1219, per-component mp fits and residuals) ·
p1222_stage1_joint.json (closed-form P_D and
margin polynomials with rational coefficients,
the 44-state verification table,
frame-vs-spectrum discrepancies) ·
p1222_stage2_carve.json (solver environment and
install outcome, certificate form and
tolerances, per-box outcomes with banked Gram
certificates for the 36 excluded boxes) ·
p1222_stage2_verify.json (36 centre reads) ·
p1222_spend.jsonl · p1222_verdict.json.
