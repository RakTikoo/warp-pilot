# PHASE 946 — THE COUPLED TRANSITION SCOPING

VERDICT: **C2 — THE COUPLING IS BOUNDED TOO.**

Base: 943's terminal member (state_comp940() through
build940; canon-equal to p943_member_carried.json,
verified at Stage 0). Zone: the doorway transition,
span [4.16, 4.76] covering both sub-ramps
([4.28, 4.3006185899] and [4.6806185899, 4.6875]),
the shelf, and the zone's three decided radii.
Entry controls all reproduced: 944's R_MID / R_IRR
margins at diff 0.0; the doorway anatomy jet and rest
SET against 944's banked mp record (max abs diff
2.3e-11, the spline-derivative scale); the decided
26/26 at r = 4.2906185899 at both scopes; the
in-process shell record and eig statistic against
940's banked records at diff 0.0 at both spacings
(eig min 8.539029203920475e-08, h0.01875). The
vectorised D3 batch route was validated against
944's d3_f64 on 520 points: 0 sign disagreements,
worst relative diff 2.8e-13. Spend: 22 / 60 audits,
11,962 / 15,000 screens, 520 / 2,000 refined — all
inside caps. DESK: NO DATA CONTACT.

## 1. THE CAPACITY LEVER'S RANGE (measured)

Jet lever arms at the anatomy point
r = 4.2906185899, dir 0 (944's jet machinery, exact
form; the rest SET is (rho, p_r, p_t) with
rho = 5.7677e-07, p_r ~ 0, p_t = 4.54e-11;
base D3(beta=1) = -3.0901e-05):

