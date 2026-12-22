# Phase 1210 — The supply-genus valley realisation
# scoping at β = 0, re-registered — K2 FAIL

Object: valley V2 (24.2178685899) of BRED3-HDN-4,
supply genus (994 assemble-form) at β = 0.
Registration: p1210_registration.md (filed before
spend; 1209's charge as written with EC-994A
re-registered through stage 2's Hermite-jet path,
entry 2357's adjudication, option (a)).
Entry controls: p1210_entry_controls.json.
Assembly: p1210_assembly.json. Stage-0 gate:
p1210_stage0.json. Verdict: p1210_verdict.json.

## Verdict in one paragraph

The control question is settled and the physics
question is answered — against the route. The
re-registered EC-994A reproduces the 994
assemble-form's banked verification at diff 0.0
at all three knots through stage 2's own
Hermite-jet path, so the instrument is verified
on the same path the record was written by. The
assembly then ran in full: all five K5 knots
were solved (no cap halt; total spend far below
every cap), and the supply genus stalls at this
address just as the profile genus did — at
every knot the registered remedy order closes
after the v5 tier with the deciding read at
DEV 0.836–2.281 (bar 3.0e-05) and max EOM
0.248–0.592 (bar 1.0e-03), ~4.5 and ~2.5 orders
from the joint corner. The polish and strong
tiers never ran: their registered gates
(DEV-at-bar; within 10× of the corner) were met
nowhere, which is itself part of the registered
form's statement. No knot is at bars, so K1 and
K1p are both barred, stage 1 never opened, and
the verdict is K2 FAIL. The β = 0 slice of the
assembled SET reads sampled_m = −40.11,
sampled_D = +0.0416 (SAMPLED, knot radii only,
β = 0 slice only, f64-assembled tensor with mp
adjudication; not a certificate) — the D leg
clears the floor at the knots while the m leg
is deeply negative where the placed baseline
at the same radii reads +1.83 to +26.32.

## Entry controls — ALL PASS

- EC-994A (STOP control, re-registered path):
  profiles built from p994_stage1_partial.json
  via p994_hermite.build_profiles, jets from
  H.jets11_at, assembly and EOM through
  p994_lib on 994's own member, stage 2's
  formulas verbatim. Diff 0.0 on DEV and on
  every EOM component at all three knots
  (doorway 4.2906185899, band_left
  12.5906185899, R_NUC 24.2156185899). The
  Hermite-jet vs raw-jet path difference,
  recorded on the control's face (not a bar):
  max |z_Hermite − z_raw| = 8.674e-19 /
  4.337e-19 / 4.337e-19 — the path 1209's
  raw-jet control missed by 2.524e-29 in one
  cancelled E component is closed at the
  jet level by construction, and the
  reproduction is exact. 1209's stop is
  thereby discharged as a record-path
  artefact, as its memo's anatomy held.
- EC-TRANSPLANT: χ delta and σ delta at zero
  jets are the zero tensor exactly (max abs
  0.0 both) at knot 24.218 on the BRED3
  backgrounds; the z = 0 assembly is recorded
  (max |iu(T_real(0))| = 33.01346321637084,
  no bar).
- EC-CELLS: the 8 deciding cells on
  BRED3-HDN-4 reproduce 1204's banked EC-1
  leg fields at diff 0.0 on every field
  (146 refined).

## Assembly outcome (stage 0; all five knots)

Centre-outward order; per knot the remedy
order ran v5 only (see gates below). Deciding
reads are the stage-2-form lib assembly,
independent of solver internals:

  knot       T_scale  dev_rel   maxEOM   E_σ     min-marg(T_real)  D3n(T_real)   placed baseline (min-marg / D3n)
  24.218     39.70    0.8363    0.2477   0.2477  −40.097           0.0416        +26.323 / 30.943
  24.21725    3.68    2.2810    0.5925   0.5925   −9.535           5.0459         +1.828 / 7.780
  24.21875    5.92    1.6693    0.3253   0.3253  −12.458           4.8899         +4.982 / 1.190
  24.2165    39.70    0.8369    0.2487   0.2487  −40.105           0.0537        +26.322 / 30.939
  24.2195    39.70    0.8365    0.3058   0.3058  −40.095           0.0460        +26.325 / 30.946

Bars: DEV ≤ 3.0e-05, each EOM ≤ 1.0e-03.
E_φ and E_ψ read 0.0 (≤ 9e-17) at every knot
— eliminated exactly by the reduced form's
substitution, as designed. The entire EOM
failure is E_σ. Off-diagonal iu maxima of
both T_req and T_real are exactly 0.0 at
every knot (the β = 0 spherical reduction is
exact, as registered). All five assembled
tensors are Type-I; their min-margins are
nevertheless deeply negative, i.e. the
assembled SET violates the EC legs at the
knots even where its D3n is healthy.

Per-knot v5 cost: 396–464 screens (994's
basis was 1.3k–5.8k; the solves terminate
quickly at the stall). Total assembly spend
2,321 screens + 10 refined.

## Anatomy

1. THE SUPPLY SECTORS DO NOT ABSORB THE DEV
   ROWS AT THIS ADDRESS. 994's genus met the
   clauses jointly on its own member because
   φ/ψ/χ absorbed DEV while σ met its own
   equation. Transplanted to the V2 valley,
   the reduced solve stalls with DEV at O(1)
   and E_σ at ~0.25–0.59 simultaneously: the
   corner is not approached along either
   clause. This is the same qualitative
   picture as 1206's profile-genus stall
   (DEV paid at ~unit exchange against EOM),
   now in the genus that was supposed to
   have the slack. At this address, neither
   genus has it — in the registered forms.
2. THE BINDING CLAUSE IS σ's OWN EQUATION.
   E_φ ≡ E_ψ ≡ 0 by construction; E_σ is
   250–590× its bar at every knot. The
   valley target's σ content is the placed
   construction's spiked profile (seed σ2
   jets −92.8 to −1000.2 at the knots;
   T_scale up to 39.7 at the spike knots
   against 3.68–5.92 between them), and the
   supply form's σ sector cannot both carry
   that target and satisfy □σ = 0 at these
   radii within the v5 reduced form's reach.
