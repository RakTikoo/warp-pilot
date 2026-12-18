# Phase 1019 — THE ONE-PIECE LANDSCAPE — MEMO

Charge: ledger entry 2084 (phase 1017's priced
remainder + the parent's discriminator arm).
Family inherited unchanged from 1015/1017 (build
form p1015-onepiece-global; 19 parameters;
Amendment 1 in force). Epigraph-only throughout
(the NM cost law, I-1017-4: no Nelder-Mead
anywhere). NO ledger append was made by this phase.

## VERDICT: D2 — THE ONE-PIECE FAMILY IS BOUNDED
## BY ITS LANDSCAPE

The pre-registered fork (entry 2084) is met on its
D2 side exactly: arms (1)-(4), the overlap restart,
and the discriminator ALL stall at the plateau; no
arm carries (deciding depth is −1 for every
candidate on every grid); the acceptance (6) was
not triggered and no member banks. The binder is
the global landscape / family structure (d-d),
promoted by this phase from elimination grade
(1017) to TRAJECTORY grade: the restart's
trajectory, the width arm's unused relaxation, the
ablations, and the discriminator's unused knots
are the trajectory evidence. Sharper form, below.

## Entry controls (stage 0) — ALL PASS, exact

- EC-C: p1019_lib's derivs vs p1017_lib's: diff
  0.0 (g, dg, d2) — the copy is faithful.
- EC-A: 982's doorway read through the family
  route vs the true-frame banked route: D3 sign
  26/26, Type-I agree, margin max diff 0.0.
- EC-1: polish_sfC dense reproduced: depth_opt_min
  −1.000000028960186 (diff 0.0); worst D3n
  −2.8960185958239895e-08 at r = 4.450973929
  (banked: −2.896019e-8 at 4.4510, its rounding).
- EC-2: polish_sfB coarse reproduced:
  depth_opt_min −1.000000000000036 (diff 0.0).
- NEW READ (labelled, not a control): polish_sfB
  dense — depth_opt_min −1.0000000000000415 (worst
  D3n −4.15e-14 at the inner edge r = 0.8656185899).
  sfB had no banked dense read in 1017; it does now.
- EC-D (at arm (5)): profile_jets2 at extra = 0 vs
  profile_jets: diff 0.0 on all 15 jets.

## (1) The ablate-chi pair — chi carries dust-scale
## depth only (diagnostic (d-c) measured)

Base: polish_sfB (A_chi = 2.8855).
- DIRECT (A_chi = 0, no re-optimisation), coarse:
  depth_opt −1.000000000000036 — IDENTICAL to the
  base. The coarse binding point lies outside the
  chi bump's support (4.50, 9.93), so the ablation
  is a no-op there.
- RE-OPTIMISED (A_chi eliminated at 0; 903 charged
  evals): the polish never moved the seed — every
  segment's best is the seed point itself.
- DENSE (repaired verify): depth_opt
  −1.0000000000002129, worst D3n −2.13e-13 at
  r = 5.2010 — INSIDE chi's support, at a
  non-coarse radius. So chi's carrying is real on
  the dense grid but dust-scale: removing it
  worsens the dense worst point ~5x (from sfB's
  −4.15e-14), and the chi-free polish cannot
  recover even that. Attribution: chi is a
  contributor at the 1e-13 scale, not the carrier
  of the family's depth; (a, m, S) set the plateau.

## (2) The width arm — the relaxation is unused;
## (d-b) does not bind

polish_sfB re-polished with width lower bounds
0.5 -> 0.3 (900 charged evals): coarse depth_opt
−1.0000000000000011 (worst D3n −1.1e-15), dense
the same (−1.0000000000000011, worst at the inner
edge r = 0.8656185899). The optimiser never used
the relaxed floor: every width stayed >= 0.91
(W_S = 0.9086 the smallest). Widening the allowed
narrowness moved the plateau by a factor ~30
(−3.6e-14 -> −1.1e-15) and did not cross it. The
width clause is acquitted as the binder.

## (3) The overlap restart, epigraph-only — stalls
## at the plateau (the (d-d) trajectory evidence)

1017's capacity-overlap seed banked by direct
read: depth_opt −1.0000041065265985 (worst D3n
−4.11e-6 — reproduces 1017's recorded seed read).
Epigraph polish (1,203 charged evals): improves to
−1.0000000164609368 and plateaus (segments move at
1e-15). Dense: −1.0000000203101831 (worst D3n
−2.03e-8 at r = 4.3510). A seed built BY HAND to
put capacity under the S tail, continued with the
cheap instrument, lands on the same plateau as
every other basin. The stall is not the search
trajectory.

## (4) The sigma-on polish — the tie confirmed
## from the other side

The LABELLED RECONSTRUCTION (I-1017-1): sfC_s1
with A_sig freed at 0.25. Seed: depth_opt
−1.0000920422910724, E2 bulk 0.9952. The polish
(638 charged evals, E2 bulk hinge at weight 20)
is immobile: depth_opt −1.0000920422729969, E2
bulk still 0.9952 against the 1e-3 bar. Dense:
−1.0001457365001267. Sigma-on is worse than
sigma-free by ~10 orders of magnitude at the
plateau AND fails the Amendment-1 bulk bar by
~1000x. 1015's measured tie (sigma buys ~1e-4 at
a heavy E2 price) is superseded by this: at the
polished plateau, sigma buys nothing at all.

## (5) The discriminator — the plateau holds with
## the knots doubled, and the knots go unused

Trigger fired (stage 3 stalled: final depth_dec
−1, best depth_opt −1.0000000164609368, inside the
registered plateau band). The enlarged family
(35 parameters; second plateau for S and m,
second bump for a and chi; width clause
UNCHANGED), seeded from the best banked candidate
(the width-arm theta, coarse −1.0000000000000011)
padded with zeros, polished epigraph-only (1,202
charged evals): coarse depth_opt
−1.0000000000000002; DENSE depth_opt
−1.0000000000000002 (worst D3n −2e-16 at
r = 1.4906185899). It does NOT cross.

The anatomy is the verdict's core: the second
features were offered and DECLINED. Final extra
amplitudes: S_p2 = 1.0e-10, M2 = 1.0e-10,
A_chi2 = −1.5e-08, A_a2 = 4.8e-04 — all inert;
the tightening from −1.1e-15 to −2e-16 came from
continued polishing of the BASE 19 block (max
change 0.167) inside the enlarged space. Doubling
the parameterisation bought nothing the base
polish did not already have. The binder was NOT
parameterisation.

## The mp diagnostic (one point; not an
## acceptance step)

The best 19-parameter candidate's (width arm)
worst point — r = 0.8656185899, beta = 1, dir 3,
SET scale s = 6.2e-09 — adjudicated through the
phase's mp route (dps 50; 1 refined): Type-I
FALSE, D3n = −1.2211756643336993e-15, agreeing
with the f64 read (−1.2211756643337009e-15) to
13 significant figures. The plateau's negative
sign at its best point is REAL, not float64
noise: the family's depth supremum is strictly
below zero. (Scope: one point, the f64-worst
direction of the best candidate; it decides that
point's sign, not a design's standing. The
discriminator candidate is not mp-adjudicable —
jets_mp implements the 19-parameter jets only;
recorded as a scope note.)

## The D2 statement

THE FAMILY'S MEASURED BEST: deciding depth −1
for every candidate. Best optimiser depths
(dense grid): −1.0000000000000002 (discriminator,
35 par) / −1.0000000000000011 (width arm, 19 par)
/ −1.0000000000000415 (polish_sfB) /
−1.000000028960186 (polish_sfC).

THE BINDER: the global landscape / the family's
global structure (d-d), at trajectory grade.
Every diagnostic is now measured: (d-a) pointwise
capacity ACQUITTED (1017's probe: fat feasible
jets at every worst address); (d-b) the width
clause ACQUITTED (the 0.3 relaxation unused, the
plateau unmoved in kind); (d-c) sector carrying
MEASURED (chi: dust-scale, ~1e-13; sigma:
negative value at an E2 price of ~1000x the bar);
(d-d) CONFIRMED by trajectory (a hand-built
capacity-overlap seed stalls at the same plateau;
doubled knots go unused). The pattern across the
whole campaign (1015: −2.5e-4; 1017: −3.6e-14;
this phase: −1.1e-15, then −2e-16) is one
phenomenon: the optimiser can shrink the deficit
without apparent limit, but the sign never flips,
in any basin, seed, width regime, sector mix, or
parameterisation tried. The binding points are
C-infinity tail/edge points where S'' != 0 rides
on dust-scale capacity (SET scale ~1e-9 at the
mp-adjudicated point) — 944's mechanism at dust
scale — and the global profiles cannot place the
probe's fat witness jets at those radii while
remaining one global design. The family's
maximin depth has supremum strictly below 0
(mp-verified at the best point), approached
asymptotically: THE ONE-PIECE FAMILY, AND ITS
DOUBLED-KNOT ENLARGEMENT, ARE BOUNDED BY THEIR
LANDSCAPE. Scope: this family at the registered
widths and bounds (and its section-2 enlargement)
— not the separation classes in general.

## Incidents

- **I-1019-1** (the verify instrument): the f64
  D3n normalisation UNDERFLOWS where the SET
  block scale s < ~1e-77 (s**4 leaves the float64
  range), returning NaN — first hit at
  r = 5.2406185899, beta = 0, s = 9.6e-199 for
  the ablated candidate (a physically vacuum
  point: the a-bump's C-infinity tail, a2 ~
  −2.4e-197). The stages 1-3 in-chain dense
  verifies printed NaN headline depths. Repair:
  p1019_verify.anatomy is NaN-aware in the 965
  sense — a NaN at s < 1e-30 (the mp route's own
  vacuum threshold) is a vacuum-underflow artefact
  and excluded; a NaN at s >= 1e-30 would be
  decided-bad (observed count: 0 in every
  repaired verify; vacuum-underflow counts 26 /
  104 / 52 / 52 / 0 across the five candidates).
  The stages 1-3 verifies were re-run under the
  repaired module and are banked as the
  *_repaired rows in p1019_verify.json; the
  pre-repair NaN rows stand above them in the
  same file, superseded. (The defect is inherited
  from the 1015/1017 instrument lineage; 1017's
  verify never hit an underflow radius.)
- No cap incident: the guard never fired; no
  stage was cap-killed. All arms completed
  inside their charged-eval budgets (the width
  and discriminator polishes ended on BudgetDone
  with the best-so-far banked, as designed).

## Spend

Caps: 200 audits / 200,000 screens / 20,000
refined + certificate governor 15,500.
Final: audits 0, screens 136,909, refined 1,
cert_refined 0. Per-arm charged evals: ablate-chi
903, width 902, restart 1,203 (+1 seed read),
sigma-on 638 (+1 seed read), discriminator 1,202;
entry controls and verifies ~9.5k screens; the
mp diagnostic 1 refined.

## What did not run

The acceptance (6) — no arm carried, so A1-A6
were not triggered, the certificate governor is
untouched, and no member record exists. Nothing
is priced as a remainder: the fork was
pre-registered and both its arms are decided.
Within this family there is nothing left to
price; a successor would have to change the
family (a different global basis or a different
carrier), which is a new charge, not a remainder.
