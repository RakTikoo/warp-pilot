# Phase 1251 — Memo (CONTINUUM LINE): THE B-SCREEN — B IS NOT PREDICTABLE IN ANY REGISTERED FORM

**Verdict: K2 FAIL.** The deciding step was predictability,
and it fails: neither registered response form predicts the
certificate's cell bound B over the carrier family at the
registered tolerance. The screen therefore did not run, and
the direct true-read fallback was NOT run (a parent decision
under the registration). B-screening closes; B stays a
read-only verdict, not a design target — in the registered
forms. No bar was amended after any number was seen.

## Entry controls — ALL PASS (313 + 42 refined)

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0; reads at mp dps 50.
- EC-B unsplit: BRED3-HDN-4 read on all 8 deciding cells
  through this phase's route reproduces the banked values
  (p1206_lib.DECIDING_BASE — the 1187 row whose B fields are
  1196's binding table) at **diff 0.0** on every leg field
  (146 refined). The banked binding-B stands in this route:
  SR1 max B = 154.23237759421812 (D leg), SR2 max B =
  94.7067272746515 (m leg).
- EC-B split: the SPLIT-375 base read on the same 8 cells
  reproduces 1218's base_cells at **diff 0.0** (146 refined).
- EC-decoupling: an SR2 cell reads identically (diff 0.0,
  both reads genuinely charged at 21 refined each) on two
  L15-slice builders differing in theta — the per-centre
  4-cell read pattern is licensed. (Re-run under I-1251-2;
  see Incidents.)

## The true reads (2,964 refined, 38 variants)

B_c(theta) = max over the centre's 4 deciding cells of
max(B_m, B_D), read truly (cell route, dps 50), on 1247's
design grid (11) and held-out set (8) per centre. The
landscape is rough and mostly high: B spans ~82 to ~1,040
at L15 and ~83 to ~981 at L16 across the 19 points, against
banked binding-B of 154.23 (L15) and 94.71 (L16). The
truly-read minima: L15 B = 82.354 at theta (0.75, 0.75)
[held-out] — 1.87x below the banked binding, short of the
2x line (target 77.116); L16 B = 82.686 at theta (0, 1)
[design] — 1.15x below its banked binding (target 47.353).
No truly-read point meets the K1p B-target at either
centre. (These are design/held-set reads, not a screen;
the screen population was never read.)

## Predictability — the deciding step (0 charge)

Both forms registered in the plan BEFORE fitting:
FORM-Q (quadratic in B) and FORM-LQ (quadratic in log B),
1222's basis order, fitted per centre on the 11 design
reads; tolerance: pooled held-out factor <= 1.5 on >= 15/16
points AND the predicted argmin region (2 smallest
predicted of the 19) containing a true best-decile point
(2 smallest true) at both centres.

| form | pooled within 1.5 | L15 within (worst) | L16 within (worst) | argmin L15 | argmin L16 | pass |
|---|---|---|---|---|---|---|
| FORM-Q | 12/16 | 4/8 (6.154x) | 8/8 (1.243x) | NO | yes | NO |
| FORM-LQ | 11/16 | 3/8 (5.385x) | 8/8 (1.308x) | yes | yes | NO |

The failure is localised and anatomical, not global: **at
L16, B IS predictable** — both forms land every held-out
point within a factor 1.31. **At L15 it is not**: the
misses are large and in both directions (pred 35.9 vs true
220.9; pred 230.0 vs true 1038.5; pred 960.4 vs true
557.4). B is a max over cells of variation bounds, each
pricing the sharpest feature in its cell; at L15 the
binding feature evidently switches identity across theta,
so the max is not one smooth quadratic (nor log-quadratic)
surface. At L16 one feature binds throughout the held-out
range and the surface is tame. The 1247 result — the
stress components are exactly quadratic in theta — does
NOT lift to B: B is a derived max-statistic of the
certificate, not a component, and at the binding centre
its response is non-smooth in exactly the way a max of
switching branches must be.

## The screen — NOT RUN

Per the registration gate, predictability failing closes
the screen. p1251_screen.json banks the not-run record
with its reason. The fallback (direct true-read screening
at reduced population) is a parent decision; it was not
run and is not priced here. One observation for that
decision, from banked reads only: a true-read screen at
L16 would be searching a landscape whose tame response is
already fitted (both forms predict it well), while at L15
— the centre whose binding-B is the programme's binding
one (154.23, the D leg) — neither the response nor the
truly-read points (min 82.35, 1.87x) reach the 2x line.

## Verdict basis

- K1p — not met. Predictability fails in both registered
  forms; the screen did not run; no confirmed variant
  exists.
- K2 — met on the first limb: B is not predictable in any
  registered form. B-screening closes; the certificate's
  statistic stays a read-only verdict, not a design
  target, in these forms.

## Incidents

- I-1251-1: the inherited p752 RuntimeWarning in read-route
  logs (standing lineage warning; no deciding read
  affected — every EC read reproduced at diff 0.0).
- I-1251-2 (driver defect, caught by its own cost
  signature, no deciding read rested on it): the slice
  builders carry their cache tag as _tag1204 (p1204 wrap),
  but the 1197 cell route's point cache keys on _tag1191.
  In the first EC-decoupling leg and the first reads run,
  every mach builder therefore shared the 'notag' cache:
  the second decoupling read was a cost-0 cache hit (its
  diff-0.0 an artefact), and 36 of 38 first-run read
  records were copies of the first builder per sub-row
  (identical B, cost 0 — the signature that exposed it).
  The EC-B legs used 1197-wrapped builders (proper
  _tag1191) and were unaffected. Recovery: unique
  _tag1191 set on every mach builder; the decoupling leg
  re-ran genuinely (21 + 21 refined, diff 0.0 — decoupling
  holds); the reads run was wiped and re-run in full (the
  re-run's theta (0,0) reads reproduce the first run's two
  genuine reads exactly: 368.2962995296805 /
  99.25298259870122). The 146 refined charged by the
  invalid run were genuine uncached reads and stay on the
  spend file; the re-run charged true costs again — a
  disclosed ~146-refined double charge against the two
  genuine variants, inside caps on every axis.

## Accounting

Spend {0 audits / 0 screens / 3465 refined}
against caps {40 / 200,000 / 6,000} — inside every axis.
By stage: EC 313 (incl. the invalid first decoupling leg's
21), EC-decoupling re-run 42, the invalid first reads run
146 (genuine reads, misattributed records, wiped), the
reads re-run 2,964, fits/screen-gate arithmetic 0. No cap
guard was softened; the guard read the cumulative file
before every charged block. JSON only; no pickle anywhere.

## What remains

- The B-screen closes in the registered forms. The
  certificate's B remains what it was: a verdict read at
  deciding cells, priced per builder at ~146 refined per
  8-cell evaluation.
- NOT run, parent decisions both: (a) the direct true-read
  B-screen at reduced population (the registration's
  named fallback); (b) any registration of a non-quadratic
  response form for B at L15 (e.g. a per-cell fit with the
  max taken after prediction — the anatomy above suggests
  the switching is between cells/legs, so a per-cell
  response might be smooth where the max is not; that is
  a NEW registration's hypothesis, not this phase's).
- The honesty clause held throughout: nothing here is a
  continuum defence or a certificate pass, and no standing
  moved. BREP, BREP2 (in audit) and 982's member remain
  NOT FTL-legal.