3. THE GATES ARE PART OF THE STATEMENT.
   Polish is gated on DEV-at-bar and strong
   on within-10× of the corner (994's
   production acceptance rules, transplanted
   verbatim). Neither gate opened at any
   knot, so the later tiers' absence is not
   an untested remainder of THIS
   registration — it is the registered
   order's own closure. What an ungated
   strong-tier attempt would do at one of
   these knots is a different registration
   (priced below), not a gap in this one.
4. SOLVER vs DECIDING DEV (observed fact,
   no bar rests on it). At the three spike
   knots (T_scale ≈ 39.7) the v5 solver's
   internal dev_rel reads 4.8e-03–5.4e-03
   while the deciding read on the same z
   reads 0.836; at the two inter-anchor
   knots they agree in order (0.51–0.78 vs
   1.67–2.28). E_σ agrees exactly between
   the two reads at every knot. The
   discrepancy sits in the reduced eval's
   diagonal assembly vs the full lib
   assembly at the spike knots. It changes
   no outcome: both DEV reads fail the bar
   by ≥ 2 orders at every knot, and the
   registered standard is the deciding
   read. Recorded here so a future
   registration can price its diagnosis
   rather than rediscover it.

## Spend

{0 audits / 2,408 screens / 156 refined} vs
caps {20 / 40,000 / 8,000}; stage-0 sub-cap
{6 / 15,000 / 4,000} — inside every axis,
no guard softened, no uncharged evaluation
of any kind (entry 2322 kept; the two EC
runs' charges both stand, see I-1210-1).

## Incidents

- I-1210-1: the first EC run crashed in
  harvest994 — a snapshot bug in THIS
  phase's copy of the carried lib
  (_994_SNAP[0] = cur replaced the snapshot
  list with itself, so the second harvest
  raised) — after EC-994A had PASSED and
  been charged (33 screens). The bug is in
  the 1209-carried harvest code and never
  bit in 1209 (that phase harvested once).
  Fixed in this phase's copy only
  (_994_SNAP[:] = list(cur)); the full EC
  suite re-ran; both EC-994A charges stand
  (33 + 33 screens; precedent I-1206-1,
  both runs' charges stand). Run 1's
  EC-TRANSPLANT evaluations were re-run
  and charged in run 2 (21 screens); no
  evaluation went permanently uncharged,
  and run 2 reproduced EC-994A at diff 0.0
  identically — no deciding read affected.
- I-1210-2: inherited p752 RuntimeWarning
  (standing; no deciding read affected).

## The anchor line's state, and what remains

Unchanged in its standings: placed carriers
decided in every form (1181–1194, 1205), the
centre-constrained solve feasible at point
strength and refused at cell strength
(1196/1197), the hard-constrained form
certified infeasible on the unsplit
background with the centre D leg named as
binder (1204 J3), the profile-genus
realisation closed at its knots (1206), and
now the supply-genus realisation stalled at
the same valley in its registered form
(this phase). BREP stands; BRED3-HDN-4's
recount/acceptance guard remains UNREAD, as
it has since 1186. The assembled profile is
a kill-test object, not a successor
candidate.

The β ≠ 0 supply pose is NOT priced: its
registered premise was a β = 0 signal, and
there is none. Priced, not run:

- LOGICAL (new from this phase's anatomy) —
  ONE UNGATED STRONG-TIER ATTEMPT at the
  centre knot 24.218, with the solver-vs-
  deciding DEV diagnosis folded in: decides
  whether the stall is the v5 reduced
  form's basin/gating or the genus at this
  address. Price on 994's measured strong
  basis, 12k–21k screens + ~0.1k refined
  (no strong attempt ran here, so 994's
  basis is the honest one), plus ~1k
  screens for the DEV-path diagnosis.
- LOGICAL (carried) — the DEV-constrained
  EOM trade curve at one profile-genus
  knot (~4k screens, 1206's pricing).
- LOGICAL (carried) — attribution on the
  split background (~0.7k refined, 1205
  memo).
- WILD (carried) — angular D support
  (~0.5k refined scoping).
- WILD (carried) — council G3 through the
  supply genus (~2–5k screens scoping,
  entry 2334). Note: G3 passes through the
  994 assemble-form, and this phase's
  EC-994A gives it a verified same-path
  control to inherit; but its scoping
  should expect this phase's E_σ/DEV stall
  anatomy at V2-class addresses and say
  where it poses instead.
