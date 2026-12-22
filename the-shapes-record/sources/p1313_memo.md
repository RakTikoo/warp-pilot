# Phase 1313 — The disc's realisation screen: memo

**Verdict: K2.** The disc's written stress is NOT realisable by 1231's
banked sector system at any of its six hardest written points, under the
registered protocol. The disc shares the tiled host's disease at scoping
depth (1307: DEV clause, 0/30 on the sphere's tiled host). The failing
clause is DEV — the stress-matching rows — at five points, and DEV with
the φ EOM row essentially tied at the sixth. Every best endpoint is
REGULAR: no solution was lost to the regularity bar, and no failure is a
1261-style degenerate endpoint. The disc line's standing is repriced on
this record: its written configurations are audit objects, not field
objects, unless a structural re-pose (1312's question on the tiled host)
reopens the question for both.

## Entry controls (all passed before the pose)

- **EC-STACK**: interpreter/library versions equal 1295's banked record.
- **EC-1231**: 1231's system reproduced on its banked control points at
  diff 0.0 — EC-MP-3's rows and summary at r = 2.55 with the identified
  z source (phase1011's partial field record z; the stage-1 engine z and
  the post-3b field-record z run as near-miss / negative controls and do
  NOT match), EC-MP-2's T_req vs `that_mp987` at diff 0.0, and the
  general-point generalisation (frame tensors, `rows_host`, `rows_full`
  vs `rows_mp`) at diff 0.0.
- **EC-AIMS**: all six posed points' banked aim rows re-read through
  their own phases' verbatim audit path (`audit_cfg` on each phase's own
  `written_host` builder at its own configuration) and reproduced at
  diff 0.0 on every comparable field (1298 k=1 and k=16, 1302 k=4, 1309
  k=1, 1300 k=1, 1303 k=4).

## The point set (stated in p1313_plan.json before solving)

All β = 1.0, posed in each configuration's own local frame
(pt = ξ·n, r = ξ — the spherical lineage pose's analogue), solving
1231's 6-row algebraic system (3 DEV stress rows + 3 EOM rows, 11 jets:
φ ξ-NMC scalar, ψ minimal scalar, χ deformation, σ conformal wrap) with
`fit_radius` verbatim at dps 40 and the deciding read at dps 50. Bars:
dev_rel ≤ 3e-5 AND max EOM/sc ≤ 1e-3 (deciding); 3e-6 / 1e-4
(acceptance, reported). The derivs transcription of the chain route's
front half (`derivs_box_mp`) validated against the verbatim
`_tcov_mp_box` at the covariant level at every point: rel diff
0.0 – 1.2e-48 (bar 1e-20).

| point | source | banked margin / D3n / s | dev_rel | max EOM (row) | × dev bar | cond | verdict |
|---|---|---|---|---|---|---|---|
| side_k1 | 1298 aim, k=1 | +6.07 / +3.23 / 11.7 | 8.48e-01 | 4.21e-01 (E_φ) | 28,256× | 5.3e5 | not solved |
| side_k16 | 1298 aim, k=16 | +122.79 / +710.72 / 187.1 | 6.52e-02 | 1.28e-02 (E_φ) | 2,174× | 1.6e6 | not solved |
| rim_k4 | 1302 aim, k=4 | +24.19 / +50.98 / 46.6 | 1.29e+00 | 1.00e+00 (E_φ) | 42,890× | 3.7e6 | not solved |
| face_k1 | 1309 aim, k=1 | +7.67 / +2.77 / 11.7 | 1.27e-01 | 1.32e-01 (E_φ) | 4,229× | 2.0e6 | not solved |
| chain_k1 | 1300 interior, k=1 | +14.68 / +11.79 / 23.4 | 7.56e-01 | 4.26e-01 (E_φ) | 25,214× | 1.0e6 | not solved |
| census_k4 | 1303 min-margin pass, k=4 | +3.48 / +45.48 / 92.6 | 1.36e+00 | 1.00e+00 (E_φ) | 45,473× | 2.9e4 | not solved |

## Anatomy

- **DEV carries the failure**, as on the tiled host (1307 dev_rel
  0.327–2.032 over 30 points; here 0.065–1.364 over 6). The disc's
  closest point, side_k16, sits ~5× closer than the host's closest and
  still 2,174× above the bar. The full-tensor residual's maximum is on
  a DEV component at every point (the unconstrained components T_33,
  T_02 also carry residuals up to 0.55 — the mismatch is not confined
  to the unobserved directions).
- **Sector loads at the best z**: the minimal scalar ψ contributes
  ~nothing anywhere (iu max ≤ 1e-4 against λ ≥ 11.7). The χ sector
  carries the largest single load at the two rim/side high-dose points
  (χ iu max 135 vs λ 187 at side_k16; 48.9 vs 92.6 at census_k4) — the
  same χ-saturation pattern 1307 measured on the host — with φ next
  (43.2 at side_k16; 12.4 vs λ 23.4 at chain_k1). σ is material only at
  the rim points (9.0 and 19.3).
- **Regularity**: all six best endpoints are regular (max|z| 5.6–898,
  bar 1e3; no large jet on a flat Jacobian column). rim_k4's endpoint
  is the extreme one (φ0 ≈ 898, χ ≈ 577) and still regular.
- **Conditioning**: Jacobian condition numbers 2.9e4–3.7e6; JJᵀ minimum
  eigenvalues down to 3.5e-12 (rim_k4) — ill-conditioned but not
  singular at the reported endpoints.
- **Starts**: start 1 (nearest 1231 member-knot z) ran at all six
  points. Start 2 (written-σ start) ran only where the registered
  ≥10×-progress gate allowed (side_k16, face_k1) and ended worse than
  start 1 both times. As in 1307, this screen does not separate
  solver-stall from no-solution; that separation is 1312's structural
  question on the host, and would be the successor question here.
- **Frame check**: the system's adapted frame and the disc's true frame
  agree on the DEV components to 6.2e-07 – 1.02e-05 (λ-normalised,
  computed 1307's way; `p1313_frame_delta.json`) — the same order as
  1307's 1.35e-06 on the sphere. The demanded tensor posed in the
  system's frame is the disc's audited tensor; the failure is not a
  frame artefact. (The frame_delta_dev field inside the banked points
  records was computed against the banked rows' rho/block/diag fields
  under a wrong component mapping and read ~1.0; it is superseded by
  the addendum — see the verdict's incidents. The pose never used the
  banked rows.)

## Spend

727 refined of the 6,000 cap (ECs 17, pose 674, frame-delta diagnostic
36); 0 audits of 40; 0 screens of 120,000. One append-only spend file,
`p1313_spend.jsonl`, this phase's own, guard read inside the loop on
every charge path.

## Incidents

1. The first pose-run attempt crashed before any point was posed or
   charged: `disc_context` called `that_mp` without its `pt` argument.
   Fixed in `p1313_lib`; the rerun completed all six points. No spend
   lost or double-charged.
2. The frame-delta field-mapping artefact described above; corrected
   by a charged diagnostic (36 refined) and banked as an addendum.

## Scope (binding)

An eliminative screen at scoping depth, at sampled points, on a test
host. The failure is a statement about 1231's sector system at these
points under this protocol. The joining question, the continuum
defence, and every other audit clause are untouched. Nothing here uses
or seeks negative energy, quantum supplies, or any sector outside the
live list. BREP and 982's member remain NOT FTL-legal.

## What remains

- Nothing in this phase: the pose is complete (6/6 points banked), the
  verdict is drawn against the registered bars.
- The successor the registration names under K1p (a fuller disc pose)
  is NOT priced — the K2 branch governs. If 1312's structural re-pose
  reopens the solver-vs-structure question for the tiled host, the same
  question reopens for the disc on this record; if it does not, the
  disc's censuses (1301/1306/1311) continue to price an audit object.
- Records: `p1313_plan.json`, `p1313_entry_controls.json`,
  `p1313_points.jsonl`, `p1313_frame_delta.json`,
  `p1313_spend.jsonl`, `p1313_verdict.json`, this memo. The ledger is
  not appended by this phase.
