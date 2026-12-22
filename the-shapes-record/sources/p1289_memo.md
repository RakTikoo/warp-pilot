# Phase 1289 — Door 2, second form: Rakshit's box bubble (scoping)

**Verdict: BETWEEN BARS.** The route validates, and no point
passes — but the faces do **not** fail the way 1287's prior
said they would. The flux pair is absent on the flat faces;
they fail quietly, on hairlines and dust. The edges fail
exactly as 1280's profile corners did: pure flux, the worst
points on the grid. K1p does not fire (0 passes); K2 does not
fire on its letter (its edge limb fires in full, its face
limb fails). Door 2 does not close in both forms on this
phase's bars, and the box's anatomy is the banked answer to
the proposal.

## The route

`_tcov_mp_box` (phase1289/work/p1289_lib.py): 1287's
assembly (itself a verbatim transcription of
p987_lib._tcov_mp987 — metric + jets → Christoffel → Ricci
→ Einstein → Tcov = G/(8π)) with the radial coordinate
split in two. The **profile coordinate** ξ carries the
carriers and the u-algebra (u = 2m(ξ)/ξ, B = 1/(1−u),
ψ = B − 1) exactly as the lineage's r. The **chain-rule
layer** is parameterised by the wall geometry at the read
point: the unit normal n = ∇w (w the signed distance to
the box wall), a projector Q, and 1/R_ls, with level-set
Hessian H = (Q − nnᵀ)/R_ls: ∂f = f′ n_a, ∂²f = f″ n_a n_b
+ f′ H_ab, ∂n = H, ∂T/∂²T by 1287's recursion with
PROJ → Q and 1/r → 1/R_ls. A face is the exact flat limit
1/R_ls = 0.

The ansatz is the lineage's with ξ = 24.205 + w:
ĝ_tt = −e^{2a(ξ)}, ĝ_tx = −βS(ξ), ĝ_ij = δ_ij + ψ(ξ) n_i n_j,
g = e^{2σ(ξ)}ĝ (σ ≡ 0 in the host). The box: half-extents
(12, 12, 12), edge radii ρ_e ∈ {0.0075, 0.075} (the wall's
own tanh thickness, and ten times gentler). All reads sit
at w = 0, so ξ = 24.205 = R at every point — the carriers
take the spherical/cylindrical wall-centre values and jets:
matched inputs by construction. Hosts: 1253's all-carrier
host verbatim (primary) and 1252's shift-only host at two
control points. Audit post-processing is the lineage's own;
the frame is (Eulerian, n̂, x̂-projected, azimuthal) and the
block the (t, leg1, leg2) corner, as in 1287. Analytic
jets, dps 50.

## Entry controls

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0 — matches 1252/1253.
- **EC-ROUTE(a) — PASS at diff exactly 0.0** (bar 1e-25):
  the sph configuration reproduces the lineage
  _tcov_mp987 at all four matched points, audit diffs
  exactly 0.0.
- **EC-ROUTE(c) — PASS at diff exactly 0.0**: the cyl
  configuration reproduces 1287's _tcov_mp_radial cyl
  mode at both points — the (Q, R_ls) parameterisation is
  1287's route.
- **EC-ROUTE(d) — the planar limit, exhibited exactly;
  one clause failed on its letter (I-1289-2).** At fixed
  ξ = 24.205 the cyl configuration with R_ls = 10³/10⁴/10⁵
  differs from the face read by 1.9166e-05 / 1.9166e-06 /
  1.9166e-07 — one constant C = 1.9166e-2 at all three
  radii, ratios exactly 10.0 per decade: the limit is the
  face read identically. The bar's ≤ 1e-7 clause at 10⁵
  missed by 1.92× because the plan's estimated constant
  (C ~ 5e-4, scaled from the cyl−sph diagonal difference)
  understated the true one ~40×. Diagnosed from the
  banked rows; the bar was not amended.
- **EC-ROUTE(b) — FD agreement at all six points; one
  clause failed on its letter (I-1289-1).** Against an
  independent FD Einstein tensor on the explicit
  rounded-box SDF metric (no chain-rule helpers): max abs
  diffs 6.05e-16 (side face), 3.05e-20 (front face),
  1.27e-11 / 1.28e-11 (ρ_e = 0.075 edges), 1.26e-09 (both
  ρ_e = 0.0075 edges) — all far inside the 1e-6 bar. The
  top-3 sign clause failed at the front face on the
  third-largest entry, (1,1) = 4.64e-53: an exact symmetry
  zero read at mp roundoff, against an FD −6.73e-42. The
  sign of a zero entry is not a property of either route.
  Diagnosed in p1289_ec_diag.json; the bar was not
  amended.

The route's validation rests on (a) + (c) bit-exact and
(b)'s agreement, with (d)'s limit exact — the I-1287-1
pattern: a decisively diagnosed bar-specification failure
does not void a route whose underlying agreements sit
orders inside the bars' intent.

