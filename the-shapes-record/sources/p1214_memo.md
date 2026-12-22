# Phase 1214 — The DEV-constrained trade
# curve + the DEV-prioritised
# reformulation scoping — K1p POSITIVE
# (Arm T limb)

Object: valley V2 centre knot 24.218 of
BRED3-HDN-4, supply genus (994
assemble-form) at beta = 0, on the
corrected read (adopted entry 2365).
Registration: p1214_registration.md
(filed before spend). Entry controls:
p1214_entry_controls.json. Trade curve:
p1214_armT.json. Reformulation:
p1214_armR.json. Stage-0 gate:
p1214_stage0.json. Verdict:
p1214_verdict.json.

## Verdict in one paragraph

The 47.6x DEV gap at 24.218 is a
FRONTIER property, not a solver
property, at solver strength. The
weight sweep (mu = 0..100, DEV-pure to
EOM-pure) moves DEV by only ~2.6% in
total — from 1.4258e-03 at maxE 3.2e-08
to 1.3899e-03 at maxE ~ 1.0 — while the
EOM clause is granted everything from
its bar to total licence. The DEV floor
at EOM-at-bar is F(1.0e-03) =
0.0014253969341617293 achieved
(0.0014187782802199433 by the
registered log-log interpolation),
47.5x over the DEV bar. Granting EOM
slack does not buy DEV; the clauses do
not trade in this basin. The
DEV-prioritised reformulation agrees
from the other side: weighting DEV x30
closes it faster per iteration only by
spending EOM at 58x its bar, and its
registered stage-1 gate failed. K1 is
not met (no point at both bars); K1p is
met on the Arm T limb. Verdict:
K1p POSITIVE.

## Entry control — PASS, diff 0.0

EC-B1: B1's z re-read on the corrected
read at the freshly built R(24.218):
DEV 0.001427169208119374 and maxE
5.379586734063626e-05, both reproduced
at diff exactly 0.0 against 1213's
banked record.

## Arm T — the frontier, traced

Nine achieved points (frozen-Jacobian
continuation in solve_strong's residual
genus, mu the EOM-row multiplier;
points are real z read on the deciding
read — an inner approximation of the
true frontier, at solver strength):

  mu      DEV           maxE
  100     1.425397e-03  9.321e-08
  30      1.425834e-03  3.156e-08
  10      1.426235e-03  1.164e-06
  3       1.426575e-03  7.278e-06
  1       1.426823e-03  5.898e-05
  1/3     1.425917e-03  4.903e-04
  0.1     1.418400e-03  1.702e-03
  1/30    1.411769e-03  1.612e-02
  0       1.389915e-03  1.000e+00

(B1's banked point, DEV 1.427169e-03 at
maxE 5.380e-05, sits on the same
envelope.) Read the table by columns:
the maxE column spans eight orders of
magnitude and then total licence; the
DEV column spans 2.6%. Even the
DEV-pure solve (mu = 0, EOM rows
deleted) reaches only 1.3899e-03 —
46.3x the bar — with E_phi at its own
scale. Direction 2 is the same table
read backwards: no point reaches
DEV <= 3.0e-05 at any EOM price, so
G(3.0e-05) does not exist on this
frontier; the corner is not on the
traced curve's horizon.

ANATOMY. 1213 characterised the strong
line's stall as a basin wall in the
measured trajectory. This phase decides
what kind of wall: not a trade wall.
The strong solver is not holding DEV
up to protect EOM — at B1, EOM sits at
5.4e-05, 18x under its bar, and the
sweep shows the DEV floor is the same
whether EOM is pinned at 1e-07 or
abandoned entirely. The floor is the
DEV landscape's own shape around the
v5/A1/B1 line in this genus: matching
the target diagonal to 3.0e-05 relative
at this knot is ~47x beyond what the
supply-genus jet space reaches here,
however the two clauses are weighted.
Three independent instruments now agree
on the floor's size: the strong
trajectory (1.427e-03), the weight
sweep (1.390–1.426e-03), the weighted
reformulation's seed (1.511e-03 at
60 nfev, still descending toward the
same band).

## Arm R — the reformulation, scoped

