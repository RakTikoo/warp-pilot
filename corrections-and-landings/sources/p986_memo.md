# Phase 986 — THE MARGIN-VARIATION CERTIFICATE

**Verdict: C2 — THE CERTIFICATE IS BOUNDED.**

The bound machinery did everything it was built to do on the break set —
it retrodicted Gate-69's refusal exactly, with zero falsifications — but
the certificate as charged cannot be validated, because the healthy-region
control failed, and the failure's anatomy convicts the instrument's
deciding route, not the bound: the lineage mp route this phase was charged
to read through (`p980_lib.that_mp980`) carries a parenthesization bug in
the frame-tensor derivative `dT`, invisible wherever the mass function is
dust-scale and corrupting the stress tensor wherever it is not. The
certificate's yes-power therefore stands unproven in the regime that
matters, and stage 1's positive certifications outside the dust regime are
discounted on this memo's face. The repair path is named and priced in §5.

DESK: NO DATA CONTACT.

## §0 Registration (before any deciding read)

Certificate form, per `work/p986_registration.md`: at fixed β, two scalar
fields over (r, θ) — θ the angle to the +x (shift) axis; margins are
axisymmetric about x (verified, EC-986-3): **F_m**, the minimum of the four
EC margins (mp deciding route, dps 50), defined where Type-I; and **F_D =
D3n = D3/s⁴**, 944's discriminant criterion normalised (957's form). A cell
[r_lo, r_hi] × [θ_lo, θ_hi] is sampled on its 3×3 grid; the bound is
B = SAFETY × (Lr·d_r + Lt·d_t + ½Lrr·d_r² + Lrt·d_r·d_t + ½Ltt·d_t²) with
d_r = Δr/4, d_t = Δθ/4, SAFETY = 2, derivative bounds from mp central
differences at h and h/2 with a Richardson allowance, cross-derivative from
the diagonal stencil inflated ×2, and B floored by the cell's own secant
spread. A cell certifies iff sampled_F − B > 0 on both legs. A banked
break (983 stage-6 A1 set) inside a certified cell is a falsification;
target exactly 0. Two amendments, both registered before the reads they
govern: Amendment 1 coarsened the stage-1 angular steps (π/12 → π/10
thin_sec; π/10 → π/8 band_left/doorway) on refined-cap arithmetic — the
certificate's task made strictly harder; Amendment 2 coarsened the stage-2
decomposition to dr = 0.1, dθ = π/6 and reduced the stage-3 sweep to what
the remaining budget admitted.

## §1 Entry controls (stage 0) — all pass

Banked `results/p986_entry.json`. EC-986-1: 983's stage-1 block row at
r = 2.5906185899 reproduced through `exact_at_radius980` at diff 0.0 on
every EC key at both scopes (non-vacuum minima 5.488863014322325e-14 gate /
3.411783620131172e-14 β1). EC-986-2: the first banked A1 break
(r = 2.534486842482263, β = 1) reproduces its stored f64 margins at diff
0.0 and is decided bad through this phase's mp route (min margin
−4.4076027699439335e-11). EC-986-3: axisymmetry of the margins verified to
3.6e-24 (bar 1e-20). EC-986-4: at the gate's anatomy radius r = 2.655765,
D3n's sign tracks Type-I exactly (θ = π/2: non-Type-I, D3n −7.30e-23;
θ = 0.05: Type-I, D3n +5.39e-26, min margin −1.21e-11 — the margin leg
independently catches the near-axis negative band).

## §2 The validation (stage 1) — retrodiction exact, 0 falsifications

Decompositions as amended; breaks counted from 983's banked A1 set
(`phase983/results/p983_stage6.json`, 3,122 breaks programme-wide).

| window | β | cells | certified | breaks | falsifications | break-free cells | break-free certified |
|---|---|---|---|---|---|---|---|
| thin_sec [2.50, 2.70], dr 0.01, dθ π/10 | 0.1363 | 200 | 0 | 535 | 0 | 46 | 0 |
| thin_sec | 1.0 | 200 | 0 | 485 | 0 | 44 | 0 |
| band_left [12.3, 12.7], dr 0.04, dθ π/8 | 0.1363 | 80 | 24 | 165 | 0 | 38 | 24 |
| band_left | 1.0 | 80 | 32 | 202 | 0 | 35 | 32 |
| doorway [4.2, 4.9], dr 0.07, dθ π/8 | 0.1363 | 80 | 56 | 79 | 0 | 64 | 56 |
| doorway | 1.0 | 80 | 12 | 68 | 0 | 63 | 12 |

