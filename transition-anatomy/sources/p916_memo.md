# Phase 916 — THE INNER BAND AND THE
# ACTIVE-SET MINIMAX
## Memo — R1: THE CARRIER REALISES

**Verdict: R1 — THE CARRIER REALISES.**
The deviation leg that stood alone since
846 is closed. Stage 2's endpoint reaches
max deviation
**2.9929448320394403e-05 ≤ 3.0e-05** from
846's target jet configuration, with ZERO
points above the bar, and its full
realised audit (846's form) reads
**admissible TRUE on every clause**:
delta_set_max 1.8256083410312022e-04
(cap 3.0e-04), set SEC min
+1.337119661960019e-05, set DEC min
+1.337119661960019e-05, Type-I fraction
1.0, grid worst SEC = worst DEC
+1.2719484699922842e-05 with
closes_every_instant TRUE, host closes
both TRUE, geometry_min
+4.814559964882468e-09 ≥ 0. The realised
field is banked at
phase916/results/p916_realised_field.npz
(1,062,573 coefficients, E3 family).

What this decides: the supply road's
realisation leg — open since 846 posed a
carrier at max deviation ≤ 3.0e-05, and
chased through 801 (family convicted at
3.25e-04), 896 (family scoped), 910
(7.47e-05) and 912 (6.19e-05) — is
CLOSED. 846's jet configuration now has a
smooth carrier. What it does not decide:
the drive itself. The fit-at-speed leg
(863's charge) and everything downstream
of it stand exactly where they stood.

## Entry controls (all diff 0.0)

EC-916-a: 846's audit reproduced
(delta_set_max 1.8464029986310550e-04,
set_sec_min 3.8959143919193e-05, Type-I
1.0). EC-916-b: 912's E2 family rebuilt
(792,801 DOF), dev_max / dev_rms at diff
0.0. EC-916-c: E2's realised audit
reproduced on every scalar (admissible
TRUE; set_dec_min +1.39898225663056e-07;
grid worst_sec +2.1728218208499168e-07).
EC-916-d: 912's Stage D coefficients —
audit half at diff 0.0 on every scalar,
dev_max at diff 0.0; the RMS comparison
needed Amendment A-916-1 (below).

## Stage 1 — the inner band works

The E3 family (E2 + an h = 0.125 tier
restricted to the inner band r ∈
[10.1, 13.5]: 89,924 nodes, 269,772
coefficients; total 1,062,573 DOF) with
the L2 fit from the E2 endpoint: dev_max
6.19341704628533e-05 →
**4.6043935769724864e-05**, RMS
1.3597896466634638e-05 →
7.193544811906596e-06, points above the
bar 279 → 49, none above 5e-05. The warm
start reproduced the E2 floor at diff
0.0 (builder control exact). The inner
band itself collapsed (per-radius maxima
at radii 2–17 all ≤ 1.3e-05); the argmax
migrated OUTWARD to r = 17.68
(radius 31), the outer shoulder — the
tier-chasing pattern of 910/912, one
ring further out. 912's posed anatomy
was right: the uncovered inner band was
carrying the floor, and covering it
moved the fight to the shoulder.

## Stage 2 — the minimax lands it

The active-set exact minimax (steps by
the A-912-1 local equality-constrained
solve, neighbourhood-least-squares
objective, exact reads; the IRLS ladder
was NOT re-run — measured dead on this
family in 912): five passes, 92 accepted
steps, monotone descent 4.604e-05 →
4.293e-05 → 3.647e-05 → 3.525e-05 →
3.099e-05 → **2.993e-05**, stop =
bar_reached. The endpoint's anatomy is
the minimax signature: the deviation is
pressed almost uniformly against the bar
across nearly all radii (per-radius
maxima 2.6–3.0e-05 from the inner core
to the outer edge) — equioscillation,
not a single surviving spike. The local
solve is the step generator this family
wanted: 92 of 100 attempted points
accepted, most at high α, at ~178 total
screen reads for the whole stage.

## Stage 3 — the audit, and the margins

The realised field's audit margins are
not merely passing — they are FATTER
than the E2 field's audit on every
energy-condition leg: set SEC min
+1.337e-05 (E2: +4.087e-06), set DEC min
+1.337e-05 (E2: +1.399e-07), grid worst
SEC +1.272e-05 (E2: +2.173e-07), Type-I
1.0 (E2: 0.99985). The minimax did not
buy the deviation leg by spending the
audit legs; the field improved on all
of them at once. delta_set_max
1.826e-04 sits at 61% of its cap.

## Incidents

I-916-1 (mine): the registration's
EC-916-d named 910's Stage B RMS
(2.136332761252685e-05) as the banked
comparator for 912's Stage D endpoint.
Stage D's local correction moves the
RMS (its support is point 86's
neighbourhood; the capped dev_max,
argmax at r = 19.39, is bit-identical),
and 912's own stageD2 final record reads
2.1359143073628072e-05 — exactly what
this phase reproduced. Amendment
A-916-1 corrected the comparator before
any Stage 1–3 computation; the control
then passed at diff 0.0. Cost: one
repeated audit (the EC-d recompute).

## Spend

5 audits / 844 screens / 5 refined
against caps 15 / 20,000 / 20 — the
phase used 4% of its screen budget. The
local-solve minimax is two orders of
magnitude cheaper per unit of floor than
the IRLS ladder it replaces.

## The posed successor

The supply road's remaining open leg is
the fit at speed (863's charge: the
carrier family must fit the jet
configuration across the β sweep, and
863's β = 0.75 read is the standing
obstacle). With a realised carrier now
banked at β = 0, the natural successor
is the fit-at-speed campaign re-posed
on THIS field and family: does the E3
family, minimax-driven, hold the
deviation bar at speed? That is a new
charge, not this phase's business.

Desk: NO DATA CONTACT. No ledger append
(coordinator's rule).