Paired seeds from A1's z, 60 nfev,
fresh Jacobians:
  standard (W=1):   DEV 1.627597e-03,
                    maxE 7.381e-05
  R-W30 (DEV x30):  DEV 1.510707e-03,
                    maxE 5.807e-02
R-W30 closes DEV at 1.098x per 60 nfev
against the standard form's 1.019x —
a real rate gain — but it pays for it
out of EOM (58x over bar), i.e. it
slides along the same flat frontier
Arm T traced rather than leaving it.
Gate ratio DEV_R/DEV_std = 0.9282
against the registered 0.90: NOT
admitted; stage 1 (500 nfev from A1)
did not run, and the Arm R K1p limb
(seed beating B1's DEV at equal nfev
with EOM at bars) is not met — the
seed's DEV (1.511e-03) does not beat
B1's (1.427e-03) even before its EOM
breach is counted. Scope of the
negative, stated plainly: W = 30 at
60 nfev under this registration's
gate. Other weights are other
scopings; nothing in this record
supports pricing one, since the
frontier result already explains what
any weighting can buy here.

## Spend

{0 audits / 7,881 screens / 0 refined}
vs caps {20 / 40,000 / 8,000}; all of
it stage 0, vs sub-cap {6 / 15,000 /
4,000} — inside every axis, no guard
softened, no pickle, no uncharged
evaluation of any kind (entry 2322
kept). EC 20; Arm T 1,720 (envelope
2,500); Arm R 6,141 (two builds + two
3.0–3.1k paired runs at the measured
~52 screens/nfev).

## Incidents

- I-1214-1: inherited p752
  RuntimeWarning (standing; appeared
  in every driver run; no deciding
  read affected, no lost pre-charges,
  no registration deviation).

## The realisation line's state at V2,
## and what remains (priced, not run)

State: the centre knot's DEV gap is
now characterised, not just measured:
a frontier floor at ~1.39–1.43e-03
(47x bar), EOM-independent across the
full weight range, confirmed by three
instruments. The joint corner is not
reachable at 24.218 in the supply
genus at solver strength — this is a
searched-space statement (weight sweep
+ two solver forms + 750-nfev strong
trajectory), not a global proof. The
knot's assembled SET remains
pointwise-clean at sampled strength
(1213: min-margin +26.40, Type-I, on
the corrected assembly). Placed
carriers decided in every form
(1181–1205); centre/cell opposition
certified on the unsplit background
(1204 J3) and re-formed on the split
background (1205); profile genus
closed at its knots (1206); supply
genus at V2: EOM at bars, DEV floored
at ~47x. BREP stands; BRED3-HDN-4's
recount/acceptance guard remains
UNREAD (carried open item since
1186). The assembled profiles and
sweep points are kill-test objects,
not successor candidates.

Priced, not run:
- LOGICAL — FULL-VALLEY STRONG TIER on
  the corrected read: the four
  remaining knots, one 250-nfev strong
  attempt each from their banked v5
  z's at ~13.8k screens per attempt
  ~ 55k screens + ~0.2k refined, gated
  per knot. Premise after this phase:
  the spike knots (24.2165, 24.2195)
  start at DEV ~5e-03 where 24.218
  started, and 24.218's floor proved
  to be a landscape property — whether
  their floors sit at the same height
  is a read, not an inference; the
  inter-anchor knots start at DEV
  0.51–0.78, ~100x further out. Priced
  as scoped, behind a fresh
  registration.
- LOGICAL (carried) — attribution on
  the split background (~0.7k refined,
  1205 memo).
- WILD (carried) — angular D support
  (~0.5k refined scoping).
- WILD (carried) — council G3 through
  the supply genus (~2–5k screens
  scoping, entry 2334); it inherits
  the corrected assembly and should
  pose where the E_sig/DEV anatomy is
  weakest, not at V2-class spike
  addresses (1211's steer).
- NOT PRICED AS VIABLE: a larger-
  budget strong continuation at
  24.218 (1213's ~685k-screen floor
  estimate, now superseded by the
  frontier read — the wall is the
  landscape, not the budget); further
  DEV-weight variants in this genus
  (Arm R's negative + Arm T's frontier
  close the weighting axis at this
  knot).