## The reads (19: 7 points × 2 betas, 2 controls, 3 replicates)

**Passes: 0/19.** Replicate spreads exactly 0.0 on
(D3n, s, im/s) at all three replicates.

### Faces — the flux pair is absent

Both channels that generate the pair in the earlier forms
are off at the read surface: S″(ξ) = 0 exactly at ξ = R
(1280's correction — the band's flux dominance was
second-jet-carried; 1287's wall centre was its one
flux-quiet point), and H = 0 on a face, so the curvature
coupling f′·H is identically zero. What remains is each
face's own normal-only Einstein tensor:

- **Front / back faces** (normal ∥ motion), β = 1.0:
  **Type-I**, im/s = 0.0000. The demanded tensor is a
  single tangential pressure p = −1.81e-05 with
  ρ = 0 to 1e-53 (block diag (0, 0, −s), s = 1.81e-05).
  It fails NEC/WEC/DEC by exactly s and SEC by exactly
  2s (min margin −3.63e-05, margin/s = −2.0), and
  D3n = 2.1e-105 — the block is exactly degenerate, so
  the D leg fails by degeneracy, not by a small negative.
  β = 0.1363 is the same at s = 2.95e-05.
- **Side face** (normal ⊥ motion), β = 1.0: the
  wall-centre character — a nearly isotropic block
  (diag 0.0374 / 0.0374 / 0.0373, s = 0.0374), flux02 =
  0.00145, non-Type-I by a 1.3% complex pair
  (im/s = 0.0129), D3n = −1.86e-11 dust. At β = 0.1363 it
  is Type-I with min margin −2.75e-03 (DEC-bound,
  margin/s = −3.95) and D3n = +1.5e-17 dust < F. The
  shift-only control reads the same character
  (s = 0.0371, D3n = −3.3e-12): the side face is
  shift-carried, as on the sphere.

### Edges — 1280's corners, entry for entry

The edges re-form the flux pair through the one channel
the faces lack: n rotates around the edge (H azimuthal =
1/ρ_e), coupling the carriers' first jets (S′(R) =
−1.9326 among them) into the t–motion flux slot.

- All four edge points, both betas: **non-Type-I,
  im/s 0.988–1.000, D3n < 0**.
- At β = 1.0, ρ_e = 0.0075: s = 3.633 (long) / 3.637
  (tran), the flux entry **equal to the whole block
  scale**, D3n = −52.8 / −52.9 — the largest scales of
  the reads, the worst points, exactly as 1280's worst
  corner (flux02 = s = 30.245).
- The scale law is clean: **s·ρ_e = 0.02725–0.02735**
  across both radii and both orientations — s ∝ 1/ρ_e to
  0.4%. The gentler edge (ρ_e = 0.075) is ten times
  quieter and identical in character (im/s 0.995–0.999,
  D3n −0.53). The shift-only control at the sharp
  longitudinal edge is the same character, larger
  (s = 5.127, D3n = −105.1).

## Reading

1287's verdict banked the prior for this phase: a box
face is locally flat, its trace sector shrinks further,
"but the binding object on the faces is the same
shift-gradient flux pair, which curvature counting does
not touch", so the faces should fail as the cylinder's
wall points fail. **The measurement refutes the
mechanism.** Sph → cyl left the flux untouched not
because curvature counting is irrelevant to it, but
because the cylinder preserved both of the pair's actual
carriers: the S″ profile in ρ, and the rotation of n
around the axis. The flat face at the wall's centre
surface removes both, and the flux is gone with them —
the faces' failures are hairlines (3.6e-05) and dust, five
orders below the spherical band's O(1) violence. What
survives of the prior is its edges clause, and even that
for a different reason than stated: the edges are the
worst points not because corners concentrate a profile's
second jet (1280's mechanism) but because the edge's
rotating n couples the first jets into the flux slot —
with a clean 1/ρ_e scale law.

The honest limits of the face result, stated on its face:
the faces were read only at **w = 0, the wall's centre
surface**, the one surface where S″ vanishes. A real box
wall has thickness, and at |w| ~ 0.88·w_tanh the second
jet peaks; by the 1287 wall-band anatomy the flux pair is
expected to re-form on the faces there. The quiet faces
are a statement about the wall's mid-surface, not its
volume — and the front/back faces fail even there, on two
legs. No pass exists anywhere in this form.

**Spend: {0 audits / 1,400 screens / 42 refined}** vs
caps {40 / 120,000 / 6,000} (projection {0 / 1,200 / 41};
the overage is the I-1289-1 diagnosis, charged on the
spend file's face).

Not posed: the box's vertices (spherical patches of
radius ρ_e), face reads at w ≠ 0, finite-length / global
consistency, other carrier sets. No successor is charged
by this phase. BREP and 982's member remain NOT
FTL-legal at every outcome.
