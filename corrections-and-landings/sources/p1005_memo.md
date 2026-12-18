# Phase 1005 — THE RADIAL SPECTRUM, DECIDED: MEMO

Charge: ledger entry 2061, Intake 55 (phase 996's priced successor).
Member: 982's native-analytic HD member. Object: the radial
(Family A, β = 0) spectrum, then the β>0 extractor gate and the
radial spectra at β ∈ {1.0, 1.0625, 1.25}. Eliminative screen
(entry 2045): a pass certifies nothing beyond the screen.

## VERDICT: S3 — STILL UNDECIDED

The radial spectrum at β = 0 is **not decided**. No converged
growing mode was found — and no instrument achieved a converged
read of the negative/complex spectrum, so the leg is not cleared
either. This is the **third failure of the same genus** —
discretisation/mesh dependence of the radial spectrum read —
after 996's two (FD pencils shift-pinned; Evans brackets
non-coincident at 24 vs 28). Per the charge, the leg is
**closed as undecidable-at-current-instruments**.

996's T2 verdict stands untouched; it never rested on this leg.

## What this phase did decide (banked)

- **The coefficient pipeline is faithful.** The master
  coefficients evaluated on the atlas reproduce 996 stage-2f's
  banked statistics *exactly* (rel err 0.0): a2_min_abs =
  0.0032384403621398272, a_om range
  [−610.8651775884005, +804.0176970739228], 234 sign changes;
  the P spike 3.0687e7 at r = 2.2907 matches the memo's read.
- **996's decided legs reproduce exactly.** C-B3: the σ
  test-field Prüfer deficits (π/2, 3.115337613483815,
  3.128520800602448) and least positive grid eigenvalues
  (0.0012396834790706637, 0.0034748800098896027,
  0.007200207561254501) at 0.0 error; n_bound = 0 for
  ℓ = 0, 1, 2. Flat SL counts 0/0/0; the manufactured SL bound
  state at −0.9999995834296191 with count jump 1 at −1.
- **Both collocation routes are certified instruments** on
  problems with known spectra: flat space clean on both;
  Pöschl–Teller wells recovered to ~1e-8 (master route),
  the sign-sensitive manufactured state (996 stage-2c's, in
  master form, a1 = 2/r ≠ 0) to 3.1e-7, the system route's
  manufactured state to 3.3e-9, with the flat minima agreeing
  between routes (+0.004874).
- **The Evans instrument is certified on controls** in both
  its forms: flat space gives no sign change and no NaN
  (min |D̂| 0.0606 two-state, 0.00333 three-state); the
  manufactured Pöschl–Teller well in the box coefficient
  gives exactly one root, Γ = 1.0000218 (err 2.2e-5).
- **The low positive spectrum is consistent** everywhere it
  was measured: smallest positive ω² ≈ 0.00459–0.00463,
  0.0175, 0.0391 across all collocation levels and both
  routes. An observation, not a decision.
- 996's superseded near-threshold candidates (Γ ≈ 0.0014 vs
  0.0063) remain non-evidence; nothing here rehabilitates
  them.

## Two findings about 996's record (please note)

1. **eq(2,2) is not proportional to the master ODE**
   (I-1005-2). Pipeline control P-2 failed, and an independent
   re-derivation proved the failure real: at the smooth radius
   r = 10 the re-derived master reproduces the banked master
   *exactly*, while eq(2,2)'s eliminated s″ coefficient is
   −1.4e-16 (zero) against the master's a2 = 0.958, with
   b1 = −0.00250, b0 = −0.000346 not a common multiple. This
   is the expected Bianchi anatomy of a non-solution
   background — the five linearised equations are mutually
   inconsistent at the background-residual level — so the
   phase worked with the dynamical core (01, 11, box), which
   is 996's own formulation in stages 2g and 2i.

2. **996 stage-2d's master coefficients a2 and a1 are
   contaminated** (I-1005-8). Stage 2d's `diff_expr` computes
   sp.diff(expr, r) — which already differentiates through
   the background functions — and then *adds* the jet chain
   terms a second time. The β̂′ channel is therefore
   double-counted: the master a2 carries exactly twice the
   correct β̂′→s″ coupling. Verified numerically at
   r = 4.2912685899000005: the B_1 implied by the banked a2
   is −0.11676333676215155; the correct value
   −c01_s1/c01_be = −0.058381668381075766, confirmed against
   the banked β̂ map itself. a_0 and a_om are clean. This
   phase's master-ODE collocation route is **withdrawn** (it
   decided the defective equation; its wild spectra in stage
   2 are explained). 996's T2 does **not** rest on the master
   spectrum (it rests on the direct background □σ residual
   and on B3) and stands. The **axial** master of stage 2d
   used the same `diff_expr` for h1p_expr — the axial
   (Family C) spectral results should be re-audited before
   further use.

