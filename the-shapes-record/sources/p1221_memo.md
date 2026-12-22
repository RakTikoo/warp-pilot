# Phase 1221 — Memo (CONTINUUM LINE, kill-test)

## Verdict: K2 FAIL

The spike knot 24.21875's DEV plateau is the same kind of wall as
the centre knot's. A full strong-tier attempt (solve_strong
verbatim, max_nfev = 250, from 1216's banked floor seed) moved
DEV at EOM-at-bar by exactly nothing: the closure at
maxE <= 1.0e-03 is **1.000x**. The attempt's endpoint reads DEV
0.142433064705818 on the corrected read — an unconstrained
improvement of only 1.089x over the seed — and even that was
bought by leaving the EOM bar (maxE 4.1867952843661145e-06 at
the seed -> 1.777994206582899e-02 at the endpoint, 17.8x over
the bar). Per the registration, that unconstrained minimum DEV
is recorded beside the closure and is never quoted as the
closure. Stage 1 did not run: the registered gate (stage-0 pass
at the K1p line, closure >= 10x to <= 0.01552) was not met.

## Entry controls (all PASS, diff 0.0)

- EC-994A: DEV and every EOM component at the three banked 994
  knots via stage 2's Hermite-jet path — diff 0.0 at all three.
- EC-B1: B1's z at 24.218 re-reads on the corrected read at
  DEV 0.001427169208119374 / maxE 5.379586734063626e-05,
  diff 0.0 (the centre-knot contrast, on the record).
- EC-FLOOR-875: 1216's sweep-mu100 point at 24.21875 re-reads
  on the corrected read at DEV 0.15517104505143195 / maxE
  4.1867952843661145e-06, diff 0.0 — the seed is exactly the
  banked floor point.

## The attempt

Seed: 1216's sweep-mu100 z at 24.21875 (DEV
0.15517104505143195, maxE 4.1867952843661145e-06 — the achieved
floor F(1e-3) of entry 2377's valley map, 5,172x the DEV bar).

Attempt: `p994_stage1.solve_strong` verbatim in the 1211/1213
genus, max_nfev = 250, from the seed. The solver ran to the
nfev cap (n_iter = 250) at 13,488 screens (53.95 screens/nfev,
consistent with the I-1211-1 basis). Trajectory on the
corrected read:

| point | DEV | maxE |
|---|---|---|
| seed (1216 sweep-mu100) | 0.15517104505143195 | 4.1867952843661145e-06 |
| stage-0 endpoint (strong, 250 nfev) | 0.142433064705818 | 1.777994206582899e-02 |

Closure at maxE <= 1.0e-03: **1.000x** (best feasible banked
point = the seed). Unconstrained minimum DEV: 0.142433064705818
at the endpoint (maxE 1.78e-02) — recorded beside the closure,
never the closure.

Cross-checks at the endpoint: the solver's internal eval
reproduces the corrected read at diff 0.0 on DEV and every EOM
component — the corrected read is the field's read at this
knot too. The unpatched lib read beside it reads DEV
1.179475855188158 (the known wrong-background inflation of
1211's diagnosis); it was recorded and never used as deciding.

## Anatomy

At the centre knot (24.218) the strong tier bought a 44.0x EOM
closure at flat DEV (1211) and then stalled on DEV against a
measured basin wall (1213/1214: floor F(1e-3) = 1.4254e-03,
47.51x the bar, clauses not trading). At the spike knot the
same form buys less: DEV is essentially immobile in the strong
objective (1.089x unconstrained over 250 nfev, cap-bound), and
the small motion it does find is paid entirely out of the EOM
clause. The weighted continuation/sweep family of 1216 — which
holds maxE <= 1e-3 by construction — remains the best read at
this address (DEV 0.15517104505143195 at the bar); the strong
tier does not beat it at the bar. The DEV floor at the spike
knots is therefore a basin property of the genus at solver
strength, of the same kind as the centre's, now measured at
both classes of knot on the valley map. No bar was amended
after any number was seen.

## Spend

{0 audits / 13,603 screens / 0 refined} against caps
{20 / 60,000 / 8,000} and the stage-0 sub-cap
{6 / 20,000 / 4,000} — inside every axis. The stage-0 attempt
was projected at the fresh-scratch ceiling (55 x 250 + 60 =
13,810) before it ran; actual 13,488. No exploratory
evaluation of a charged kind ran uncharged.

## Incidents

- I-1221-1: inherited p752 RuntimeWarning (standing; appeared
  in the EC driver run; no deciding read affected).

## What remains (per the registration's K2 letter)

- The realisation completion posed at ~12.13M screens (entry
  2109) — its trigger is unchanged: Rakshit's direction or a
  continuum-defended successor.
- The cert-side weight question — reopens on any banked cert
  pass at the address.
- The theorem line's programme (1219 and successors) as the
  continuum line's active front, logical and wild both.

BREP stands. The spike-knot z's are kill-test objects, not
successor candidates. BRED3-HDN-4's recount/acceptance guard
remains UNREAD (carried open item since 1186) — not part of
this charge.
