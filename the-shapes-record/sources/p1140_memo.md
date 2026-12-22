# Phase 1140 — Route (C) scoping: the TD margin-variation certificate for the pose

**Verdict: C2** — the kill-test fails direction 1 as registered, and the
anatomy inverts the expected meaning: the certificate did not false-break the
clean flight; it true-broke it. The TD certificate is a real instrument — the
m leg certifies and convicts at certificate strength — and its first
application downgrades 1129's carried record: the flight at
T = 212.8425681004271 is grid-clean and certificate-dirty on its last
interval. The D leg, in TD form, is a refusal instrument at every measured
cell size, not a certifier. Spend: 5 audits / 263 screens / 806 refined
against caps 20 / 6,000 / 900.

## 1. The scoped TD form (against 986/987's steady-state form)

The steady-state certificate (986, sound route 987) certifies the field
F(r, θ) at fixed β: a cell sampled 3×3, variation bound
B = max(SAFETY=2 × Taylor sum of measured derivative bounds, secant floor),
derivative bounds from mp central differences at h and h/2 with the
Richardson allowance 2|D_h − D_{h/2}|, cross term ×2-inflated; a leg whose
field is undefined on the stencil (non-Type-I on the m leg, vacuum on the D
leg) refuses. It certifies iff sampled − B > 0 on both legs
(F_m = min EC margin, F_D = D3n, the normalised cubic discriminant of the
adapted-frame stress block).

The TD form registered here is the same form over F(t, r, θ) on a flight's
own PoseSurface: cells 3×3×3, stencil ±h, ±h/2 per axis (h = Δ/4) plus the
three cross-pair diagonals, SAFETY = 2 unchanged, per-axis secant floors,
the same undefined-leg refusal rules. The margin leg replicates
`p1018_lib.adjudicate_event` verbatim (β_aud = 1.0, dps 30); the D3n leg is
new code (the TD auditor never exposed D3n at mp): That_true built in mp via
a transcription of `frame_true`, then the lineage's own
`block_of_mp` / `cubic_disc_mp` post-processing.

Entry controls, all reproduced at diff 0.0 before any deciding read:
EC-1140-RETRO (three banked 987 cells — one certified band_left β=1.0, one
refused thin_sec β=1.0, one certified doorway β=0.1363 — through 986's
`cell_certificate` with the replicated `point_mp987`; 66 refined);
EC-1140-KILLREPLAY (1131's u=0.4 kills at dirs 13/0/19 through the original
`adjudicate_event`); EC-1140-SLICE (1129's u=0.8943375672974064 slice
through TD1129's own objects). The D3n extension validated: V1 margins vs
`adjudicate_event` diff 0.0 at four flight points on both flights; V2 D3n vs
the f64 route (agreement 4.3e-27 / 4.4e-29); V3 frozen-jets cross-check vs
the steady route — at the band radii (24.3906185899, 24.4656185899) and at
2.5906185899 the routes agree at 1e-20–1e-21 on margins and 1e-26–1e-34 on
D3n; at the write-node radius 12.500973929 they disagree at 4.3e-11
(registered bar 1e-18 — missed there; a near-kink route-disagreement floor,
nine orders below band margin scales, filed as a scope note).
EC-1140-AX: axisymmetry at a flight point confirmed at f64 (all legs ≤
3.1e-15 relative) and at mp on margins (diff 0.0); the mp D3n pair differs
at 2.2e-16, the f64 point-specification noise floor (registered bar 1e-18 —
missed at that floor; the symmetry itself is not in doubt).
Superset-pj surfaces (the certificate's stencil radii added to the flight's
own pj table; jets at table radii are builder-exact) are licensed per
flight by slice reproduction at diff 0.0 (EC-1140-SUPERSET-1131,
EC-1140-SUPERSET-1129).

### What does not transfer (NT-1…NT-8, as registered, with outcomes)

- NT-1 (domain): the TD field lives on the flight's surface, β(t) inside
  the jets; there is no fixed-β slice of it. Structural; handled by
  construction.
- NT-2 (precision): the TD route runs at dps 30 (adjudicate_event), not the
  steady route's dps 50. No read in this phase was precision-limited at
  dps 30 (cross-route agreements at 1e-20 on the band).
- NT-3 (the missing D3n): real — the instrument gap this phase built and
  validated (above).
- NT-4 (tabulated radii): real and binding — every sample/stencil radius
  must be a pj table radius (`radius_index` asserts at 1e-6); the
  certificate's surfaces are superset tables, licensed per flight.
- NT-5 (t-smoothness): β̈ is only linearly interpolated between schedule
  nodes (kinks at nodes); the bound is a *measured* bound whose warrant is
  this kill-test, exactly as registered. The kill-test is the warrant
  (§2, §3).
- NT-6 (axisymmetry): re-verified (EC-1140-AX, above).
- NT-7 (cost): measured, not assumed — 41 refined per cell (327 per 8-cell
  column-block, identical on both flights).
- NT-8 (the dust class): the flight's Tier M attainer is dust (at
  t = 201.59783633618482 the attainer sits at the anchor radius
  2.5906185899 with margin 3.0169e-14, mp-confirmed); the kill-test domain
  is the motion-binding band, as registered.

