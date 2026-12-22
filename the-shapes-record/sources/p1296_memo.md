# Phase 1296 — the orientation law: which geometries keep the flux pair off?

**Verdict: K1p.** The parent's registered prediction holds at every
point read. On a flat face the t–tangential flux at the profile bend's
peak is

> **flux02(χ) = c · S″(ξ) · sin χ,  c = −0.014095 ± 0.000002,**

with χ the angle between the wall normal and the motion: exactly zero
at χ = 0 at every depth read, strictly monotone in χ at both peak
signs, and the implied coefficient constant to 0.005% across
χ ∈ {30°, 60°, 90°} (the strength stated in the plan before running
allowed 2%). The disc census: flattening the box (12,12,12) → (4,12,12)
raises the flux-free share of the wall from 33.3% to 60.0%, but 39.9%
of the disc's wall is still transverse side face carrying the full law
at the peaks, and the rim is not cheaper — the disc carries 1.40× the
box's edge length per unit wall area, and its longitudinal rim edges
are the worst reads of the phase. Scoping reads on stated geometries
at sampled strength; a quiet face is not a legal shape. BREP and 982's
member remain NOT FTL-legal.

## Entry controls (all pass)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1289**: all 19 rows of `p1289_reads.json` reproduced through
  `p1289_lib.audit_box`, max abs diff **0.0**.
- **EC-1292**: all 34 rows of `p1292_reads.json` reproduced through
  `p1292_lib.audit_face_w` with 1292's exact w strings, max abs diff
  **0.0** (named rows: front w = 0; side u = +0.6584789484624083).

## The route (as stated in p1296_plan.json before running)

1289's `_tcov_mp_box` used verbatim with the chain-rule geometry given
directly. An oblique flat face is (ξ = R + w, n(χ) exact, inv_Rls = 0):
w(p) = n·(p − p_wall) is linear in p, so the level-set Hessian is
identically zero and the projector Q drops out — the face family is
the w-ladder of 1292 with the normal rotated. Rim edges at signed
offset w use inv_Rls = 1/(ρ_e + w), the form 1289's lib header states
for edges. Independent validation, no chain-rule helpers anywhere: an
explicit finite-difference Einstein tensor (1289's 5-point stencils,
h = 2e-6) on the metric as a function of position — the oblique plane
(ξ(p) = ξ0 + n·p) at χ = 60°, and the disc's own rounded-box SDF at
its front face centre and an edge midpoint. All four FD points pass
the stated 1e-6 bar by ≥ 5 orders: max abs diffs 2.6e-16 and 2.2e-15
(plane), 3.1e-20 (disc face), 1.3e-11 (disc edge).

## Pose A — the angle table (β = 1.0, all-carrier host)

| χ | w | flux02 | im/s | s | Type-I | min margin | D3n |
|---|---|---|---|---|---|---|---|
| 0° | −peak | **0.0** | 0.0 | 1.751e-05 | yes | −3.50e-05 (SEC) | 7.3e-107 |
| 0° | 0 | **0.0** | 0.0 | 1.814e-05 | yes | −3.63e-05 (SEC) | 2.1e-105 |
| 0° | +peak | **0.0** | 0.0 | 2.650e-05 | yes | −5.30e-05 (SEC) | 3.1e-106 |
| 30° | −peak | +1.397938 | 0.99991 | 1.398 | no | — | −7.81 |
| 30° | 0 | +4.331e-04 | 0.0154 | 9.351e-03 | no | — | −3.4e-12 |
| 30° | +peak | −1.398192 | 0.99997 | 1.398 | no | — | −7.82 |
| 60° | −peak | +2.421214 | 0.99974 | 2.421 | no | — | −23.42 |
| 60° | 0 | +1.084e-03 | 0.0129 | 2.805e-02 | no | — | −1.1e-11 |
| 60° | +peak | −2.421653 | 0.99992 | 2.422 | no | — | −23.46 |
| 90° | −peak | +2.795727 | 0.99965 | 2.796 | no | — | −31.23 |
| 90° | 0 | +1.445e-03 | 0.0129 | 3.740e-02 | no | — | −1.9e-11 |
| 90° | +peak | −2.796235 | 0.99989 | 2.796 | no | — | −31.27 |

- **χ = 0**: flux02 = 0.0 *exactly* at all three depths — the
  registered prediction. The rows cross-check against 1292's front
  column at diff 0.0 on every deciding field (one dust note below).
  The face still fails overall, by the same single tangential-tension
  hairline as 1292's column (min margin −3.5e-05…−5.3e-05, SEC-bound):
  flux-free is not pass.
- **The law**: implied c(χ) = flux02/(S″·sin χ) at the +peak:
  −0.0140974 (30°), −0.0140969 (60°), −0.0140966 (90°); at the −peak:
  −0.0140948, −0.0140943, −0.0140941. Max deviation from c(90°):
  0.005%. Measured peak fluxes vs the plan's pre-registered
  predictions: −1.39819 vs −1.39812 (30°), −2.42165 vs −2.42190 (60°).
  The χ = 90° rows reproduce 1292's side-face rows at diff 0.0
  (cross-checks in `p1296_pose_a.json`).
