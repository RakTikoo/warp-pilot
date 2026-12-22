# Phase 1134 — TOR-HD standalone: build and screen — MEMO

Verdict: **T2 at construction depth.** The toroidal screen
route was priced and fits the caps (T3 does not trigger);
the mp toroidal route was built and validated; the
construction was run at both feasible settings inside
1004's record envelope; **no constructed state passed the
finalist assessment at either setting, so no screenable
candidate exists and the C1/C2 screen never ran** (the
registration's registered branch for exactly this case).

## Stage 0 — route pricing (T3 decided)

Scoped total = adaptation 0 / 100 / 300 + construction
180 / 85,000 / 5,000 (1004's record price) + screen
1 / 40 / 500 = **181 audits / 85,140 screens / 5,800
refined vs caps 200 / 120,000 / 20,000 — fits on every
line.** Conservative bound (toroidal bank read at full
987 coverage, 720 cells × 21 refined): total refined
≈ 19,500 — also fits. The toroidal bank: 720 cell
definitions over (h, φ) mirroring 987's bank (shell_sec
200, tube_band 80, front 80), certificate reads per
986's protocol (SAFETY = 2.0) only where the screen
reads.

Entry controls at stage 0 — all pass: EC-A (943's
C1-pass / C2-fail re-derived from 1119's primary
records, reach_ratio exactly 0.0, deciding D spend
exactly 0.0, material R_surr ≈ 1.0645e-13); EC-B
(1004's TOR-HD deciding reads reproduced at diff 0.0:
q=2 min D3(1) 6.410290819405098, worst margin
+0.003757303963554115; q=5 6.741147954440439,
+0.0037963593239842552); EC-D(i) (profile engine at
h=0 bit-identical to 1004's engine, diff 0.0); EC-F
opening hashes recorded.

## The named debt — carried as registered

The flat-jet allowance spans 177.1 of the required
|S″| span 10,136.58 (57.2×). Disposition, on the
registration's face and honoured throughout: the
allowance is a construction input, never a screen
adjustment. The candidate family was built with the
member's UNFLATTENED S-jet (transplant carries
(S0, S1, S2) exactly; S2 at the door =
20.06781572790687; ds1 = ds2 = 0; no allowance added
to any bar, target or guard). The debt is not what
failed — the construction failed on the DEC leg.

## Stage 1 — the mp toroidal route (built, validated)

`p1134_mp.py`: an mpmath (dps 50) twin of 1004's
chain-rule jet engine for the toroidal class plus the
profile composition, Einstein tensor from the derivs
at mp, the TRUE adapted frame at mp, margins via
p906_lib.margins_mp_from_that, D3n via p944_lib's
block/cubic-discriminant mp legs (the sound lineage;
the retired that_mp962/that_mp980 never called), and
986's cell certificate transcribed over (h, φ)
(21 refined per cell read). EC-C: 112 mp reads at the
primary jets agree with the f64 engine (D3n relative
≤ 5.6e-08; signs agree everywhere). EC-D(ii): the
f64 profile engine cross-checked against the mp
route's independent analytic derivs at 6 off-address
points — max relative Einstein-tensor difference
3.47e-07. **Incident I-1134-1** (on the registration's
face, amended in place in the I-1004-1 form): the
original 1e-6-relative / 1e-7 bars convicted the mp
route for the F64 engine's own roundoff — localised
to d2 components that cancel O(1e3) terms to O(1e-3)
(f64 abs noise 1.9e-07 at scale 1741.8, while g agrees
at 6.7e-16 and dg at 3.6e-14). The bars were re-formed
against the f64 noise floor; the mp side is the
accurate side and every deciding read of the phase is
mp-side, so no deciding read was weakened.

## Stage 2 — the construction (both settings, 4+ rounds)

Family (1004's form): σ spline on 9 knots over
h ∈ [−0.6, 0.6], σ(0) = 0, |σ| ≤ 3; host perts
(da1, da2, dpsi1) constant in h in 1004's primary-arm
boxes; host fields = the transplant's Taylor fields
with the UNFLATTENED S-jet. Objective: 954's scan
objective in profile form (maximise min D3(1) over
the design lattice, penalised 100× the EC violation
at β ∈ {0, 1}), DE + polish, seeded at the 1004
winning jet.

- q=5, round 1 (60 gens): seed violation −42,475 →
  worst −0.1271 on the 5-level design lattice.
  Round 2 (focused, stopped at gen 12, I-1134-2):
  −0.1039. **Finalist: FAIL, worst −34.4853**
  (min D3(1) +2.27e-16, Type-I ok; address sweep
  worst −0.0910 at β=1).
- q=2, round 1 (60 gens + polish): worst −0.0753 on
  the 5-level lattice. Round 2 (focused): frozen at
  −0.0750, stopped at gen 9. **Finalist of the
  5-level state: FAIL, worst −13.2402, min D3(1)
  −0.00234, Type-I FAILS** (address sweep worst
  −0.0577 at β=1).
- q=2, round 3 (the design lattice corrected to the
  full 9 levels — the 5-level sublattice had left the
  intermediate knots unconstrained, which is where
  the −13.24/−34.49 live): −13.24 → −3.9711 in 12
  generations, then the resumed round froze at the
  incumbent for 11 generations (I-1134-3) and was
  stopped. **Finalist of the round-3 incumbent:
  FAIL, worst −3.9711, min D3(1) −2.0350, Type-I
  FAILS.**

## Anatomy (1119's terms: which leg, at what margin)

Two walls, both DEC-led at the tube's side azimuths
(φ = 0, π):

1. **The on-level plateau.** On the design levels the
   worst margin converges to −0.075 (q=2) / −0.104
   (q=5) and freezes there across two mutation
   regimes and 132+ generations. The binding leg is
   DEC at φ ∈ {0, π} at every off-address level,
   while the address itself is nearly clean
   (−0.058/−0.091 at β=1): 1004's jet-level
   feasibility does not extend to a profile in this
   family.
2. **The between-levels curvature wall.** On the
   full lattice the failure deepens by two orders
   (−13.24/−34.49 for the 5-level designs; −3.97 for
   the best 9-level incumbent, which also loses
   Type-I at β=1 at every level). Driver: the σ
   spline's curvature σ″(h) excursions (±70…270)
   from knot-value oscillation. In the round-3
   incumbent the failure concentrates in the central
   band |h| ≤ 0.3 (DEC −3.76…−3.97 at β=0, φ ∈
   {0, π}); the outer levels are nearly clean at
   β=0 (−0.006…−0.034, SEC binding).

## Incidents

- I-1134-1: EC-C/EC-D(ii) bar forms amended at
  stage 1 (above).
- I-1134-2: q=5 round-2 DE externally SIGTERM-killed
  after banking gen 12; banked-final protocol
  followed; no deciding read lost.
- I-1134-3: q=2 round-3 DE externally SIGTERM-killed
  after banking gen 12; resumed from the banked
  best-x with the seed control reproducing the banked
  objective at diff 0.0; frozen incumbent stopped by
  the coordinator at gen 11 of the resume.

## Spend

Final: **9 audits / 67,879 screens / 112 refined**
against caps 200 / 120,000 / 20,000 and against the
scoped total 181 / 85,140 / 5,800 (the screen's
1 / 40 / 500 and most of the construction envelope
unspent — the construction failed inside 1004's
85,000-screen envelope: 67,879 total screens
including all stages). EC-F: all 8 foreign spend
files byte-identical at close.

## Reopening condition (for the register)

A TOR-HD construction form whose σ curvature is
controlled between knots — e.g. a jet-parameterised
profile carrying (σ, σ′, σ″) coherently per level,
or host-jet profiles freed in h — posed as its own
scoping. Any successor must answer at stage 0: the
on-level DEC plateau (−0.075…−0.13) and the
between-knots curvature wall (best full-lattice
−3.97). No Gate-70 successor is priced on this base.