## 2. Kill-test direction 2 — 1131's failed flight (interval B)

Interval t ∈ [7.750689270444416, 10.334252360592556] (slices u=0.3 → u=0.4),
r-cell [24.4406185899, 24.4906185899], four θ-cells, two t-halves: 8 cells,
327 refined.

**The certificate convicts. No false pass.** All four t1 cells (the half
containing the u=0.4 slice) refuse on both legs; the kill θ-cells
(q0, q1, q2) are among them. The conviction mechanism is stronger than the
registered clause (which expected sampled_m < 0 at the t_b samples): the
cells' centre t-plane — t = 9.688361588055521, strictly between the grid
slices — carries **non-Type-I samples at every θ** at radii 24.4406185899
and 24.4656185899 (f64 scan 10/45 non-Type-I, all on that plane; mp
confirmations: typeI False, D3n = −2.13e-6 / −6.65e-6 / −2.53e-5), so the
m leg is undefined inside the cells and refuses outright. The t_b plane
does also carry the registered signature (mp margin −0.036403405997685066
at (r_c, θ=0), matching the banked kill depth −0.036115655725485696 at
dir 13). Between the slices, 1131's pose is not merely margin-negative —
it leaves the Type-I class entirely at the wall. The grid record could
not have seen this; the certificate's centre samples did.

The clean half (t0 cells) is the control the design needed: the m leg
**certifies all four**, with certified floors sampled − B of
2.19e-6 (q0), 5.68e-7 (q1), 5.20e-7 (q2), 2.21e-6 (q3) — true positives at
certificate strength, on the same instrument, in the same run. The D leg
refuses all four (sampled_D 5.8e-15…1.2e-13 vs B_D 1.0e-12…1.9e-12; §4).

Direction 2 is recorded as PASS in substance; the letter of the registered
sampled_m<0 clause is not the mechanism that fired, and that is stated
here on the face of the record.

## 3. Kill-test direction 1 — 1129's carried flight (interval A)

