# Phase 975 — THE SLAVED LAPSE EDGE (958's reopening, scoping depth)

**VERDICT: S2 — THE CORRIDOR STAYS EMPTY.**

The slaved edge was built exactly as charged: in a builder of
968's repaired kind, the lapse write's edges are generated from
the local slaving field of the written (a, m) state (the
deviation-carrier construction applied to the write — one
localised mass bump/dip produces the edge; the lapse is the
slaving antiderivative of the total mass, never an independent
spline). The carrier is exonerated twice (entry control EC(c);
the deciding states' self-consistency). What fails is the
field: on this host the slaving field a1s = m/(r(r−2m)) never
exceeds ≈ 0.031 (the host's compactness is 2m/r ≤ 0.55), so a
single slaved edge carries Δa ≲ a1s × width ≲ 0.17 no matter
the carrier — against the plateau step Δa ≥ 15.29 that 958's
crossing requires. Best deliverable (rest fence, baseline-
relative): |Δa*| = 0.0659, a factor ≈ 232 short; the largest
admissible dose at the best placement reaches |Δa| = 0.167
(a factor ≈ 92 short) and fails the fence by −6.5e-04. Even
the best deliverable state fails the β=1 read inside its own
transition (mp-decided). The bound is DENSITY-BOUND (the
field's strength at the edge address), not representation-
bound. 958's C2 stands; its reopening is discharged.

DESK: NO DATA CONTACT.

Registration: phase975/work/p975_registration.md (E-975-1..9,
amendments A-975-1 spend re-plan, A-975-2 baseline-relative
sweep deliverable; both filed before the reads they govern).

## Entry controls (E-975-3) — ALL PASS

- EC(a) REPRODUCTION, diff 0.0: 958's banked v9 state through
  span_read reproduces the span worst +7.042045589803113e-14
  at r = 4.5406185899; rest_fence on [18.90625, 19.90625]
  reproduces the fence worst −0.7597021946507111 at
  r = 19.40625.
- EC(b) REPRODUCTION: 957's banked joint_pass_jet through
  joint_read_jet — max diff 4.16e-16 over the five margins,
  Type-I 26/26.
- EC(c) COMPARISON: the slaved host (968's route, generalised
  into the write carrier A[M]) against the banked host on a
  stratified sample of 1,491 builder-grid radii across the
  placements' union: max |Δa1| = 1.14e-11 (bar 2e-10),
  max |Δa2| = 1.06e-08 (bar 1e-7), Δ(m, m1, m2, S, s1, s2)
  = 0.0 exactly above R_in. The slaved host's rest worst is
  ≥ the banked host's at every named address (VAC −7.5e-59
  vs −4.6e-10; FLANK −4.7e-70 vs −8.5e-10; SHELF +1.8e-18
  vs −1.1e-10; DENS/FAR equal to ~1e-9 relative) — the
  carrier swap also removes the banked spline's vacuum
  noise floor.

## The corridor (E-975-4), re-derived per address

Axis intercepts of the exact rest min-margin at the slaved
host's jet (δa1 at δa2 = 0; δa2 at δa1 = 0):

| address | ρ | δa1 + / − | δa2 + / − |
|---|---|---|---|
| VAC r=2.0 | 4.1e-117 | 0 / 0 | 0 / 0 |
| FLANK r=4.02 | 2.9e-07 | +1.47e-05 / −7.33e-06 | +7.29e-06 / −3.65e-06 |
| SHELF r=4.4906185899 | 8.9e-07 | +5.05e-05 / −2.52e-05 | +2.25e-05 / −1.12e-05 |
| DENS r=12.59 | 2.28e-04 | +0.0425 / −0.0362 | +0.00644 / −0.00368 |
| FAR1 r=19.40625 | 8.08e-05 | +0.0249 / −0.0288 | +0.00312 / −0.00355 |
| FAR2 r=21.75 | 2.45e-05 | +0.00790 / −0.00701 | +0.000946 / −0.00106 |

The corridor is zero-width in the vacuum interior and widest
at DENS — still ≈ 50× narrower in a1 and ≈ 150× narrower in
a2 than the smallest edge footprint 958 measured for an
independent-spline write (|a1| ≳ 2, |a2| ≳ 1). These are
pointwise intercepts; a real edge must hold the corridor at
every radius of its support.

## The sweep (E-975-6; jet route, 239,237 raw evaluations)

Deliverable Δa* (largest |Δa| whose written rest worst over
the support grid stays ≥ the slaved host's own floor on the
same grid — A-975-2), per placement/width/polarity: VAC,
FLANK, SHELF deliver NOTHING at any width or polarity (every
dose degrades the host floor somewhere in the support; the
SHELF supports contain the zero-margin doorway zone, the
VAC/FLANK supports the vacuum residue radii). Nonzero
deliverables: DENS s=1.5 rise +0.0063, fall −0.00084; FAR1
s=0.75 fall −0.00216; FAR1 s=1.5 rise +0.00155, fall
−0.01357; FAR1 s=3.0 rise +0.00549, fall −0.06594 (the
best); FAR2 s=1.5 fall −0.00523; FAR2 s=3.0 rise +0.00149,
fall −0.03820. Fence-ignoring, the largest admissible
(tra
...[truncated 5011 chars]pping-respecting) |Δa| anywhere in the sweep is
1.1531 (SHELF s=1.5 rise, at a fence-failing dose) — still
13× below the bar before any fence is applied.

## Deciding reads (E-975-7) — best placement FAR1, s = 3.0, fall

Deliverable state (dip P = −1.15, built Δa = −0.06593853926368626,
matching the jet route to 1e-14):
- Rest fence over the support [14.90625, 23.90625]: worst
  +5.286e-06 ≥ 0, holds, 0 negative of 2,701 points; the
  exact instrument at the fence's worst radius (23.90625)
  is exactly clean.
- β=1 joint read: FAILS in the dip's inner transition,
  r ∈ [16.216, 16.716] — worst joint −1.22e-09 at
  r = 16.3656185899, Type-I 6/26 there; the exact
  instrument at that radius is NOT clean: 20 genuine bad
  directions, mp-governed (the EC margins are +3.63e-07;
  the failure is the Type-I/criterion leg — the dip thins
  ρ on its inner flank, δm1 < 0, and D3 dips below zero at
  dust scale, 944's mechanism at a new address).
- Trapping min 0.4887. Footprint (built): |Δa1| ≤ 0.01186,
  |Δa2| ≤ 0.00705.
- Self-consistency: built vs design jets |Δa1| ≤ 1.7e-13,
  |Δa2| ≤ 1.5e-09 — inside the registered bars; the
  carrier delivers its design.

Plateau-grade state (P bisected on the built carrier;
grade NOT reached — the admissibility boundary m ≥ 0 binds
at P = −4.3658, Δa_built = −0.16699):
- Rest fence: worst −6.491e-04 at r = 16.29625, 840
  negative points; exact instrument there NOT clean
  (26/26 genuine bad).
- β=1 joint: worst −6.328e-04 at r = 16.3156185899;
  exact NOT clean (26/26).
- Footprint (built): |Δa1| ≤ 0.02847, |Δa2| ≤ 0.01771 —
  the a2 leg is 5× the FAR1 centre corridor's a2 extent
  (+0.00312/−0.00355), and the binding radii sit inside
  the transition, where the corridor is narrower than at
  the centre.

## The pricing (S2's required statement)

Representation-bound? NO. The slaved carrier tracks the
banked host at 1.1e-11 / 1.1e-08 (EC(c)) and delivers the
design jets on the built states at 1.7e-13 / 1.5e-09
(self-consistency); 958's independent-spline footprint
(|a1| ≳ 2–7, |a2| ≳ 1) shrinks under slaving to
(0.012–0.028, 0.007–0.018). But the slaved footprint is not
a free profile: it is the slaving field's response to a mass
bump, and the field on this host is weak — a1s ≤ ≈ 0.031
everywhere (2m/r ≤ 0.55, trapping min 0.45) — so the
deliverable step is capped at Δa ≈ a1s × width: 0.0659
fence-clean at rest (and β=1-failing in its transition),
0.167 at the admissibility boundary. Against the required
15.29: shortfall ×232 (deliverable) / ×92 (boundary).
DENSITY-BOUND, in the precise form: the edge's strength is
the host's compactness at the edge address. Reaching
Δa ≈ 17 through a slaved edge needs a1s ~ O(1) sustained
over the edge width — 2m/r ≳ 0.9 at the address — i.e. a
near-trapping host, which is a different member, not an
edge repair.

## Construction consequence for a 958-successor

None on this host: the slaved-edge route does not reopen
the plateau construction, and 958's C2 stands with its
reopening discharged. The edge question re-poses only on a
member whose slaving field is O(1) at an edge address with
corridor headroom (a near-trapping member); on any such
member this phase's construction (carrier A[M], the bump
family, the corridor read) transfers unchanged.

## Incidents

- I-975-1 (spend accounting): the shared spend file did not
  persist across the phase's stage processes (each banked
  stage record's spend view contains only its own charges —
  the repeatedly-rewritten file reverted between runs, the
  fleet's known snapshot hazard). True cumulative charged
  spend, summed over the banked stage records: audits
  6/20, screens 9,770 vs the 8,000 cap (OVER by 1,770),
  refined 176/800. The cap guard and A-975-1's fence
  thinning therefore operated on per-stage views. No
  deciding read was truncated or skipped; the excess sits
  in the entry/anatomy context reads and in the deciding
  fences running at their full registered steps. Disclosed
  here on the memo's face, in 961's manner.
- I-975-2 (first stage-0 run): the EC(c) comparison as
  first coded looped builder_jet over ~99k grid radii and
  was killed for cost; EC(c) was then read on A-975-1's
  stratified sample through the same spline callables in
  batch (identical values, pointwise evaluation). No banked
  value was affected.

## Scope

Scoping depth, as charged: the corridor and the bound are
read on 958's base host (943's member through the 950/958
build stack) at the six named addresses, the registered
bump family (C² Π5, w = s/2, the registered widths), and
the registered dose ladder/bisection. Not read: other bump
families, placements between the named addresses, a
two-edge (rise+fall pair) composition priced as one state
(the pair's Δa adds by the composition law, but each edge
must still pass its own transition's β=1 read — the
deliverable edge already fails that leg alone), and any
host other than the standing one. The bound stated is on
the slaved edge ON THIS HOST, in the field-strength form
above.

## Records

phase975/work/p975_registration.md (E-975-1..9, A-975-1/2);
phase975/work/p975_lib.py, p975_stage0.py, p975_stage1.py,
p975_stage2.py, p975_stage3.py; phase975/results/
p975_entry.json, p975_corridor.json, p975_sweep.json,
p975_deciding.json, p975_verdict.json, this memo.
