# Phase 1189 memo — B-scaling probe, solve-not-placement stage-0, on-equation carrier stage-0

Charge: ledger entry 2315. Registration: `p1189_registration.md` (+ Amendment
A-1189-1, filed before any Arm S/O spend). Object throughout: BRED3-HDN-4
(BREP + the 260 HDN-4 writes banked by 1186), support window
r ∈ [24.2141185899, 24.25875], betas {1.0, 0.1363}, floor F = 1e-08,
design target 5e-08. All deciding reads exact replays or mp (that_mp987,
dps 50); entry controls all reproduced at diff 0.0.

## Verdict: K2 FAIL

No arm signals. K1 fails (no floor-certified inside-support cell anywhere —
Arm B 0/60, Arm S verification cells 0/4 — and no certifying slack
trajectory). K1p fails on both limbs (B does not collapse ≥10× at
dr = 0.0005; neither stage-0 produces a both-legs-clean interior read).
The registered between-bars triggers do not occur: B collapses on neither
leg, and neither S nor O is clean on one beta only — both constructions'
candidates are m-dirty on the interior point set itself. Stage 1 was not
opened for any arm. Spend {0 audits / 0 screens / 4,407 refined} against
stage-0 sub-cap {6 / 15,000 / 8,000} and phase caps {20 / 30,000 / 12,000};
no cap approached, no guard softened.

## Entry controls (all PASS, diff 0.0, 126 refined)

Six deciding cells of 1187's tier-2 row re-run: EC-1 the sub-row-1 max-B_D
cell (B_D 4103.321078486705 at β=1.0, 4103.321213232781 at β=0.1363);
EC-2 the sub-row-3 min-slack cell (slack_min −89.72481700603416, B_m
94.70672596093122, B_D 23.656890917257172); EC-3 the sub-row-4 min-sampled_D
cell (9.638790987445573e-15 at β=1.0, 2.9488951442440222e-12 at β=0.1363 —
the spike-free dust minimum). Every field bit-identical to the banked row.

## Arm B — B does not collapse (1,014 refined, 60 cells)

Probe at dr = 0.0005 over r ∈ [24.218, 24.2195], the registered sub-row 3.
All 60 cells refuse sampled-D: at this spacing the certificate's sample
points miss the spike cores and read dust in every cell (min sampled_D
9.581168016958583e-15) — the probe's deciding content is the B span. B_D
span maximum across spacings: **147.3 (dr 0.005) → 23.66 (dr 0.0015) →
7231.44 (dr 0.0005)** — non-monotone; the finest step rises ~306× because
the dr = 0.0005 cells isolate the V[3] spike edge (sub-sub-row
[24.219, 24.2195]: B_D 7231.44, B_m 3455.46, worst slack −7231.44).
Excluding that sub-sub-row, B_D max 23.32 and B_m max 93.35 at dr = 0.0005
against 23.66 / 94.71 at dr = 0.0015 — **flat**. There is no collapse law
and no exponent to name: the certificate's B is driven by the sharpest
feature inside the cell, and finer cells isolate sharper features. The
1187 question — collapse or structure — is decided: **structure**.

## Arm S — solving does not beat placement (2,800 refined solve + 270 verification)

