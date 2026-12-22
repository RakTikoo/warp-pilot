# Phase 1287 — Door 2, first form: the cylindrical wall (scoping)

**Verdict: K2 FAIL.** The route validates, and the cylindrical
wall's points reproduce the spherical wall's character —
non-Type-I, flux-dominated, D3n negative everywhere. The
cylinder is the same fingerprint in a new symmetry, measured
entry-by-entry. Door 2's first form closes at scoping depth.

## The route

`_tcov_mp_radial` (phase1287/work/p1287_lib.py): a
transcription of p987_lib._tcov_mp987's assembly — metric and
jets → Christoffel → Ricci → Einstein → Tcov = G/(8π) — with
only the radial chain-rule layer generalised over a symmetry
flag. Spherical mode: direction n = pt/r, projector δ (the
lineage form). Cylindrical mode: direction
m = (0, y/ρ, z/ρ), ρ the cylindrical radius about the x-axis
(the direction of motion), projector P = diag(0,1,1):

- ∂f = f′ m_a (so ∂_x f ≡ 0),
- ∂²f = f′′ m_a m_b + (f′/ρ)(P_ab − m_a m_b),
- ∂_a m_i = (P_ai − m_a m_i)/ρ, T = m mᵀ and its derivatives
  by the spherical recursion with δ → P,
- u = 2m(ρ)/ρ, B = 1/(1−u), ψ = B − 1, as in the lineage.

The ansatz is the lineage's with ρ for r:
ĝ_tt = −e^{2a(ρ)}, ĝ_tx = −βS(ρ), ĝ_ij = δ_ij + ψ m_i m_j,
g = e^{2σ(ρ)}ĝ. Audit post-processing is the lineage's own,
imported verbatim (p993 _frame_mp_true / spectrum_mp, p906
margins, p944 block_of_mp / cubic_disc_mp), with the frame
(Eulerian, ρ̂, x̂, φ̂) — the block is the (t, radial, axial)
corner, the same leg layout as the spherical θ = π/2 reads.
Hosts: 1253's all-carrier host verbatim and 1252's shift-only
host verbatim, read as functions of ρ. Analytic jets, dps 50.

The geometric difference, stated before reading: at a matched
equatorial wall point the two symmetries' first jets coincide,
and the second jets differ in exactly one slot per carrier —
∂²f/∂x² = f′/r on the sphere vs 0 on the cylinder — with the
azimuthal slot carrying (f′/ρ) once instead of twice. One
principal curvature's worth of (f′/ρ) trace terms is removed.

## Entry controls

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — matches 1252/1253's record.
- **EC-ROUTE(a) — PASS at diff 0.0** (bar 1e-25): sph mode
  reproduces the lineage _tcov_mp987 on 1253's host at all
  four matched points (β ∈ {1.0, 0.1363}, θ ∈ {π/2, π/3})
  with max abs Tcov diff exactly 0.0 and audit diffs exactly
  0.0.
- **EC-ROUTE(b) — PASS at FD strength** (bar 1e-6): cyl mode
  vs an independent finite-difference Einstein tensor
  (explicit metric in (x,y,z), no chain-rule helpers, 5-point
  stencils, h = 2e-6): max abs diff 2.29e-15 at ρ = 24.20025
  and 6.05e-16 at ρ = 24.205; top-3 entry signs agree.
- **EC-SYM — FAILED on its registered letter; diagnosed and
  closed as incident I-1287-1.** The float64-specified
  replicate points (several (x, φ) at fixed ρ) spread by up
  to 1.7e-12 against the 1e-20 bar. The bar was not amended.
  The decisive diagnosis (p1287_ecsym_diag.json): with the
  points rebuilt in mp exactly, the replicate spread is
  **exactly 0.0** on D3n, s and flux02 at both radii — the
  route is exactly symmetry-invariant, and the 1.7e-12 was
  the float64 representation of the input points (ρ
  perturbed ~1e-15 against block radial slopes ~1e2–1e3).
  The deciding points are specified exactly as the lineage
  specifies its own (float64 → mpf), and the diagnosed noise
  sits ≥ 8 orders below the smallest deciding scale in the
  reads, so no classification can move. The route's
  validation rests on EC-ROUTE(a)+(b), the registration's
  EC-ROUTE, both passed before any deciding read.

## The reads (36 main points + 8 replicates)

Nine radii spanning the wall band [24.17525, 24.23475]
(including 1252's anatomy radius 24.20025 and the wall centre
R = 24.205, which the spherical half-step grid never read),
both hosts, β = 1.0 and the β = 0.1363 control, at (x, φ) =
(0, 0); replicates at two radii × four (x, φ).

- **Passes: 0/36. Type-I: 0/36. D3n negative: 36/36.**
- Flux-dominated at 34/36: im_over_scale 0.9992–1.0000;
  cure ratio ≤ 0.0418 at β = 1.0 (spherical banked ≤ 0.0410).
- At the anatomy point (ρ = 24.20025, β = 1.0, all-carrier):
  cyl flux02 = 2.7929855 vs sph 2.7929849; diag (0.017604,
  0.017557, −0.161847) vs sph (0.017584, 0.017540,
  −0.161847); D3n −31.1708 both. Shift-only: D3n and s agree
  with 1252's banked rows to ≤ 2.8e-11 absolute at every
  shared radius.
- The cyl−sph difference across all eight shared radii is
  confined to the trace sector: diag[0] +2.0e-5, diag[1]
  +1.7e-5 (constant across radii and betas), diag[2]
  ≤ 3.4e-8, flux ≤ 8.2e-7. That is the removed principal
  curvature's whole effect.
- The wall centre ρ = R (S′(R) = 0 exactly): the flux
  collapses (0.0026) and the block goes nearly isotropic —
  and the point is still non-Type-I (im/s = 0.0229) with
  D3n = −5.9e-10. No pass even at the wall's quiet centre.

## Reading

The flux pair is carried by the shift's radial jets, which
are identical in the two symmetries; removing a principal
curvature changes only the (f′/ρ) trace terms, at the 1e-5
level on diagonals that sit at 0.017 against a flux of 2.79.
Groq's council claim (entry 2494) — that a cylindrical wall
is forced into the same form — is borne out **as a
measurement for this ansatz**, with the mechanism visible;
it is not borne out by his asserted derivation, which
remains underived. The fingerprint is not a
spherical-symmetry artefact.

**For the literal box bubble** (Door 2's second form, entry
2497, queued under Rakshit's name): a box face is locally
flat — both principal curvatures zero — so its trace sector
shrinks further, but the binding object on the faces is the
same shift-gradient flux pair measured here, which curvature
counting does not touch; and 1280's box-profile read already
showed the corners are that form's worst points. A box
scoping should expect its faces to fail as these wall points
fail, and spend its budget on the edges.

Not posed: end caps / finite length (a capped cylinder's
caps are spherical-sector walls, whose character is banked),
toroidal walls, global consistency. The cylinder is
unbounded; no pass here would have been a bubble. No
successor is charged by this phase.

**Spend: {0 audits / 200 screens / 58 refined}** vs caps
{40 / 120,000 / 6,000} (52 projected + 6 for the I-1287-1
diagnosis, charged on the spend file's face).

BREP and 982's member remain NOT FTL-legal at every outcome.