**Totals: 1,534 banked breaks in the three windows; 1,534 retrodicted
(every break's cell reads sampled_F − B ≤ 0); falsifications 0.** The
thin-SEC window — the comb's heartland — is refused wholesale: not one of
its 200 cells certifies at either speed, including its 90 break-free
cells; the certificate's refusal boundary tracks the red team's conviction
exactly. Tightness where cells certify (median B / sampled_F over
certified cells): band_left 0.022 (β = 0.1363) / 0.011 (β = 1.0); doorway
0.095 / 0.139 — the bound consumes only 1–14% of the sampled margin on the
cells it passes; minimum attained sampled_F − B over certified cells
+3.4e-07 (doorway β = 1) to +7.0e-05 (band_left).

**Discount, stated on the face:** the positive certifications in band_left
and doorway were read through the route §3 convicts, at radii where its
error is live; they are therefore NOT carried as validation evidence. The
retrodiction and the zero falsifications stand independently of the route:
every banked A1 break is bad on the f64 route as well (its stored f64
margins are the record), so "no certified cell contains a true bad point"
was tested against true bad points. The thin_sec refusal stands as
measured — that window is dust-scale in the mass function, the regime
where §3's bug is exactly invisible and where the route was cross-verified
(EC-986-1/2; 983's A2 f64-vs-mp cross-reads at those radii).

## §3 The healthy-region control (stage 2) — FAILED, and the failure is the route

The registered selection rule (f64 scan, β = 1, radii 0.90–28.0 step
0.025, 13 angles; the width-0.2 window of maximum minimum margin above the
1e-5 bar) selected **r ∈ [13.975, 14.175]**, scan min margin
+2.394308476909462e-04. At the amended decomposition (dr = 0.1, dθ = π/6;
12 cells) the certificate certified **0 of 12 cells**. Diagnosis
(`results/p986_stage2_addendum.json`, with the full numbers):

- The margin leg's sampled values in those cells read ≈ **−1.05e-3** —
  negative — while the D3 leg certified all 12 cells (sampled D3n
  4.6e-7…7.0e-7 against B_D 1.2e-7…1.4e-7) and the margin bound itself was
  small (B_m = 1.15e-4…1.24e-4, below the region's true margins). The
  bound did not fail; its input did.
- Three-route comparison at the probe point (r = 14.025, θ = 0, β = 1):
  the f64 route reads min margin **+2.61e-4**; 983's independent mp
  pipeline reads **+2.61e-4** (agreeing, bad = False); this phase's
  charged mp route (`that_mp980`) reads **−9.30e-4**. The jets agree
  f64-vs-mp at diff 0.0 on all twelve components; the metric agrees at
  diff 0.0; the first differing tensor is dg, and the Einstein tensors
  differ by up to 6.0e-2 (G₁₁).
- **The bug:** in `_tcov_mp980` (phase980/work/p980_lib.py), the frame
  derivative is coded `dT = δ_ai·n_j + (δ_aj·n_i − 2·n_a·T_ij)/r`; the
  closed form divides the whole numerator by r — the first term escapes
  the 1/r. Localisation is exact: at the probe point the dg discrepancy
  0.30949510109879796 equals ψ·(1 − 1/r) to all printed digits — the
  spurious term, entering through ψ·dT. The corrupted terms enter dg/d2
  only through ψ and ψ1, so the bug is **exactly invisible wherever the
  mass function and its slope vanish** (the dust band, the thin window —
  every radius where the lineage's cross-reads ever exercised this route)
  and live wherever they do not.
- **Scope, as checked:** the dropped parenthesis originates in
  `phase962/work/p962_lib.py` (`_tcov_mp962`, lines 564–566) and was
  copied verbatim into p980_lib. The correct whole-numerator form stands
  in `phase900/work/p900_lib.py` (lines 376–378), `phase944/work/
  p944_lib.py` (lines 299–301), and 983's independent pipeline (two-pass
  division). No other route was audited; the parent will want the scope
  question for the 962/980-lineage adjudications on the record — every mp
  adjudication through `that_mp962`/`that_mp980` at an appreciable-mass
  radius is read, after this phase, as un-audited. (982's recount and
  Gate-69's clause-1 adjudications ran through this route on
  f64-flagged points only; the breaks themselves are f64-confirmed, per
  §2's discount paragraph.)

The healthy region IS healthy on both sound routes. The certificate, as
charged — bound machinery on this deciding route — cannot say so, and a
certificate whose point reads are unsound in the fat-margin regime is not
validated, however exact its retrodiction in the dust regime. Hence C2,
on the brief's second C2 ground in substance: the instrument does not
certify the healthy region — the numbers named above — with the cause
named as the route, not the bound's looseness.

## §4 Cost model (stage 3)

Measured across the seven decompositions run: **0.54–0.83 cells/second**
(median 0.651), **1.21–1.84 s/cell**, **≈16.3–16.5 new mp evals per cell**
(the 3×3 sample grid shared between neighbours; the 13-point stencil is
the cost). Tightness vs cell size is carried by the rows of
`results/p986_stage3.json` (thin_sec at (0.01, π/10) certifies nothing —
its margins are dust, not a looseness datum; band_left at (0.04, π/8)
B/sampled median 0.011–0.022; doorway at (0.07, π/8) 0.095–0.139; the
healthy region at (0.1, π/6) B_m ≈ 1.2e-4 against true margins ≈ 2.4e-4 —
ratio ≈ 0.5 at the coarsest size, the one clean looseness datum: the
bound tightens roughly linearly as cells shrink, as its form predicts).
The dedicated cell-size sweep (thin_sec subwindow at two finer sizes) was
**skipped on the refined budget**, as Amendment 2 registered — recorded in
the stage-3 record, not silently dropped.

Consumers, at the median measured rate: **(a) 985-form acceptance** — one
zone read at the thin_sec cell size over a doorway-sized window ≈ 223
cells ≈ **342 s and ≈ 3,600 refined** per zone per β; **(b) a Gate-69
re-entry certificate pass** over the eight A1 windows at (0.01, π/10) ≈
10,536 cells ≈ **4.5 hours and ≈ 172,000 refined** — the full_range
window dominates (8,626 cells); at the coarser band/doorway sizes of
stage 1 the total falls proportionally. Both figures are for the machinery
as built; re-issue on a sound route (§5) changes the per-point cost (983's
independent route is heavier per point) and must be re-measured, not
assumed.

## §5 Disposition and the priced reopening

The certificate's bound form — two legs, stencil derivative bounds with
Richardson allowance, secant floor, SAFETY = 2, falsification target 0 —
is **not falsified**: no true bad point sat in a certified cell, the
refusal retrodicted exactly, and where its inputs were sound its bounds
were tight (1–14% of sampled margin on certified cells; B_m ≈ half the
true margin even at the coarsest healthy-region cells). What is bounded
is the instrument **as charged on the lineage mp route**. Reopening,
priced for the parent's charge: re-issue the identical protocol (same
windows, decompositions, controls, falsification target) with point reads
through a sound mp route — 983's independent pipeline, verified against
the f64 route at the probe point above and on Gate-69's 720 clause-2
pairs — or through a corrected transcription carried in the successor's
own lib (the lineage files stay untouched). Expected cost at this phase's
measured rates: stage 1 ≈ 11,800 refined, stage 2 ≈ 210 refined at the
amended decomposition, plus re-measurement of the per-point rate. On a
C1 landing there, the certificate becomes the continuum instrument 985's
acceptance reads and a Gate-69 re-entry can cite.

## §6 Spend and incidents

One append-only spend ledger, mirrored after every stage
(`results/p986_spend.jsonl`). Final totals: **audits 0 / 60, screens
143 / 120,000, refined 12,007 / 12,000 — refined over the cap by 7**,
disclosed on this face: the overshoot accrued in the stage-2 control and
the §3 diagnostic probes (each a handful of point evals), after the
deciding validation (stage 1) had completed inside its own budget; no
deciding read was truncated, skipped or substituted. Incidents: the
stage-0 EC-986-3 control was first posed at a non-Type-I point and
re-posed at the EC-986-2 point (on the stage-0 record's face); the
stage-1 driver was re-run once after a spend-plumbing fix before any
cell was banked (the voided partial was deleted, not banked). No other
phase's records were touched; 982/983/984/985 files were read only.