Powell over the 12 jet scalings of the HDN-4 group at V[2] =
24.2178685899, objective J = min over betas of min(s_m − V_m, s_D − V_D)
with V the variation surrogate (Amendment A-1189-1's 7 interior radii).
Control at the banked placement: J = −182.913 — the interior point set is
already both-legs clean on sampled values (s_m +1.195e-04, s_D +1.345e-08
at β=1.0); what fails is the variation (V_m 182.9, V_D 166.5), the same
order as the tier-2 cells' true B.

Of 200 evaluations, **exactly one — the banked seed itself — is both-legs
clean on the interior set**. Every jet motion tried breaks the m sampled
side at the centre radius or the D side. The J-best point (eval 196,
J = −178.58) buys a 2.4% surrogate reduction by driving the centre point
m-negative (min_margin −0.220 at r = V[2] exactly; every other interior
radius and all 156 26-dir probes clean). The surrogate never falls below
~178 across the whole solve — no flattening trajectory exists in the
registered scaling box. Verification cells at the J-best point (sub-row
[24.2165, 24.218], cols bracketing π/2, both betas): sampled legs clean
(m +1.828, D +7.78), **B_D 154.232, B_m 34.935 — the true B is unmoved**
against the banked tier-2 cell (154.2 / 34.93); the solved jets move cell
reads only in the third decimal. Solve-not-placement, at jet-scaling
scope, does not move B.

## Arm O — the on-equation σ jet is m-hostile (197 refined)

Reduced jet-level form as registered (the full 994/1040 supply build is
priced as stage 1 below, not run). The σ field-equation defect
D_σ = A2·j2 + A1·j1 − (m_φ² + ξR)·j0, coefficients read from the β=0
background metric at the centre point (A2 = 0.49884, A1 = 0.06015,
R = −5.151 at V[2]; det g = −0.993, g00 = −0.495 — Lorentzian sanity
holds):

- HDN-4 σ jet at V[2]: **defect 102.92** — the imposed jet is genuinely
  off-equation; the on-equation projection is j2* ≈ 8.3e-06 ≈ 0 (the
  equation wants an essentially flat σ jet here).
- Resident comparison: the member's own bracketing σ writes read defect
  9.49 (r = 24.2171185899) and 15.38 (r = 24.2186185899), with j2* ≈ 0
  also — the resident construction is off-equation too, at ~1/7–1/11 the
  HDN-4 scale.
- **Projected carrier interior read: s_m = −18.18, s_D = +5.64e-08** —
  m-dirty at 5 of 7 interior radii at both betas (worst at the
  +0.00015 edge radius), where the imposed carrier's control reads
  s_m +1.2e-04 clean. Zeroing the σ jet's curvature removes exactly what
  keeps the interior m-positive: **the imposed σ curvature is
  load-bearing for the m leg**. The wild hope — that an on-equation
  carrier is m-neutral and lets placement keep the D spike — is
  backwards at this valley. Arm O closes at stage 0 on its premise's
  second half (the defect is real; the projection is hostile).

## The anchor-placement line — full account (1179–1189)

1. The D-leg pinning inside the support is a property of write placement:
   D3n lives in spikes at anchor radii and is dust between them (1179).
2. Amplitude cannot substitute for an anchor (AMP never reaches F);
   M2 pairs lift D3n by ten orders of magnitude and kill the m leg
   (1179/1181); narrow HDN groups are the first carrier whose interior
   keeps m positive (1186), and at tier-2 resolution the m leg stays
   solved in all 80 cells (1187).
3. The D question is then exactly two walls: at spike cells the sampled
   side is healthy (8–9 orders above F) but the certificate's variation
   bound B refuses (B_D up to 4103); between anchors the dust is the true
   inter-anchor profile (9.6e-15).
4. This phase closes the three priced routes to the first wall: B does
   not collapse under refinement (flat, rising where cells isolate the
   spike edge — Arm B); B does not move under jet solving with the
   variation priced in (surrogate floor ~178, true B identical to three
   digits — Arm S); and the on-equation removal of the spike's σ
   curvature destroys the m leg it was meant to spare (Arm O).
   **B, at a spike cell, is the certificate pricing the spike's own
   sharpness — and the sharpness is the carrier's defining feature**
   (D3n ∝ disc/s⁴ needs the scale the spike provides).
5. BRED3-HDN-4's guard (registered-set recount + acceptance spot set)
   remains **UNREAD** — carried as an open item since 1186; nothing in
   this phase touches it. The four CTRL pointwise violations on BREP
   stand as at 1181 (24.2440, 24.2455 standing; 24.2495, 24.2565
   repaired on BRED).

## What remains

Logical:
- **Profile shape at fixed scale.** Every carrier priced so far sets its
  width by the D-spike requirement and pays B on its derivatives. The
  unpriced design variable is the radial profile SHAPE at fixed block
  scale s: a C² plateau-topped anchor (bounded j2/j3 across the support)
  trades peak D3n against B directly. A stage-0 kill-test is cheap: one
  valley, one plateau profile, the 7-radii interior read + the two
  bracketing certificate cells (~0.3k refined, this phase's prices).
- **Division of labour across carriers.** HDN carries m; a separate
  wide, smooth carrier at the same valley carries the D level between
  anchors (where the dust is), leaving the spike cells to a certificate
  read at their own spacing. 1184's screen touched carrier pairs only in
  imposed single-form; the split-carrier form is unpriced.
- The certificate's own terms as design variables remain closed at
  campaign scope (entry 2195); Arm S posed them at stage-0 scope through
  the surrogate and found the floor set by geometry, not jets.

Wild:
- **Paired-anchor broadening.** Two anchors at sub-width separation whose
  D spikes merge into one broader feature: s adds while the merged
  profile's derivatives do not double — B falls if the certificate reads
  the merged feature. One kill-test at one valley prices it.
- **Angular D support.** At the pinned radii the off-plane directions
  already read D3n = 0.2476 healthy (1175): a carrier whose D support
  lives in the angular directions rather than a radial spike moves the
  D burden off the direction the certificate prices hardest.
- **Spike-free D by construction.** 1050's lesson (ψ's on-equation jet
  is the vanishing profile) cut the other way here — Arm O shows the σ
  equation wants flatness and flatness is m-hostile — but the da/dm/dS
  sector's jet-level "equation" is the EC read itself; a valley built
  by solving the EC constraints outward from a smooth σ (994's form,
  priced from 1040's record at ~20k screens per ~9-knot valley + reads)
  remains the one unpriced-at-stage-0 construction. It is Arm O's
  stage 1, priced here for the record and not run: all-28-valley
  projection + tier-2 row ≈ 1.4k refined; full 994-form realisation of
  one valley ≈ 20k screens + row-segment mp reads, with the β-supply
  feasibility stated as an open prerequisite (994's solve was posed at
  β = 0).

## Incidents

- **I-1189-1 (registration erratum, no deciding read affected):**
  registration §6 O-2 named resident σ centres 24.2166185899 /
  24.2181185899, which are not lattice anchors. Corrected on the Arm O
  record's face to the true bracketing resident σ writes
  (24.2171185899, 24.2186185899) before any Arm O spend.
- **I-1189-2:** inherited p752 RuntimeWarning in the EC driver logs
  (987 lineage); no deciding read affected.
- **Amendment A-1189-1** (Arm S objective point set excludes the two
  support-edge radii, which are x-invariant dust and would pin the
  objective toward switching the group off; reach-check rule, entry
  2261): filed after entry controls and Arm B, before any Arm S/O
  spend; bars unchanged.
- Arm B's dr = 0.0005 grid reads dust at the sample level in all 60
  cells (sample points miss spike cores at that spacing); the probe's
  deciding content is the B span, recorded on `p1189_armB.json`'s face.
- No pickle anywhere; spend in one append-only file
  (`p1189_spend.jsonl`), cap guard inside every iteration loop; arms
  run one process at a time (the spend file is not race-safe,
  I-1181-3). VM-serial per the registration (mp sound-route reads; the
  pool pays for large parallel scans, not this serial read set).

## Records

`p1189_registration.md`, `p1189_entry_controls.json`, `p1189_armB.json`,
`p1189_armS.json`, `p1189_armO.json`, `p1189_stage0.json`,
`p1189_verdict.json`, `p1189_spend.jsonl` — all in
`phase1189/results/`. Final spend {0 / 0 / 4,407 refined} of
{20 / 30,000 / 12,000}; stage 1 unspent. The coordinator does not append
to the ledger; the verdict enters through the parent.
