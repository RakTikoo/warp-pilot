# Phase 1307 — The realisation question for the tiled host, posed at scoping depth

**Verdict: K2.** The solve fails at all 30 posed points. The obstruction is
named: the DEV clause — the stress-matching rows of 1231's algebraic system.
The demanded stress of the tiled host is **not** realisable pointwise by the
banked sector system at scoping depth, at any of the three posed classes.

## The question

1295's tiled host (1267's spin-cancelled smooth host + placement C's 681 HDN
groups) is a metric-side construction: its demanded tensor passes the energy
conditions at every sampled point across the sweep. Phase 1307 asked whether a
real field configuration's *own* stress can be that tensor, posed the way 1231
posed it for 982's member: pointwise field data (11 jets across the ξ-NMC
scalar φ, minimal scalar ψ, χ metric-deformation and σ conformal-wrap sectors —
the exact sectors of the banked system) solving the 6-row algebraic system
(3 DEV stress-matching rows + 3 EOM rows) at each point.

## Entry controls (all passed, before any pose)

- **EC-STACK**: stack equals 1295's banked record.
- **EC-1295**: all 30 posed points' banked census rows re-read through the
  verbatim path (placement C host + `read_rot`) and reproduced on EC_FIELDS at
  **diff 0.0** (30/30).
- **EC-1231**: 1231's system reproduced on its banked control points at
  **diff 0.0** — EC-MP-3's rows and summary (identified z source: phase1011's
  partial field record, from which the field record's covered z set descends),
  EC-MP-2's T_req, and the general-point mirror (`rows_host`, needed because
  the census points sit at (0, r, 0), which cannot be rotated to (r, 0, 0))
  matching `rows_mp` exactly at the control point.
- The host derivs transcription (the deciding route `_tcov_mp_rot` returns no
  derivs, so its front half was transcribed) validated at every posed point
  against the verbatim route: relative difference 0 to 2.1e-49 (bar 1e-20).
  The pose was against the true demanded tensor.

## The point set (stated in the plan before solving)

From 1295's banked rows: class A — the 10 lowest-margin placement-C grid
points at β = 1.0 (margins 0.3505–0.3534); class B — the 10 lowest-margin
census points at β = 0.1363 (0.1803–0.3032); class C — the 10 lowest-margin
saddle radii under C at β = 0.1363, deduped against B (0.3037–0.3169). All at
θ = π/2, ε = 0.04.

## Results

| class | posed | solved | dev_rel at best fit (bar 3e-5) | max EOM/sc (bar 1e-3) | Jacobian cond |
|---|---|---|---|---|---|
| A (β=1.0) | 10 | 0 | 0.332–0.767 | 0.051–0.755 | 1.2e4–2.2e5 |
| B (β=0.1363) | 10 | 0 | 0.327–2.032 | 0.048–1.000 | 1.2e5–3.3e13 |
| C (saddles) | 10 | 0 | 0.343–0.904 | 0.048–0.769 | 2.2e5–1.9e6 |

- **The failing clause is DEV**, four to five orders of magnitude above the
  deciding bar. The dominant unmatched component is T_00 at 17 points, T_11
  at 13. The unconstrained components fail at the same order (T_33 −0.34..−0.16,
  T_02 −0.11..+0.20), so they are not the deciding issue.
- **The EOM rows are not the primary wall**: E_ψ ≤ 0.078 and E_σ ≤ 0.164 at
  every point — near-misses, ~2 orders above bar. E_φ fails outright only
  where the fit switches the φ sector off (ratio 1.0000000 at B r = 24.235,
  where the φ stress is 8.4e-14).
- **The χ sector carries the load and saturates**: its stress peaks at
  0.46–1.03 × λ (the demanded scale); φ, ψ, σ stresses stay orders below.
  Even with the metric-deformation sector working at full demanded scale, the
  demanded diagonal cannot be matched.
- **Every fit stalls at regular data**: max_row falls from 0.99–2.47 to
  0.33–2.03 within 6–18 Gauss-Newton iterations, then three consecutive
  non-improving damped steps end the fit. All best data are regular under the
  plan's test (max|z| 17.6–51.6, no large coefficient on a flat direction) —
  this is not a 1261-style degenerate endpoint, and (one right-edge point
  aside) not a conditioning blow-up.
- The registered second start (host-σ start) never fired: the plan's gate —
  fire only on ≥10× progress — was met nowhere (best improvement ~3×).

## What this does and does not settle

The scoping pose cannot distinguish "no pointwise solution exists for this
sector set" from "the banked Gauss-Newton stalls before reaching one." Both
readings remain live; the residuals, the χ saturation, and the stall anatomy
are the measured facts either way. What is settled: under the registered
protocol — the same code path that realised 982's member — the tiled host's
demanded stress is not realised at any of its 30 hardest sampled points.

**Priced successor**: a solver-strengthened re-pose on the same 30 points
(fresh-Jacobian restarts from the banked stalled z's, a χ-heavy start family,
the σ-start run unconditionally), est. 3,000–6,000 refined. If that stalls at
the same residuals, the next question is structural — whether the four
sectors' pointwise stress maps span the demanded diagonal pattern at all
(~600 refined off the banked Jacobians). A full-census pose is not priced: it
is not warranted until at least one posed point solves. This phase spent
2,502 of its 6,000 refined cap; the headroom does not extend the registered
protocol.

## Incidents

- **I-1307-1**: the plan's first-draft radii were hand-transcribed from
  printed output; three class-B/C radii landed one ulp off the banked keys.
  Caught by EC-1295's key lookup before any pose; the point set was
  regenerated programmatically from the banked rows and verified key-exact.
  No charges resulted.
- **I-1307-2**: EC-1231a's first candidate z (1231's stage-1 engine z) did
  not reproduce EC-MP-3. Diagnosed at a cost of 16 refined (charged as
  EC-1231-diag): the field record's covered z set descends from phase1011's
  partial field record, whose stored z reproduces the banked rows at diff 0.0
  exactly. A jets11 reconstruction from 994's profiles lands 3.9e-17 away on
  one DEV row (one ulp in χ₂) — the control had to be the stored record, not
  a reconstruction. The plan's candidate list was amended on the record with
  the diagnostic outcome.

## Spend

Caps {40 audits / 120,000 screens / 6,000 refined}; spent
{0 / 0 / 2,502} — EC-1231 18, EC-1231-diag 16, EC-1295 30, pose 2,438.
One append-only spend file (`p1307_spend.jsonl`), guard inside every charge
path. Records: plan, entry controls, per-point records (banked as they
completed), this memo, verdict. The ledger was not appended.

## Scope

A scoping pose at sampled points on a test host. A pointwise field-data
solution would not have been a field, a construction, or a member; its
absence here is a statement about this sector system at these points under
this protocol. The joining question, the continuum defence, and every other
audit clause remain untouched. Nothing here used or sought negative energy,
quantum supplies, or any sector outside the live list. BREP and 982's member
remain NOT FTL-legal.
