# Phase 1281 — The Constraint-Solve Posing — MEMO

**Verdict: K1p POSITIVE.** The York–Lichnerowicz
constraint system, posed at three of 1267's cancelled
points with 1271's priced matter as source, **is
satisfiable near the host at all three points** —
Newton converges to a unique, well-conditioned root
from both starts at every point, the corrections are
minute (data distance 1e-5…7e-5 at the primary roots),
and the satisfying set extends to a one-parameter
family along the added conformal-profile direction.
The constraint level is **not** the obstruction. The
audit of the solved data then splits the points: at
the **D3n-maximum point (r = 24.20775) every solved
data set passes the full audit** — Type-I, all
margins ≥ 0 (min_margin **+0.0937**, DEC-bound), D3n
**+3.45e-3** against the F = 1e-8 floor — with the
boost held and the data deep inside the stated
neighbourhood; at the innermost and median-margin
points every solved data set **loses Type-I** (the
discriminant goes negative under the solve: D3n
−4.19e-7 and −2.47e-4). K1p's letter is met at one of
the three points, so **a constraint-solve construction
front may be scoped**. This is a pointwise scoping
result, not a construction: the solved data are jets
at a point in a stated profile family under a stated
stationary-gauge embedding. 1271's pass remains a
screen; BREP and 982's member remain NOT FTL-legal at
every outcome. Charged in ledger entry 2499 under the
succession named at entry 2494. Registration:
`p1281_registration.md`; statement before running:
`p1281_plan.json`. Spend: ONE append-only file,
`p1281_spend.jsonl`; cap guard read inside `charge()`
before every stage.

## 1. Method control — PASS to proceed

No constraint-solve posing of the cancelled points'
data exists on the record. Ledger greps:
"LICHNEROWICZ", "HAMILTONIAN CONSTRAINT", "MOMENTUM
CONSTRAINT", "CONFORMAL CONSTRAINT" hit **only**
entries 2483, 2494, 2499 — the two council rounds
(the method named as Groq's residual value, then
ranked sharpest of the three doors) and this charge.
The one "CONSTRAINT SOLVE" hit in an early
massive-gravity wormhole-leg entry is a different
leg, ansatz and question. The realisation line's
CONS clause (1231–1261) is the divergence clause of
the full field equations at spline knots of the
member ansatz — not a conformal constraint solve for
(γ, K) with prescribed TT data. The field-first
constructions (916, 994 lineage) impose fields inside
a stated ansatz; no conformal decomposition, no
constraint solve about prescribed data, not at these
points. The question was open.

## 2. The solver route and its validation

Stated in the plan before any deciding read.
Extraction: `_tcov_mp_rot` transcribed verbatim
(source taken by `inspect.getsource`, only the return
statement extended to also return `dg`, `d2`), giving
the host metric's spatial 2-jet at dps 50. ADM split:
γ_ij = g_ij, β_i = g_ti, β^i = γ^ijβ_j, α² = −g_tt +
β_iβ^i, K_ij = (D_iβ_j + D_jβ_i)/(2α) (stationary
host); source ρ_dem = Tcov(n,n), J_i = −Tcov(n,∂_i).
Audit: a general stationary-gauge ADM Einstein
evaluator — the solved data is embedded with the
host's lapse and shift held (the boost held),
∂_tα = ∂_tβ^i = ∂_tK_ij = 0 at the point, ∂_tγ from
K — which for the host's own data reproduces the
host metric's actual 2-jet. Post-processing is
p993/p944's verbatim (`spectrum_mp`, `_frame_mp_true`,
`block_of_mp`, `cubic_disc_mp`), as in 1267's
`read_rot`.

