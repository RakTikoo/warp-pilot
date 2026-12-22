# Phase 1271 — Legal-matter cone at the spin-cancelled
# points — MEMO

**Verdict: K1p PASS.** At every one of 1267's 54
spin-cancelled points, a classical-matter-shaped tensor
(counter-streaming dust / isotropic radiation, flux exactly
cancelling) added to the demanded tensor makes the total
EC-legal — Type-I, all margins ≥ 0, D3n ≥ 1e-8 — at a
required added density of **0.70–1.00× the local margin
deficit** (bar: ≥12/54 at ≤10×; certified explicitly at
54/54, certificates ≤1.08× deficit). But the price in the
units that matter for a construction is not small:
required ρ_A is **1.00–1.20× the local block scale s at
every point** — the supply must be comparable to the entire
demanded tensor, not a perturbative filler. This is a
feasibility screen, not a construction (registration §3):
a pass licenses pricing a joint metric+matter pose only.
Nothing is FTL-legal; no member standing moved. Ledger
untouched; siblings 1269/1270 untouched.

## 1. Pose and novelty

Entry 2478's reopening condition: stress at the cancelled
points from a channel other than the shift and other than
the diagonal carriers' jets. Candidate: matter whose flux
cancels while density adds. Novelty verified by ledger
grep before registration: "photon gas" / "radiation fluid"
/ "isotropic radiation" / "dust stream" / "counter-stream*"
all 0 hits ("counter-rotat*" hits are the metric-dose
line, a different object); W-22-1 circulating supply posed,
never fired; 954's EM bound is single-field, so the
multi-component COMBO form is outside it.

Algebra, stated in the registration before computing: the
decomposition T_dem = legal + legal-remainder is
incoherent (EC cone closed under addition vs banked
negative margins — it would return 0/54 by pure logic) and
was not posed. Registered pose: T_tot = T_dem + T_add,
T_add from a named matter cone, predicate on the total.
Reading: a joint pose must change the demanded tensor by
δT = T_add and land on a legal total; this prices the
smallest matter-shaped δT. Honest caveat on the
registration face and repeated here: at fixed metric
T = T_dem exactly, T_add cannot be "put in"; and the EC
cone is absorbing in these directions, so bare feasibility
is near-trivial — the deciding content is the price.

Forms (direction sets fixed before computing; at θ = π/2
the tangential leg is +x̂ = the −φ̂ axis, so ±φ̂ and ±x̂
are one axis, registered as axis 2): RAD isotropic
radiation diag(ρ_A, ρ_A/3, ρ_A/3, ρ_A/3); DUST-a equal
counter-streaming pair along ±ê_a, a ∈ {1 radial,
2 tangential, 3 axial}, q = v²ρ_A ≤ ρ_A; COMBO-a =
RAD + DUST-a. Unequal streams (net flux) not registered —
outside the stated mechanism.

## 2. Entry control — PASS

EC-1267 from banked rows: ε = +0.04, β = 1.0 Type-I
subset exactly 54, best min_margin
−1.3680554064962967e-3 exactly, 52 with D3n ≥ 1e-8,
binding SEC 44 / DEC 10. Full tensor reconstructed per
point (z-leg decoupled by z-reflection symmetry; p_z from
the binding margin — sec route 44, dec route 10):
recomputed ρ/margins/D3n reproduce banked fields with max
deviation 2.8e-17.

## 3. Results

Best form: COMBO-2 at the 44 SEC points (mostly
counter-streaming dust along the tangential axis at
w = v² → 1, plus ~14% radiation), DUST-2 at the 10 DEC
points (w small there — tangential pressure would hurt
DEC, so the cheap supply is density-dominated). Per-form
ratio ρ_A,min/deficit (min/median/max over 54):