Interval t ∈ [190.35310457226853, 212.8425681004271] (the last interval;
closing slice holds the flight's smallest tierM_nonvac), r-cells centred
24.3906185899 and 24.4656185899, four θ-cells, two t-halves: 16 registered
cells. The r0 column (8 cells, 327 refined) was charged; **0 of 8
certify**. The r1 column was de-scoped under the registered order after
the r0 anatomy consumed the budget's remainder on confirmations; direction
1 is already decided on r0, and the gap is stated here.

The refusals are not instrument noise. Three independent catches, all
confirmed:

1. **A negative margin sample inside the interval.** At
   (t = 195.97547045430818, r = 24.3906185899, θ = π/2) the EC margin is
   **−0.009541050750214988** (Type-I). Confirmed four ways: the mp
   extension on the superset surface; f64 `read_points`
   (−0.009541050750215052); the original `adjudicate_event` on the
   superset surface (diff 0.0); and `adjudicate_event` on the **plain**
   flight surface (diff 0.0 — not a superset-table artefact). The
   neighbouring samples show the structure: at r = 24.3906185899 the
   margin runs +1.13e-6 (t_a, θ=π/2) → +0.0466 / +0.00775 / **−0.00954**
   (θ = π/4, 3π/8, π/2 at the centre plane) → +0.296 (t_b): the wall's
   thin-margin locus sweeps through this radius mid-interval and dips
   below zero at the equator representative. The grid slices, at the
   interval's endpoints only, read +1.13e-6 and clean.
2. **A non-Type-I pocket between slices.** 8 of 25 stencil points of
   cell A_t0_r0_q0 are non-Type-I (t ∈ {193.164, 195.975, 198.787},
   r ∈ {24.3906, 24.3969, 24.4031}, θ ≈ 0.2–0.6), driving B = inf on
   every r0 m leg. One of them, at the plain-table radius 24.3906185899,
   is confirmed non-Type-I through `adjudicate_event` on the plain
   surface.
3. **The D leg refuses everywhere** (§4).

So direction 1 fails as registered — no cell certifies — but it does not
fail as a *false* break. The registered premise was that the interval is
clean and the certificate must not break it. The interval is not clean
between its slices. **1129's carried flight, the pose campaign's standing
record, is grid-clean and certificate-dirty on its last interval.** That
is route (C) doing, on its first application, the exact job it was posed
for — and it is the same lesson as 1131's, one level up: a record that
reads only slices certifies only slices.

## 4. What the TD certificate actually measures (the C2 anatomy)

- The **m leg is a working certifier** at the band: it certified the
  clean half of interval B at floors 5.2e-7…2.2e-6, and it convicted
  both dirty intervals — 1131's by design, 1129's by discovery. Its
  refusals decompose honestly (sampled < 0; undefined leg from genuine
  non-Type-I points; B from measured variation).
- The **D leg measures a dust-scale discriminant at the band**: the
  stress there has s ≈ 5e-6 and D3n ~ 1e-13…1e-15, sign-indefinite under
  variation (B_D/sampled_D = 10–240× on band cells; >10³× on interval
  A's violent cells, where the wall sweep moves D3n by O(0.1) across a
  cell). On the member side the same leg certified at the same dust
  scale (987's band_left: sampled 6.13e-12, B 4.60e-12) because the
  steady field has no t axis and the windows are small. In TD form, at
  any cell size this campaign can price, the D leg's product at the
  band is a refusal map, not a certificate. D certification would need
  t-cells ~100× finer in the wall-sweep region.
- The certificate as a whole therefore measures **the true
  between-slices field of the flight at mp** — margins where the tensor
  is Type-I, non-existence where it is not — with measured variation
  bounds. It is not a rubber stamp for grid-clean records, and the
  kill-test's two directions, read together, show it discriminating:
  certifying what is clean (interval B's first half, m leg), convicting
  what is not (both flights' dirty intervals), refusing what it cannot
  certify (the D leg at the band).

## 5. The full route (C), priced

Measured unit: **41 refined per cell** (327 per 8-cell column-block,
identical on both flights; ≈0.35 s per mp eval, ≈4.6 CPU-hours serial
for the band record; embarrassingly parallel across cells).

At the carried floor T = 212.8425681004271 (1136 landed during this
phase with verdict R3 — visited field unconverged, no re-flight; its
record states carried_record_stands = 212.8425681004271, so no
re-accounted floor exists and the price stands at the carried floor;
the re-price trigger is the per-interval unit price): the TD-DENSE-13
record has 12 inter-slice intervals; per interval the registered form
over the binding band r ∈ [24.0, 24.6] at dr = 0.05 (12 r-cells × 2
t-halves × 4 θ-cells) is 96 cells. **Whole-record band price:
1,152 cells ≈ 47,200 refined.** Off-band, the same unit price applies
under the two-tier decomposition (coarser dr/dθ, no t-split where
margins are fat — measured interior margins 0.14…1.25); dust windows
(the anchor-radius class, tierM ~ 3e-14) are expected-refusal lines,
not certification targets. The D leg is **not in the priced product**
at the band (§4); the route's product is the m-leg certificate plus
the D refusal map, stated as the deciding clause for the parent's
ruling: a full route-(C) run over the standing path would certify or
refuse every band interval of the carried flight on the m leg — and
on this phase's evidence it would refuse the last interval as it
stands, whatever the other eleven show.

## 6. Incidents (on the face of the record)

1. Stage 1a's first run died on the pj `radius_index` assert at
   r = 12.5 (not a table radius; nearest 12.500973929) after charging
   9 refined + 2 screens; fixed by substituting the table radius; the
   rerun re-charged the repeated evals — the spend file counts both.
2. Stage 2's first run died on a driver/API mismatch (TypeError)
   before any cell; the superset control was re-charged on the rerun
   (its stage totals show 2 audits / 100 screens for two runs of one
   control; the first run's pass was lost with the crash, the second
   is on file).
3. Stage 2b's anatomy scan read only the slice t-planes and found
   nothing; stage 2c corrected it to include the centre t-plane and
   found the non-Type-I samples there. (Anatomy procedure error,
   corrected in-phase; 2 screens spent on the empty scan.)
4. V3's write-node point and EC-1140-AX's mp D3n pair missed their
   registered bars at the floors named in §1; both are recorded as
   scope notes, not passes.
5. Interval A's r1 column (8 cells) was not run — de-scoped per the
   registered order; direction 1 is decided on r0, and the unread
   column is a stated gap, not a silent one.
6. 1136 landed during this phase (verdict R3); §5's price note
   carries the consequence.

## 7. Deliverables

`p1140_registration.md` (pre-registered scope, intervals, bars),
`p1140_lib.py` + drivers (work/), `p1140_stage0_retro.json`,
`p1140_stage0_killreplay.json`, `p1140_stage0_slice.json`,
`p1140_stage1a.json`, `p1140_stage1b.json`, `p1140_cellsB.json`,
`p1140_stage2b.json`, `p1140_stage2c.json`, `p1140_cellsA_r0.json`,
`p1140_stage3b.json`, `p1140_stage4a.json`, `p1140_verdict.json`,
`p1140_spend.jsonl` (+ mirror `p1140_spend_mirror.json`).