The pose (YL about the host): prescribed data held at
the host's — γ̂ = γ_host, τ = trK_host, Â^TT :=
Â_host (the decomposition is taken about the host, so
zero amplitude returns the host exactly). Unknowns:
ψ = 1 + c_ψ·φ(r), φ = sech²((r−r_P)/0.00375), and the
longitudinal correction δW = Σ_a c_a·φ(r)·ê_a;
γ(c) = ψ⁴γ̂, Â(c) = Â_host + (L̂δW), K(c) = ψ⁻²Â(c) +
(τ/3)γ(c), so trK(c) = τ identically (asserted at
every converged solution: |trK − τ| ≤ 1e-67). The
host is maximal at all three points (τ = 2e-19 /
7e-17 / 4e-18). Source: ρ_src = ρ_dem + ρ_A with
ρ_A the point's 1271 **certificate** density; J_src =
J_dem unchanged — the certificate tensor is diagonal
in the adapted frame, so its momentum density
vanishes identically and only its density enters the
constraint source. Residuals in physical form,
F(c) = (H, M_x, M_y, M_z); Newton at dps 50, FD
Jacobian, convergence bar |F|∞ ≤ 1e-30.
Neighbourhood: dist ≤ 0.25 in the host's adapted
frame (componentwise |δγ|/max|γ| and |δK|/max|K|;
host scales: max|γ| = 1.0 at all three points,
max|K| = 4.58e-5 / 2.69e-2 / 1.61e-3). Profile
restriction on the face of the plan: ψ and δW carry
centred radial bump profiles, so ∇ψ(P) = 0 — a stated
finite sub-family of the YL unknown space.

## 3. Entry controls — ALL PASS

- **EC-STACK**: 3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 /
  1.14.0 — matches 1267's record exactly.
- **EC-JET**: the transcribed jets route's Tcov vs
  the original `_tcov_mp_rot` at the three points:
  **diff 0.0** on every component, and on g.
- **EC-ADM**: the ADM evaluator fed the host's data
  reproduces the assembly's Tcov to max component
  diff **5.2e-54 / 5.1e-68 / 4.2e-54** (comparison
  bar 1e-25); the host's constraint residuals with
  its own source are ≤ **5.35e-51** at every point
  (the sign conventions and the extraction are pinned
  by this vanishing); and the evaluator's audit read
  of the host data reproduces 1267's banked rows at
  **diff 0.0** on D3n, min_margin, s at all three
  points.
- **EC-SOLVE**: at the innermost point, with the
  host's OWN source, Newton from the perturbed start
  (0.01, 0.1, 0.1, 0.1) converged back to the known
  solution (max |c| = 1.25e-43, |F| = 7.1e-38), and
  the audit read of the returned data reproduces the
  banked row at the stated bars. The machinery
  reproduces the known solution before being asked
  for a new one. (Projected charge 300 screens;
  actual residual evaluations 56 — both figures
  banked in `p1281_entry_controls.json`.)

## 4. The pose — per point

All solves converged. Residual histories are banked
per solve in `p1281_solve_<point>.json`; every
Jacobian at a solution has ∞-norm condition ≈ 8.0
(well-conditioned; the 4-unknown section is locally a
point), and the second start found the **same root**
at every point. Freeing the second conformal profile
(c_ψ2 ∈ {−0.01, −0.005, +0.005, +0.01}, re-solving
the 4×4 at each) converged at every point — the
satisfying set near the host is a **family**, at
least one-parameter in the probed direction, at all
three points. The corrections are essentially
(c_ψ, c_x): c_y, c_z vanish to ~1e-24 (the momentum
source is x-only: J_dem = (3.37e-4, ~0, 0) /
(−7.37e-2, ~0, 0) / (1.16e-2, ~0, 0)).

**D3N-MAX — r = 24.20775. THE PASS.** Host: Type-I,
min_margin −0.21520 (DEC), D3n +2.790e-4, s =
0.17467; source ρ_src = −2.315e-5 + 0.19344 (DUST-2
certificate) = 0.19342. Primary root c = (1.714e-5,
2.64e-9, ~0, 0), |F| = 1.4e-33, data distance
**6.86e-5**. Audit of the solved data: **Type-I,
min_margin +0.09368 (DEC-bound; NEC = SEC =
+0.17165), D3n +3.454e-3, s = 0.19342** — the block
scale is the source density itself. The pass is not
a knife-edge: all four family probes pass
(min_margin +0.0881…+0.0990, D3n 2.76e-3…4.28e-3,
distances 0.0148…0.0304, all inside the
neighbourhood), as does the second start (same
root). The DEC margin flips from −0.2152 to +0.0937
— the deepest deficit of the 54 is the one the
constraint solve cures, at the point where the host's
D3n headroom was largest (1271's anti-correlation,
priced there, is the same anatomy read from the
other side).