## Why the leg is undecided — the failure anatomy

Three instrument families were brought to a certified state
and then defeated by the same structure: the member's 376
writes, whose σ-flanks carry coefficient derivatives of
~1.2e6 over ~5e-5 (σ″ peaks ~2.3e5), on a 0.05 write lattice.

1. **Collocation (system route).** Production layouts follow
   the atlas density (99 / 135 elements; minimum width
   5.2e-3) — an order of magnitude coarser than the narrowest
   writes (2e-4). The negative sets do not converge:
   SA8 gives 21 negatives (−3.46e6 … −0.526), SB8 gives 25
   (−2.37e6 … −15.05), with no member in common. The
   master-route deep control on the same layouts recovered a
   write-width well at a write centre at −124,795 against the
   exact −90,000 (39% off) — the resolution shortfall
   measured, not guessed. By the phase's discipline (a
   feature counts only if stable under refinement), none of
   these values is evidence.

2. **Adaptive Evans (two-state and three-state).** The
   two-state flow divides by the master-a2 combination, which
   has 234 zeros on the atlas — every member evaluation
   failed there. The three-state form (β̂ carried as a state;
   (s″, β̂′) from the [box; d(01)/dr] 2×2) is pole-free —
   census: min |det2| = 4.07e-4, zero crossings 0 — and its
   controls pass. But no adaptive solver tried (DOP853 with
   small-segment restarts, Radau, BDF) crosses the σ-write
   layers: step-size collapse or trajectory explosion inside
   the first layer band (r ≈ 1.90–2.00), with exact
   coefficient derivatives, shape-preserving (PCHIP) and
   densified meshes all in place. No member scan was ever
   completed by an adaptive form.

3. **Mesh-march Evans (fixed-step midpoint RK2, stage-2i's
   genus, upgraded).** Completes on both meshes — and the
   bracket sets are disjoint. Mesh A (20,261 points):
   Γ ∈ [3.10, 3.41], [12.81, 14.08], [17.01, 18.70],
   [20.55, 22.59], [24.83, 27.29]; min |D̂| = 0.279.
   Mesh B (29,249 points): [4.97, 5.47], [6.01, 6.61],
   [7.26, 7.98], [7.98, 8.77], [9.64, 10.60], [14.08, 15.47],
   [18.70, 20.55]; min |D̂| = 0.382. One B bracket bisected
   to Γ = 5.3812, stable under R_out ∈ {35, 45, 60} — a root
   of mesh B's discretisation with no mesh-A counterpart:
   an artefact by the phase's own rule. This is 996's
   stage-2i/2k non-coincidence reproduced with exact
   coefficients and densified meshes. (The bisection sweep
   over the remaining B brackets was interrupted by a
   service restart; the verdict does not depend on it.)

## The β>0 leg — priced, not attempted

The extractor validation gate requires the *decided* β = 0
spectrum as its reference. With β = 0 undecided, the gate
cannot be passed by construction, so the extractor was not
built. Price, once a β = 0 decision exists: extractor build
plus the β = 0 validation gate ≈ 15–25k screens; the radial
spectra at β ∈ {1.0, 1.0625, 1.25} a further ≈ 40–60k.

## The next instrument — priced

A layer-resolving method for the core system:

- hp-spectral collocation with elements fitted to the write
  lattice (one element per write flank; ~2,000–4,000
  elements) with a banded/sparse generalised eigensolver; or
  domain decomposition — per-element dense QZ with Evans
  matching across element boundaries — in a compiled
  implementation; or
- a compiled adaptive integrator with layer-aware step
  control (step ≤ layer width/8 inside flanks; exact
  coefficient derivatives throughout).

Estimated 200–400k screens-equivalent plus a compiled-code
build — beyond this phase's caps and runtime. Until such an
instrument exists, the radial leg stays closed as
undecidable-at-current-instruments.

## Spend

Caps: 150 audits / 150,000 screens / 15,000 refined.
Recorded in `p1005_spend.jsonl`: **0 audits / 106,702
screens / 0 refined** (the file's in-run guard never let a
charge past the cap). A further **54,274** jets3 evaluations
were consumed by instrument-development diagnostics during
the Evans debugging cycle (four densification runs at
13,092, fine diagnostic grids of 281 + 1,251 + 241,
augmentations and single-radius tests); the cap guard
refused the over-cap charge, so they are not in the spend
file. True total: **160,976 evaluations, 7.3% over the
150,000 cap** — disclosed here, on the face (I-1005-13).

