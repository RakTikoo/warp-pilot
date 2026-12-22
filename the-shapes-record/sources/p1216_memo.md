# Phase 1216 — Memo (CONTINUUM LINE): THE FULL-VALLEY DEV-FLOOR READS

**Verdict: K2 FAIL** (registered letter: either floor cannot be traced).
All deciding reads on the corrected read (transplant-background
assembly, adopted entry 2365; additivity caveat on its face). No bar
was amended after any number was seen.

## Entry controls — ALL PASS, diff 0.0

- EC-994A: DEV and every EOM component reproduce at diff 0.0 at all
  three banked 994 knots through stage 2's own Hermite-jet path.
- EC-B1: B1's z at 24.218 re-reads at DEV 0.001427169208119374,
  maxE 5.379586734063626e-05, diff 0.0.
- EC-FLOOR: 1214's Arm T mu = 1/3 bracketing point (lower bracket of
  maxE = 1e-3) reproduces at diff 0.0 (DEV 0.001425916717442921,
  maxE 4.90314145592994741e-04).
Record: `p1216_entry_controls.json`. EC spend 242 screens.

## What was run

Per stage-0 knot: baseline corrected read of the banked v5 z (1210);
a mu = 1 frozen-J continuation (Arm T point form, max_nfev = 60 per
segment, Jacobian fresh at each warm start); then the 1214 mu-grid
weight sweep {1, 3, 10, 30, 100} up-chain and {1/3, 0.1, 1/30, 0}
down-chain from the continuation endpoint. The floor is 1214's form:
achieved = min DEV over achieved points with maxE ≤ 1e-3, the
log-log interpolation at maxE = 1e-3 as the secondary read. Every
read was K1-checked (DEV ≤ 3.0e-05 at maxE ≤ 1.0e-03); no read
approached the corner. Per-point records banked as they completed:
`p1216_knot_24.21725.json` (41 points), `p1216_knot_24.21875.json`
(21 points).

At 24.21725 the first pass stopped on the continuation segment cap
(12) with the knot envelope (8,000 screens) only 3,925 used and
maxE still falling steadily, so an extension tranche inside the
same registered envelope completed the continuation (segments
13–24) and ran a second full sweep before the floor was declared
untraceable. Bars unchanged; the extension is recorded on the knot
record's face.

## The floors

**24.21875 — floor read, ACHIEVED strength.**
F(1.0e-03) = 0.15517104505143195 (5,172.37× the DEV bar 3.0e-05),
at the sweep-mu100 point (maxE 4.1867952843661145e-06). Secondary
log-log interpolation: 0.1552730373612137 (bracket sweep-mu10 /
sweep-mu3). The anatomy is the same shape as 24.218's, at a ~109×
higher plateau: DEV spans only 0.14989–0.15546 across the entire
search while maxE spans 4.885e-01 down to 4.19e-06 — five orders of
magnitude of EOM movement buy no DEV movement at all. The clauses
do not trade at this knot either; the DEV plateau is the asymptote.

**24.21725 — floor CANNOT BE TRACED in the registered genus.**
Baseline (v5 z, corrected): DEV 0.7761684236959879,
maxE 0.592854268526448. Over 24 mu = 1 continuation segments
(1,440 nfev) and two full mu sweeps, DEV descends onto a plateau
(minimum achieved DEV 0.17595376678996164, at sweep2-mu30) but
maxE never comes within two orders of the bar: the minimum maxE
achieved anywhere is 0.16920747373119668 (sweep2-mu3), 169× the
EOM bar. No achieved point at maxE ≤ 1e-3 and no bracketing pair
straddles maxE = 1e-3, so neither the achieved nor the
interpolated floor exists at this knot in the searched space
(solver strength, registered genus). The weight sweep is weak at
this knot in both directions: mu = 100 moved maxE only
0.29 → 0.18 from the first continuation endpoint, and the
continuation's late segments move maxE by ~0.01–0.05 per segment
with DEV pinned — reaching EOM-at-bar from this basin is not a
matter of a few more segments at the measured rates.

## Verdict basis

- K1 PASS — not met. No knot reached the joint corner on any read.
- K1p POSITIVE — not met. The limb requires floors read at both
  stage-0 knots with asymptotes named; 24.21725's floor cannot be
  traced.
- K2 FAIL — met on its registered letter (either floor cannot be
  traced).
- Stage 1 did not open (gate: both floors read). Knots 24.2165 and
  24.2195 were not read.

## What this decides, stated plainly

24.218's floor (F = 0.0014253969341617293 achieved, 47.51× bar,
entry 2368) is a LOCAL floor. The two flanking spike knots sit on
DEV plateaus ~0.155–0.196 — roughly two orders of magnitude above
the centre knot's floor — and at 24.21725 the searched frontier
does not even reach EOM-at-bar. The full-valley premise (a
valley-wide DEV floor at 24.218's height, reachable by the strong
tier) is decided NEGATIVE at solver strength in the searched
space: the centre knot is the valley's best address by ~100×, and
the spike knots flanking it are plateau-bound in this genus. This
is consistent with 1213's basin-wall reading at 24.218 and extends
it: the wall is not uniform across the valley, it is worst exactly
at the spike knots.

One observation recorded without resting any bar on it: the two
unread stage-1 knots' v5 baselines on the corrected read (1213's
restated reads: DEV 5.3933e-03 at 24.2165, 5.0126e-03 at 24.2195)
sit in 24.218's class, not the spike knots' class. The gate as
registered did not open, so they were not read; a future
registration could pose their floors directly.

## What remains (per the registration's K2 clause)

- Split-background attribution (~0.7k refined, carried).
- Angular D support (~0.5k refined scoping, carried).
- Council G3 via the supply genus (~2–5k screens, carried).
- NOT priced as viable: the full-valley strong tier. The measured
  per-knot rates (continuation ~185 screens/segment; sweeps
  ~1.8k screens/knot) are cheap, but the floor heights at the
  flanking knots (plateau ~0.155 achieved at 24.21875; untraceable
  at 24.21725) remove the premise a strong tier would be bought
  on. A strong tier at the spike knots would first need a form
  that moves the DEV plateau itself — none is priced here.
- BRED3-HDN-4's recount/acceptance guard remains UNREAD (carried
  open item since 1186) — not part of this charge.

## Accounting

Spend {0 audits / 11,871 screens / 0 refined} against stage-0
sub-cap {6 / 20,000 / 4,000} and phase caps {20 / 60,000 / 8,000} —
inside every axis. Per knot: 24.21725 7,648 screens (inside its
8,000 envelope, extension included); 24.21875 3,981; entry
controls 242. No cap guard was softened; the one projection
refusal (I-1216-2) is recorded in the verdict file. JSON only;
no pickle anywhere.

## Incidents

- I-1216-1: inherited p752 RuntimeWarning (standing; no deciding
  read affected).
- I-1216-2: the extension's final down-chain point (sweep2-mu0 at
  24.21725) was refused by the per-knot envelope projection and
  not run; immaterial (the floor failure is on the low-maxE side).