**INNERMOST — r = 24.17525. FAILS BY TYPE.** Host:
Type-I, min_margin −1.368e-3 (SEC), D3n +6.97e-9
(below F), s = 8.539e-4; source ρ_src = 5.864e-6 +
1.4687e-3 (COMBO-2 certificate). Primary root c =
(1.303e-7, −9.46e-14, ~0, 0), distance 5.2e-7. Audit:
**non-Type-I at all six solved data sets** — D3n =
−4.19e-7 at the primary root, −4.13e-7…−4.24e-7
along the family; s rises to 1.588e-3. The added
density is ~1.7× the host's block scale, and the
(essentially ψ-only) correction that satisfies the
constraints pushes the block across the Type-I
boundary: the flux pair reopens. Not the fingerprint
pattern (which is Type-I with min_margin ≈ −s) — a
type failure, uniform along the probed family.

**MEDIAN-MARGIN — r = 24.18875. FAILS BY TYPE.**
(1267's 54 sorted by min_margin, lower median, index
26.) Host: Type-I, min_margin −0.04649 (SEC), D3n
+7.720e-6, s = 0.02900; source ρ_src = 5.703e-6 +
0.033721 (COMBO-2 certificate). Primary root c =
(2.989e-6, −7.41e-11, ~0, 0), distance 1.2e-5.
Audit: **non-Type-I at all six solved data sets** —
D3n = −2.474e-4 at the primary root, −2.35e-4…
−2.59e-4 along the family; s rises 0.0290 → 0.0459.
Same character as the innermost point: the
discriminant, healthy in the host here, flips
negative under the solve.

## 5. Verdict basis

- **K1p**: at ≥ 1 of the three points the solved
  data's full audit passes with the boost held and
  the data inside the neighbourhood. **Met at
  D3N-MAX, six times over** (primary, second start,
  four family probes; min_margin +0.088…+0.099, D3n
  ≥ 2.76e-3, distances ≤ 0.031 ≤ 0.25).
- **K2**: requires, at all three points, failure to
  reach constraint-satisfying data inside the
  neighbourhood, or only fingerprint-pattern audit
  failures. **Not met**: the solve reaches
  constraint-satisfying data inside the neighbourhood
  at all three points, and at D3N-MAX the audit
  passes; at the other two points the failure is a
  type failure, not the fingerprint pattern.

Hence **K1p POSITIVE**: the constraint posing finds
legal data the carrier search missed, at one of the
three points, and a constraint-solve construction
front may be scoped. The split is itself the
scoping's content: the constraint level obstructs
nothing anywhere; the spatial equations still decide
— at two points against us (the discriminant flips
under the solve), at the deepest-deficit point for
us, with margin to spare.

## 6. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 12,906 | 120,000 |
| refined | 28 | 6,000 |

Charges were levied at the projected bound stated in
each driver before the work it guarded (EC-SOLVE:
300 projected vs 56 actual; pose solves: 700 per
solve × 18 vs 828 actual residual evaluations in
total — every solve's actual count is banked in its
record). Refined: EC-JET 6 (both routes × 3 points),
EC-SOLVE 1, pose re-extractions 3, audits of solved
data 18. The guard read the cumulative file inside
`charge()` on every path and never fired.

- **I-1281-1** (analysis-side, no charges): the
  verdict assembly's first run crashed on `None`
  margins from the non-Type-I audits; a None-guard
  was added and it re-ran on the banked records
  unchanged. No deciding read affected.

## 7. What remains

Decided at scoping depth: the constraint system with
1271's priced source has nearby solutions at all
three sampled points (a family, well-conditioned,
minute corrections), and at the D3n-maximum point the
solved data passes the full pointwise audit along
the whole probed family. **Not decided, and not
charged here:** (i) whether the solve extends across
the band — the pointwise family poses ψ and W as
jets at a point; a front must solve for global
fields on the slice, satisfy the constraints at
every point at once, and pass the audit at every
point, with the two type-failing points' anatomy
(the discriminant flips where the added density is
comparable to a small block scale) as its stated
enemy; (ii) whether a wider profile family
(non-centred profiles, ∇ψ(P) ≠ 0, angular W) reaches
Type-I solved data at the innermost and median
points — the profile restriction is on the plan's
face and those points are not closed by this phase;
(iii) the matter sector's own consistency as a
global sector (∇^aT_ab = 0 for the combined source —
the council's Bianchi point, entry 2483) is not
posed here; 1271's certificates remain a screen's
certificates. A construction front is licensed to be
**scoped** from this record — the D3N-MAX
neighbourhood is its natural starting address — and
nothing stronger. BREP and 982's member remain NOT
FTL-legal at every outcome.

No ledger append by the coordinator; this memo and
`p1281_verdict.json` are the record.