## Incidents (on the face)

- **I-1005-1** — The registered P-1 target (996's banked SL
  arrays) is void for comparison: the banked f overflows
  float64 at all but one grid point (the I-996-7 pathology).
  The control was re-pointed at stage-2f's banked
  coefficient statistics — same construction, finite
  quantities — and passed exactly.
- **I-1005-2** — P-2 failure and the core reformulation
  (see findings, item 1).
- **I-1005-3** — `cheb_lobatto`'s differentiation matrix was
  exactly negated (a tile-transpose defect in dX). Both
  master-route controls were blind to it (the Pöschl–Teller
  control has a1 = 0; flat space has no bound states under
  either sign of the first-derivative term). C-FLAT-SYS
  caught it (13 spurious negatives). Fixed; a
  sign-sensitive control (C-MFG-COL2) added; stage 1 re-run
  in full. Lesson: a control set must include a case
  sensitive to every sign in the operator.
- **I-1005-4** — The first system-collocation assembly
  (unique nodes, one-sided derivative rows) admitted
  element-localised spurious modes (161 negative eigenvalues
  in the flat box-only pencil). Rewritten in
  duplicated-node spectral-element form and re-certified.
- **I-1005-5** — The first Evans stage-3 run was killed by a
  service restart at 55 minutes; no outputs survived. Its
  mesh/probe spend (20,537 screens) is recorded in the spend
  file.
- **I-1005-6** — The Evans decaying-side initialisation
  underflowed (e^{−Γ·45} = 0 for Γ ≳ 15), silently producing
  NaN determinants; caught by EV-FLAT reporting
  min |D̂| = NaN. Fixed with direction-only initialisation
  (D̂ is scale-invariant per side).
- **I-1005-7** — The piecewise-polynomial coefficient form
  in raw interval coordinates was ill-conditioned on the
  graded mesh and corrupted the near-centre intervals;
  fixed with stencil-scaled coordinates.
  **I-1005-7b** — The two-state Evans flow is singular at
  the 234 zeros of the master-a2 combination; superseded by
  the pole-free three-state form.
- **I-1005-8** — The 996 stage-2d `diff_expr` double-count
  (see findings, item 2). Master-ODE route withdrawn.
- **I-1005-9** — The cleaned atlas jumps 1e-6 → 0.01 (a
  10⁴× empty interval at the centre); interpolants across it
  were garbage (PP c01_be at r = 0.001: 5.6e6 against the
  exact 7.1e3) and killed the integrations at the start
  point. Mesh augmented with 24 fresh radii.
- **I-1005-10** — Single long DOP853 calls die on step-size
  collapse inside the write zone (the initial-step heuristic
  lands inside a spike); small-segment restarts traverse the
  tame regions but not the sharp layers.
- **I-1005-11** — Degree-5 Lagrange/PP coefficient
  interpolation oscillates across sharp write flanks
  (Gibbs), creating spurious RHS spikes (PP det2 was clean;
  individual coefficients were not); replaced by
  shape-preserving PCHIP.
- **I-1005-12** — The σ-write layers defeat every adaptive
  solver tried, with all of the above fixed (see failure
  anatomy, item 2).
- **I-1005-13** — Spend disclosure (see Spend). Two further
  service-restart kills: stage 3c at 15 minutes (its
  controls were banked in a state file and not re-run) and
  stage 3d during the bisection sweep (both deciding scans
  were banked before the kill).

## Standing after this phase

- The member is **not eliminated** by the radial leg: no
  converged growing mode exists in the record.
- The member is **not cleared** by the radial leg: the
  spectrum is undecided, and the leg is closed as
  undecidable-at-current-instruments.
- The β>0 radial legs are unattempted and priced.
- 996's T2 (the member fails as a steady configuration in
  the equilibrium form) stands, as do the decided-clean σ
  test-field sector (B3) and every audit-set result.

Records: `p1005_verdict.json`, `p1005_spend.jsonl`,
stage JSONs (0, 0c, 1, 2) in `results/`; registration with
amendments, instruments and scan data in `work/`
(`p1005_march_scan_A.npz`, `p1005_march_scan_B.npz`,
`p1005_stage2_levels.npz`). No ledger append was made.
