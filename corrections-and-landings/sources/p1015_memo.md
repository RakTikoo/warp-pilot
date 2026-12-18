# PHASE 1015 — THE ONE-PIECE DESIGN — MEMO

Charged at ledger entry 2075 (Intake 59). Coordinator memo;
NO ledger append. Verdict and records: this file +
p1015_stage*.json + p1015_spend.jsonl in this directory.

## 1. The charge and the backwards brief

Every standing object in the programme is a patchwork —
a host repaired by hundreds of local narrow writes — and
the comb failure (Gate-69's refusal of 982's member,
entry 2041: 3,102 decided breaks between audited points)
is the patchwork's fingerprint. Working backwards from a
defended configuration (entry 2075): the margins must be
much larger than the margins' own variation scale; Type-I
must hold by construction (944's rule inside the design);
the field equations must be obeyed from birth (996's
lesson); and there must be NOTHING TO JOIN — the joining
wall (W18) that bounded 985, 994/1000, 997/1001, 999,
1002, 1006, 1007, 1010, 1012, 1013 is a property of
per-radius construction, and a one-piece design has no
per-radius construction. 994's smooth realising field
(entry 2059: jets O(0.01–0.3), no narrow writes, sigma
on-equation) is the banked counter-existence that a
macro-smooth field can carry a member's stress tensor.
This phase registers and builds the construction never
tried (entry 2075 (a)/(b)/(c)): a FROM-SCRATCH
macro-smooth global family in a separation class,
designed as ONE low-dimensional global optimisation.

## 2. The registered family (p1015-onepiece-global)

Full registration: work/p1015_registration.md (written
before any design optimisation). Five radial profiles —
a(r), m(r), S(r), chi(r), sigma(r) — composed of the two
banked sector algebras (961's chi areal sector on the
944/946 base; 985's sigma HD wrap). Basis: C^inf
compact-support bumps Psi(x) = exp(1 − 1/(1−x²)) and
their integral steps. Profile forms: S = plateau (two
steps), a = one bump, m = plateau (two steps), chi = one
bump, sigma = one bump — 19 parameters total.
ANTI-COMB CLAUSE: every width W ≥ 0.5, so every feature
is ≥ 1.0 wide in r — four times the charge's 0.25 floor;
no narrow writes exist in the family by construction.
Hard constraints in the loop: 1 + chi ≥ 0.05 (areal
cone), u = 2m/r ≤ 0.95 (no trapping), |sigma| ≤ 0.7
(fibre sanity). Construction principles in the loop:
(P1) 944's rule — the objective's D3 leg is D3 at
beta = 1 (and 0) at every design point, TRUE frame;
(P2) E2 — sup |R_sigma|/S_box ≤ 1e-3 at beta in {0, 1}
as a penalty constraint, R_sigma by the coordinate
divergence form on the same (g, dg) as the read;
(P3) the objective is the minimum normalised depth
(1006's joint form) over the design grid at
beta in {0, 1} against F = 1e-08, design target 5e-08.

CORRECTION TO THE REGISTRATION (recorded here per
bookkeeping discipline): the registration's section 1b
says "21 numbers"; the family as registered in its own
parameter table has 19 (S:5, a:3, m:5, chi:3, sigma:3).
The optional second a-bump contemplated during drafting
was not included. The family is unchanged; the count is
19.

## 3. Instruments

p1015_lib.py: profiles/jets (analytic), the composed
derivs (985's base + 961's chi block + 985's wrap, each
block the banked algebra), the read (wa margins + the
TRUE adapted frame transcribed from p997_lib), the
depth, the E2 pair (996's closed form at beta = 0; the
divergence form at general beta), the spend guard
(implemented first), that_mp1015 (the composed mp
tensor route, templated on that_mp987's SOUND
whole-numerator form with the chi block inserted;
margins from the mixed spectrum; D3n through 993's
TRUE mp frame), and the certificate evaluator (986's
cell_certificate with the 1015 point evaluator).

## 4. Stage 0 — entry controls (ALL PASS)

Record: p1015_stage0_controls.json (+ the MP2 fix in
p1015_stage0_mp2fix.json).

- EC-1015-1 (chi route): my composed derivs at
  sigma = 0 reproduce p961_lib.derivs_from_jets at
  diff 0.0 (g, dg, d2) on random points with chi ≠ 0.
- EC-1015-2 (sigma route): at chi = 0 they reproduce
  p985_lib.derivs_from_jets985 at diff 0.0.
- EC-1015-3 (944's criterion): 982's jets at the
  doorway radius r = 4.2906185899 through my route —
  D3 sign agrees with the banked true-frame route
  (p997_lib.read_true_f64) in all 26 directions;
  Type-I agrees.
- EC-1015-4 (982 recount read): min margins at that
  radius, beta = 1: max difference vs the banked
  route 0.0 (the registered tolerance was 1e-9;
  the routes are bit-identical on this read).
- EC-1015-5 (basis jets): bump/step jets vs central
  finite differences ≤ 3.5e-9 absolute (FD noise);
  step value vs its own jet integral 1.4e-9; the bump
  integral constant vs its mp value 5.6e-17.
- EC-1015-6 (E2 routes): the divergence form equals
  996's closed spherical form at beta = 0 to
  1.4e-16; at beta = 1e-3 it differs by 9.5e-8
  (the registered O(beta²) expectation, bar 1e-6);
  at beta = 1 it matches a Cartesian finite-difference
  evaluation of Box sigma from the metric function to
  ≤ 2.3e-8 of the S_box scale at three probe points
  (bar 1e-5).
- MP1 (mp route vs that_mp987 at chi = 0, on 982's own
  jets): Tcov max difference 2.1e-13 — a cross-path
  comparison (the jets enter through f64 rounding);
  no deciding read rests on it beyond adjudication
  agreement, which MP2 covers.
- MP2 (mp route vs my f64 route, all sectors live,
  beta = 1, r = 8, dir +x): min margin agrees to
  5e-18, D3n to 1e-19 relative, Type-I agrees.
  (First run compared different directions — DIRS26
  contains no pure axis direction; corrected in
  p1015_stage0_mp2fix.json.)

One derivation recorded here because it shaped the
design: on a regular-centre domain, E2 at beta = 0
integrates to sigma' = K·e^{−a}·e^{−2 sigma} /
[(1+chi)·sqrt(1−u)·r²] — a 1/r² point source — so
the only globally on-equation sigma with a regular
centre is constant there. The family honours this by
construction pressure, not by fiat: sigma is a
compact bump (exactly constant — hence exactly
on-equation — in the core), and in the wall E2 is the
registered penalty constraint, with 994's precedent
(a smooth sigma at normalised residual 3.5e-08)
showing the wall residual can be driven far below
the 1e-3 bar when the profile is free.

## 5. Amendment 1 — the sigma sector and the E2 bar

Full text: work/p1015_amendment1.md. The first coarse
start (pre-amendment family: sigma a bump) ended at
depth −1 (non-Type-I somewhere) with the E2 sup ratio
stuck at 0.87 at both betas. The anatomy is
theorem-level, not a search failure:

(1) wherever sigma' = 0 with sigma'' ≠ 0 (any bump's
centre), |R_sigma|/S_box = 1 EXACTLY — a bump sigma
can never meet the E2 bar;
(2) at any compact-support sigma transition's edge,
(log sigma')' diverges, so the ratio → 1 at the
edges on any fine atlas (the same structure as 996's
ratio-1.0 read on 982's member);
(3) the only sigma exactly on-equation on a
centre-containing domain is constant (the beta = 0
equation is a first-order ODE for sigma'; a zero of
sigma' propagates, and a nowhere-zero solution is a
1/r² point source at the centre). 994's applied
standard — E2 at collocation knots on a wall annulus
— never was an atlas supremum.

Amendment: sigma is now a MONOTONE STEP (A_sig
inside, 0 outside; no interior extremum); the E2 bar
is judged at acceptance on the BULK (atlas points
≥ 0.25 from a sigma-transition edge), with the edge
anatomy reported on the member's face; a sigma-free
carrying design is preferred for banking. The loop
also now optimises the OPTIMISER-form depth
(1006's fold), banking the DECIDING depth — the
pre-amendment start had optimised the deciding form
directly, whose −1 plateau starves the search of
signal. The pre-amendment coarse_A row is preserved
as p1015_stage2_log_pre-amendment.json.

## 6. Stage 2 — the global optimisation (the record)

Design grid (search): 47 radii (uniform 0.9–28 plus
wall refinement), a 15-direction subset for the
search evaluations, every banked depth re-verified
on the full 26 directions; beta in {0, 1} throughout.
Method: Nelder–Mead segments (box-scaled custom
simplex), banking after every segment.

SIGMA-ON LINE (stage 2, 4 banked segments over the
three registered starts): best coarse_C_s2 —
deciding depth −1, OPTIMISER-form depth −1.00014
(the worst audited point's D3n ≈ −1.4e-4), E2 bulk
ratio 0.93, E2 edge ratio ~1.0 (Amendment 1, fact
2). Basins A and B ended at optimiser depth
−1.00221 (E2 bulk 0.78) and −1.00050 (E2 bulk
0.42).

SIGMA-FREE LINE (stage 2b, A_sig clamped to 0, E2
identically satisfied; 4 banked segments from the
two best sigma-on thetas): best sfC_s1 — deciding
depth −1, optimiser depth −1.00025, E2 = 0 exactly.

THE TIE IS A MEASUREMENT: at macro widths, in the
searched basins, the sigma sector buys ~1e-4 of
worst-point D3n (−1.00014 vs −1.00025) at the price
of an E2 bulk residual of 0.93 against a 1e-3 bar.
The chi sector plus (a, m, S) carry essentially all
of what the family achieves; sigma's marginal
carrying is ~nil here. Every basin stalls with the
worst point JUST non-Type-I (worst D3n between
−1e-4 and −3e-3) — within ~1e-4 of a Type-I-complete
design on the coarse grid, but not across it, and
the deciding depth is therefore still −1.

THE EPIGRAPH POLISH (stage 2c, the charge's
gradient polish) WAS NOT COMPLETED: attempt 1 set
the epigraph variable's bounds on the wrong scale
([−0.01, 0.01] against depths at −1.000x) and
terminated at a corner — its row in
p1015_stage2c.json is superseded on its face;
attempt 2, correctly bounded, was killed by the
screens cap guard mid-run (its charge rate is the
price basis below). The maximin's Jacobian-driven
verdict on this landscape therefore does not exist
yet.

## 7. Diagnostics (d-a)–(d-c) — state

(d-a) POINTWISE PROBE: no valid measurement. The
first r = 3.5 run used Nelder–Mead's default simplex
(microscopic steps in the zero-valued jet
coordinates — I-1015-4) and returned its own start
point (whose read is itself a datum: a generic macro
jet point at r = 3.5 — m = 0.7, S = 1.05, S2 = −0.5,
chi = 1 — is non-Type-I at beta = 1 in all 26
directions with D3n ≈ −1e-5). The fixed-simplex
probe at r = 6 was killed by the cap guard before
banking. Whether pointwise capacity at macro widths
is fat (binder = the global landscape) or ~1e-4
(binder = pointwise capacity under 944's rule) is
THE open question of this phase, and it is priced
below.
(d-b) WIDTH ARM: not run.
(d-c) ABLATIONS: ablate_sigma is measured by the
sigma-free line (the tie above). ablate_chi not
run.

## 8. Verdict: D3 — INCOMPLETE

No member banks (no D1): nothing carries — the best
deciding depth is −1 on the coarse design grid.
The family is NOT declared bounded (no D2): the
binder cannot be honestly named, because the two
instruments that would name it — the epigraph
polish and the pointwise probe — were not
completed, and the search that did run (8 NM
segments, 2 lines) stalls uniformly at ~1e-4 from
the Type-I boundary, a stall consistent with either
a capacity wall or a landscape wall.

WHAT STANDS COMPLETE: the registration and its
instruments (stage 0, diff 0.0 against the banked
routes — the one-piece evaluation route is exact);
Amendment 1's E2 anatomy and amended standard (a
theorem-level deliverable: the atlas-sup E2 bar is
unattainable for any localised sigma, in any
family); the sigma-free/sigma-on tie; and the
measured stall scale (~1e-4 in worst-point D3n) of
macro-smooth one-piece designs under Nelder–Mead.

REMAINDER, PRICED (from measured charge rates;
screens at 100 points each): a correctly-bounded
epigraph polish ≈ 26k screens per full-grid run
(budget by CHARGED evals — least_squares' reported
nfev undercounts them ~14× with a numerical
Jacobian, I-1015-5); the fixed-simplex pointwise
probe ≈ 1–2.2k screens per radius (3 radii
sufficient); the width arm ≈ 13k screens; the
ablate_chi arm ≈ 13k screens; medium-grid
(110 radii, full dirs) verification/polish of the
best design ≈ 57k screens per 1,000 evals. Total
remainder ≈ 120–150k screens — a fresh allocation
of about this phase's size, or the laptop pool
(the pool route was attempted once and timed out
on an approval; not retried). With the polish and
the probe landed, the phase resolves to D1 (if the
polish crosses and the medium grid + acceptance
hold) or D2 with the binder named by (d-a)/(d-b).

## 9. Incidents and accounting notes

- I-1015-1 (spend mirroring): a route-benchmark run
  during setup charged 16,640 f64 points in-process
  but exited without mirroring. Folded into the
  I-1015-3 reconstruction. No deciding read is
  affected.
- I-1015-2 (registration count): the "21 numbers"
  slip of section 2; the family is 19 parameters
  as tabled.
- I-1015-3 (spend accounting bug): the spend loader
  treated each line's PROJECTED screens total as a
  raw count, compounding ceil(points/100) at every
  process restart and overstating the spend (the
  guard fired early on the inflated figure). Fixed:
  raw counts are now stored and the projection is
  computed on read; the cumulative was reconstructed
  from the file's own per-stage point deltas plus
  ~116,564 points of estimated unmirrored charges
  (benchmark, diagnostics, killed runs), appended
  as the correction_I-1015-3 line. Final recorded
  state: 198,962 of 200,000 screens (the guard-killed
  final probe's in-flight charges, ≤ ~1,038 screens
  and refused at the cap by construction, are
  unmirrored), refined 4, cert_refined 0, audits 0.
- I-1015-4 (optimiser setup failures, one family):
  (i) optimising the DECIDING depth directly — its
  flat −1 plateau starves a derivative-free search
  (fixed by the optimiser-form fold, Amendment 1.4);
  (ii) Nelder–Mead's default simplex is microscopic
  in zero-valued coordinates (fixed by box-scaled
  custom simplexes; the stage-1 probe's first
  r = 3.5 row is a casualty, superseded);
  (iii) the first epigraph polish bounded its t
  variable on the wrong scale (row superseded on
  its face in p1015_stage2c.json).
- I-1015-5 (least_squares nfev undercounts charged
  evals ~14× with a numerical Jacobian — measured:
  1,058 charged vs 74 reported). Budget epigraph
  work by charged evals.
- I-1015-6 (VM restart): the ~2 h VM restart cycle
  killed one unbanked stage-2 run; the segmented
  relaunch (banking per segment) is the mitigation
  and worked thereafter. A laptop-pool attempt
  timed out on an approval and was not retried.