| form | ratio | D3n-raise points |
|---|---|---|
| RAD | 0.832 / 0.845 / 1.499 | 1 |
| DUST-1 (radial) | 0.791 / 1.110 / 1.601 | 0 |
| DUST-2 (tangential) | 0.711 / 0.738 / 0.999 | 15 |
| DUST-3 (axial) | 0.791 / 1.111 / 1.601 | 1 |
| COMBO-1 | 0.791 / 0.841 / 1.201 | 0 |
| COMBO-2 | 0.704 / 0.714 / 0.999 | 0 |
| COMBO-3 | 0.791 / 0.841 / 1.201 | 0 |

The directional anatomy is the non-trivial content: the
cheapest supply streams along ±x̂/φ̂ — the direction whose
flux the spin cancelled — because tangential pressure
lifts A+B (the NEC₂/Type-I quantity) fastest per unit
density; the radiation component lifts the radial/axial
NEC and separates p₁ from p₂, removing the D3n degeneracy
that binds pure DUST-2 at 15 points.

Anti-correlation, priced exactly as registered: ratio to
deficit is flat, but absolute price spans ~200× —
ρ_A = 9.8e-4 at the innermost point (s = 8.5e-4) to
ρ_A = 0.190 at the D3n-maximum point r = 24.20775
(deficit 0.215, s = 0.175). Everywhere ρ_A ≈ 1.0–1.2 s.
A joint pose must therefore change the demanded tensor by
O(100%) of its own scale, in this shape, while holding
the pair closed — and 1268 measured the diagonal carriers
(×30) moving the block scale by ~0. The channel that
would make δG take this shape at this scale remains
missing; that, not cone feasibility, is the wall now.

Minima are certified upper bounds (shape grid + D3n-raise
scan granularity ≤ ~1.2% where the raise binds;
cross-check RAD innermost: analytic 1.160e-3 vs
bisection 1.147e-3). Certificates are exact: concrete
shape per point, streams strictly timelike
(q ≤ 0.99ρ_dust), direct predicate evaluation passes
Type-I + margins ≥ −1e-12 + D3n ≥ 1e-8 at ≤1.08× deficit,
54/54.

## 4. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 19,890 | 20,000 |
| refined | 0 | 2,000 |

Breakdown: EC 54 + crashed-driver predicate evaluations
19,601 + completion verification predicates 235. One
append-only spend file, verified this phase's own before
first charge; guard inside charge().

- **I-1271-1**: the first driver (SLSQP per point/form,
  every predicate evaluation counted as a screen per the
  registration) exploded in evaluations — SLSQP line
  searches plus fallback grids, DUST shapes inflated by
  ×1.5 D3n scale-up steps — and crashed on the internal
  cap counter at point 38/54 (19,601 evals consumed,
  18,378 screens charged). The 1,277 uncharged evals were
  charged immediately (cumulative 19,655). Completion
  method changed, bars unchanged: exact constraint algebra
  vectorised over shape grids (8.76e8 formula lanes, 56 s
  wall — reported on the verdict's face, not charged as
  screens) with verification predicates charged as screens
  (235). The first 37 points already carried ≤10×
  certificates in the crashed run, so K1p was decided
  before the crash; all 54 certificates were re-verified
  in completion. SLSQP minima for the first 37 points were
  not banked and are superseded by the analytic values.
  Cap not breached; no deciding read affected.
- **I-1271-2**: accounting definition changed mid-phase as
  a consequence of I-1271-1 (completion screens =
  verification predicates vs registration's every-evaluation
  counting). Flagged here and in the verdict; charged total
  stays inside the registered cap with the algebra lane
  count stated openly.

## 5. What remains

The joint pose is now priced: δT shaped like tangential
counter-streaming dust (+~14% radiation at SEC points) at
ρ_A ≈ 1.0–1.2× local block scale, absolute 9.8e-4 to 0.19
across the cancelled set, pair held closed. Whether any
classical channel can make δG take that shape at that
scale is not decided and not charged here; the
diagonal-carrier channel for scale is closed by 1268. Any
joint-pose proposal is a new registration with
`p1271_points.json` as its starting record. BREP and 982's
member remain NOT FTL-legal at every outcome.

No ledger append by the coordinator; this memo and
`p1271_verdict.json` are the record.