- **The w = 0 oblique rows** carry a small residual flux
  (4.3e-04 → 1.4e-03, growing with χ) that is *not* the S″ carrier —
  S″(R) = 0 exactly at w = 0; it is the same residual class as 1292's
  side-face mid-surface row. No prediction was registered for these
  rows; reported as measured. Consequence: an oblique face is not
  flux-free even at its mid-surface — only the exactly-parallel face
  is flux-free anywhere, and only the exactly-transverse face is
  quiet at its mid-surface up to this residual.

## Pose B — the disc (4, 12, 12) vs the box (12, 12, 12)

The chain-rule route is local, so the disc's face-centre and
rim-midpoint reads are 1289/1292's local configurations, cited from
the EC reproductions (and the two edge configurations re-derived
through this phase's `audit_cfg` at diff 0.0). New reads: the rim
edges at the S″ peaks, and the FD points above.

**Area census** (analytic decomposition, ρ_e = 0.0075):

| wall part | disc share | box share | state |
|---|---|---|---|
| front/back faces | **59.95%** | 33.30% | flux-free at every depth; hairline only |
| side faces | 39.92% | 66.60% | quiet only at w = 0; flux02 = c·S″ at peaks |
| edges | 0.14% | 0.10% | s·ρ_e = 0.0273 at w = 0; see peak reads |
| corners | ~0% | ~0% | unposed (1289 convention) |

Edge length per unit wall area: disc **0.11662** vs box 0.08331 —
the disc has **1.40×** the rim per wall. (At ρ_e = 0.075 the disc's
edge share rises to 1.37% of the wall.)

**Rim edges at the S″ peaks** (new reads; all non-Type-I, im/s ≈ 1):

| edge | ρ_e | flux02 (+peak) | flux02 (−peak) | note |
|---|---|---|---|---|
| edge_tran | 0.0075 | −1.97718 | +1.97737 | = c·S″·sin45° at both radii |
| edge_tran | 0.075 | −1.97729 | +1.97696 | radius-independent |
| edge_long | 0.075 | −2.56902 | +3.05482 | curvature carrier adds |
| edge_long | 0.0075 | −1.33598 | **+9.88253** | R_ls = 0.00256 at −peak; D3n −390 |

The transverse edge midpoint obeys the angle law with its local
normal (transverse component sin 45°): flux02 ≈ 1.977 = 2.796·(√2/2)
at both radii and both signs — the law extends to the rim. The
longitudinal edge does not: its bend plane contains the motion, the
1/R_ls carrier superposes on the S″ term, and on the inner side of
the bend (R_ls = ρ_e − w_peak = 0.00256 at the sharp radius) the two
add to flux02 = +9.88, 3.5× the flat side face's worst — the worst
read of the phase. At w = 0 the rim costs what 1289 measured
(s·ρ_e = 0.02725–0.02735, sharp edges s = 3.63).

**What the disc buys and what it does not.** It buys wall share: three
fifths of the disc's wall is in the flux-free orientation, against one
third for the box. It does not buy a legal shape: two fifths of its
wall is transverse face under the full peak law, its rim is longer
per wall than the box's, and its longitudinal rim edges at the sharp
radius are worse than anything on the box's faces. Orientation
decides the flux; no closed shape in this family is all front face.

## Bars

- **K1p conditions, all met**: flux02 exactly 0.0 at χ = 0 at every
  depth read (w = 0, ±peak); |flux02| strictly monotone in χ at both
  peaks (0 → 1.398 → 2.422 → 2.796); χ = 90° reproduces 1292's law at
  diff 0.0 with the implied c constant to 0.005% (stated bar 2%).
- K2's triggers (flux at χ = 0; no monotone dependence) are both
  absent.

## Incidents

1. Pose B's first run died on a comparison-helper bug (nested-list
   subtraction) after its first cross-check evaluation had run but
   before banking; the helper was fixed and the run repeated, so that
   one read is charged twice in the spend file. Final spend
   {0 audits / 800 screens / 80 refined} vs the plan's projection
   {0 / 800 / 79} and caps {40 / 120,000 / 6,000}. No result affected:
   both cross-checks reproduce 1289's rows at diff 0.0.
2. Dust note: the χ = 0, +peak row vs 1292's front +peak row — every
   deciding field agrees at 0.0; the worst field overall is flux01 at
   2.7e-53 (mp roundoff in a slot that vanishes analytically; the ξ
   string here is formed as nstr(R + w) against 1292's R + nstr(w)).
   The K1p bar reads flux02, which is exactly 0.0 in both.

## Files

- `p1296_registration.md`, `p1296_plan.json` (route, charge table and
  the stated strength, written before running),
  `p1296_entry_controls.json`, `p1296_pose_a.json`,
  `p1296_pose_b.json`, `p1296_reads.json`, `p1296_verdict.json`,
  `p1296_spend.jsonl`; drivers in `phase1296/work/`.