- d(rho)/d(m1) = +4.3227e-03 (= 1/(4 pi r^2), exact);
  d(p_t)/d(m1) = -2.1613e-03 (the family's slaving:
  raising m' at fixed a costs p_t half the rho gain);
  net capacity arm +2.1613e-03 per unit m1.
- d(p_t)/d(a2) = +3.9788e-02 (= 1/(8 pi)); a2 does
  not touch rho or p_r. The strongest capacity arm.
- d(p_r)/d(a1) = +1.8547e-02, d(p_t)/d(a1)
  = +9.2723e-03. m2 is inert (all arms ~ 0).
- D3 arms: dD3/d(a2) = +5.94e-06, dD3/d(a1)
  = +6.45e-06, dD3/d(m1) = -1.23e-05,
  dD3/d(s2) = -8.22e-05 (the S-side, 944's lever).

THE RANGE, in the three forms the brief names:

(a) CAPACITY ITSELF IS NOT THE BIND. On the measured
(da2, dm1) jet grid, DEC-feasible capacity
rho + p_u reaches 1.2280 at (da2=20, dm1=200)
(DEC margin +0.5010) — a factor 2.13e6 over the
base 5.7681e-07, nominally closing 944's measured
shortfall factor (4e5-2.5e6) on the capacity axis.
At that same jet D3(beta=1, dir 0) = -1.80e+02.
The m-jet buys the capacity and destroys the
criterion with it: dm1's D3 damage is negative at
every amplitude and superlinear (dm1 = 5: D3
-1.71e-04; 15: -1.92e-03; 30: -2.16e-02; 61.4:
-5.14e-01; 100: -5.95; 200: -2.53e+02), through
the u1 / B1 couplings of the boosted in-plane
block — the (a, m)-coupled flux 944 measured at
shelf interiors (|W| ~ 3.5e-07 at host jets) is
the same coupling at O(1) amplitude. Every
DEC-feasible nonzero (a, m) jet perturbation on
the grid has D3 strictly worse than the
unperturbed jet; the DEC-feasible set's D3
supremum at this point is the base jet itself.

(b) THE a-CURVATURE LEVER IS DEC-BOUND AT THE
POINT. da2 alone crosses D3 = 0 at da2 ~ 4.6
(D3: -1.86e-05 at 2, +2.53e-06 at 5, +4.55e-05
at 10 — a genuine crossing, normalised D3
+1.1e-02 at da2 = 10), but p_t = 0.0398 * da2
puts the DEC margin at -0.184 at the crossing
(rho - p_t, the audit's DEC form, verified in
wa_auditor.margins_from_that: dec = min(rho,
rho - max|p_i|)). Covering with dm1 re-enters
(a): at the DEC boundary (dm1 ~ 6.14 * da2) D3
is -1.5e-03 at the smallest grid point (2, 15)
and falls monotonically outward.

(c) THE LAPSE LEVER IS A SCALE COLLAPSE, NOT AN
APPROACH. da0 (the redshift value) drives the
raw D3 to 0 from below (-6.30e-09 at da0 = 3,
-3.86e-27 at da0 = 10) while im_over_scale stays
0.99-1.00 at every amplitude at all three zone
points: the in-plane block's scale collapses
with the flux and the pair stays maximally
complex. It never reaches Type-I. At profile
level its edges are DEC-fatal through the a''
lobes at any width tried (plateau ladder:
DEC margin -31.7 at Delta_a = 0.5, -195.7 at
2.0, over the span at beta = 0).

Profile ladders (frozen designs, span reads at
0.01 spacing, 26 dirs): the m-step cover
(Am = 1.0, rise [4.22, 4.36]) raises the anatomy
capacity to 2.74e-02 (x47,500) and the span D3n
minimum worsens (-1.64e-02, argmin at the anatomy
point); the a-tent x m-step diagonal is worse
than base at every rung on D3n and on the span
EC margins. The widening ladder (both sub-ramps
redrawn in the C2 q5 form from the pre-shelf
profile, frozen (a, m)): the span's worst
normalised discriminant is -8.2e-03 .. -1.09e-02
at every width pair (ell, ell_r) from
(0.0206, 0.0069) to (0.48, 0.168) — the worst
point relocates (4.69 -> 4.29 -> 4.68 -> 4.66 ->
4.16 -> 4.62), the deficit does not move. The
transition's (Delta_S, endpoint jets) fix it.

## 2. THE COUPLED WRITE (the design loop)

Nelder-Mead over 8 parameters (ell, ell_r, the
a-tent (Aa, c_a, h_a), the m-step Am, the lapse
plateau (Da, edge)), 136 evaluations, objective
J = min(D3n over the span, the EC margins over
the span at beta in {0, 1}). Best attained:
J = -7.3919e-03 (base member: -8.9270e-03), at
(ell = 0.0217, ell_r = 0.0069, Aa = 1.47e-05,
Am = 0, Da = 0) — the optimiser drives every
(a, m) lever to zero and keeps a near-base
redraw: the levers' marginal value at the
frontier is negative in all directions tried.
Dense verification of that state (0.002 spacing)
finds D3n_min = -1.2900e-02 at r = 4.684,
dir 19 (the design sample under-resolved the
right sub-ramp) and span EC minima already
negative (nec/wec/dec -2.72e-03 at beta = 0;
rho_min -2.23e-05 at beta = 1). No constructed
state satisfies D3 >= 0 at every interior point
at beta = 1 with the EC faces holding. The
carriage is not posable; nothing is banked as a
member.

## 3. THE ZONE'S OTHER LEGS (read in full)

Locality of every custom builder verified: grid
values outside [4.16, 4.76] identical at diff
0.0; the rest jets at r = 4.0 and at the
downstream probes 12.5406185899 / 24.1906185899
identical at diff 0.0.

THE DECIDING BATTERY (943's form; in-process
shell record) — terminal member (banked) / the
best Stage-2 state / the strongest capacity rung
(B-top: tent 1.5e-03 + m-step 1.0):

- gate Tier M: +2.1117e-07 / -4.7489e-03 /
  -1.5251e-01
- beta1 Tier M: +8.3154e-08 / +8.3154e-08
  (unchanged — set elsewhere) / -5.4725e-04
- dense refined (gate / beta1): 1.0 / 1.0 ->
  0.840 / 0.838 -> 0.837 / 0.820
- floors924: holds, spent [] -> spent
  [F3, F5, F8, F9] -> spent [F1, F2, F3, F5, F6,
  F7, F8, F9, F10] (nine of ten)
- eig clause: clears -> clears -> FAILS
- shell_worse: +8.55e-08 / +8.64e-09 / -2.6520e-03
- gate map bad: 0 / 26 / 70
- anatomy beta1 debt: 26 at 1 radius / 28 at 2 /
  372 at 22 radii

Even the mildest redraw in a foreign blend form
spends the refined floors and the gate Tier M
(the member's refined leg was tuned to exactly
1.0 in the lineage's sigma form); the strongest
capacity rung spends effectively every face —
the m-step's +1.0 offset rides over the whole
downstream member (u shifts 2/r), which is the
full-face price of the capacity lever at
profile level.

THE ZONE RECOUNT on the best Stage-2 state
(FD scans both families, both scopes; fresh
exact at every flagged zone radius): gate scope
decided 74 -> 52 (the right tail radius
4.6906185899 cleared, 26 -> 0 in decided form);
beta1 scope decided 78 -> 78 — the right tail
clears (26 -> 0) and irr 4.350973929, clean on
the seed (FD 0), is decided 26/26 genuine on
the redrawn state (FD flagged only 3; the exact
instrument governs at the stencil-straddle
address). The zone's beta1 total is invariant
under the redraw: relocation inside the zone.

## 4. THE BOUND, NAMED

944's design rule stands and its successor is
decided: the coupled write is bounded too, by
three measured mechanisms, not one:

(i) the capacity jet is criterion-negative —
at beta = 1 the exact discriminant's response
to m1 is negative and superlinear (the m-jet's
own flux coupling), so the capacity form of
944's shortfall, though closable on paper
(x2.13e6 DEC-feasible), buys a worse criterion
at every point of the feasible set;
(ii) the curvature jet is DEC-bound — a2's
D3 crossing sits at DEC deficit ~ 0.18, and
the DEC-feasible cone's D3 supremum is the
unperturbed jet;
(iii) the lapse jet is a scale collapse —
D3 -> 0- at im_over_scale ~ 1, never Type-I,
and DEC-fatal at its profile edges.

THE REMAINDER: the shortfall is no longer a
factor. In the normalised form the best
attained frontier is D3n ~ -7.4e-03 on the
design sample (-1.29e-02 dense) against the
required 0, with the EC faces holding only at
the unperturbed member. What a successor must
change is the transition's ENDPOINT JETS — the
(a, m) neighbourhood the transition joins
(this member's doorway sits in its most
vacuum-like region: m1 = 1.33e-04, rho =
5.77e-07) — or the transition's Delta_S (the
shelf level itself, a state change), or the
pose (the registered path-of-shapes fallback).
A local (a, m, S) co-variation on this member,
in the classes measured, does not reach it.

Reopening conditions, on the record: (1) a
host whose doorway neighbourhood carries
m1 / rho at shell-interior scale (a different
member, not a write on this one); (2) a
transition class whose endpoint jets are
themselves design variables (the host
co-designed with the transition, priced as a
rebuild); (3) Rakshit's standards ruling
revisited (the fallback form). None is charged
by this phase.

## Files

- work/p946_registration.md — E-946-1..7, filed
  before any deciding read.
- work/p946_lib.py, p946_stage0.py (entry),
  p946_stage0b.py (batch validation),
  p946_stage1a.py / 1a2 / 1a3 / 1a4 / 1a5 (jet
  response, feasibility map, value levers,
  zone probes, lapse asymptote), p946_stage1b.py
  (profile ladders), p946_stage2.py (design
  loop), p946_stage3a.py / 3b.py (battery,
  recount).
- results/p946_entry.json, p946_d3batch_
  validation.json, p946_stage1a_jet_response
  .json, p946_stage1a2_jet_map.json,
  p946_stage1a3_value_levers.json,
  p946_stage1a4_probes.json, p946_stage1a5_
  asymptote.json, p946_stage1b_ladders.json,
  p946_stage2_design.json (136-evaluation
  history), p946_stage3a_best.json,
  p946_stage3b_price_recount.json, the
  per-radius exact records, p946_spend.json,
  p946_memo.md, p946_verdict.json.

NO ledger append. DESK: NO DATA CONTACT.
