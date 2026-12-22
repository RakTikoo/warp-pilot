# Phase 1254 — Memo (CONTINUUM LINE): THE PER-CELL B RESPONSE — THE REPAIR FAILS THE SAME WAY, AND THE ANATOMY SAYS WHY

**Verdict: K2 FAIL.** The per-cell repair named by 1251's
anatomy was tested at stage-0 exactly as registered: fit
each deciding cell's B separately, reconstruct B as the
max of the per-cell predictions. The reconstruction fails
the registered tolerance at L15, the binding centre, by
the same margin and in the same places as the whole-B
forms. The screen therefore did not run. The B-design
route closes with both response forms decided — whole-B
(1251) and per-cell (this phase). B stays a read-only
verdict, not a design target. No bar was amended after
any number was seen.

## Entry controls — ALL PASS (334 refined)

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0; reads at mp dps 50.
- EC-B unsplit: BRED3-HDN-4 read on all 8 deciding cells
  through this phase's route reproduces the banked values
  (p1206_lib.DECIDING_BASE) at **diff 0.0** on every leg
  field (146 refined). The banked binding-B stands in
  this route: SR1 max B = 154.23237759421812 (D leg),
  SR2 max B = 94.7067272746515 (m leg).
- EC-B split: the SPLIT-375 base read on the same 8 cells
  reproduces 1218's base_cells at **diff 0.0** (146
  refined).
- EC-decoupling: an SR2 cell reads identically (diff
  0.0) on two L15-slice builders differing in theta, both
  reads genuinely charged at 21 refined each, and both
  reproduce 1251's banked EC_decoupling_rerun values at
  diff 0.0 (42 refined).
- TAG VERIFICATION (I-1251-2 lesson, applied from the
  start): every builder's _tag1191 was verified by
  read-back BEFORE any read on it, and asserted unique
  in the process. The two 1197-wrapped builders carried
  their tags from the wrap; the two mach builders
  carried NO _tag1191 on build (pre-value None — the
  exact I-1251-2 precondition) and had unique tags set
  explicitly. The first cell read on every fresh builder
  cost > 0 refined (asserted in the driver): no read in
  this phase is a cost-0 copy of another builder's.

## Per-cell fits — choices banked before validation

Per the registered choice rule (plan record, stated
before fitting): for each of the 8 deciding cells
(2 centres x 2 betas x 2 theta cols), FORM-Q and
FORM-LQ were fitted on the cell's 11 design reads from
1251's banked record; the cell's chosen form is the
one with the smaller worst in-sample (design) factor
residual, tie to FORM-Q. FORM-LQ was chosen at all 8
cells (design worst factors: LQ 1.268–1.628 vs Q
2.394–7.359). Choices were banked in p1254_fits.json
before any held-out point was consulted; validation
ran as a separate script against the banked choices.
1251's banked reads cover every deciding cell at every
design and held-out point, so predictability cost no
fresh reads; the held-out set was never used in any
fit, here or in 1251.

## Predictability — the deciding step (0 charge)

Tolerance, as 1251: reconstructed B within a factor
1.5 on >= 15/16 pooled held-out points, AND the
predicted argmin region containing a truly-read
best-decile variant at both centres.

| reconstruction | pooled within 1.5 | L15 within (worst) | L16 within (worst) | argmin L15 | argmin L16 | pass |
|---|---|---|---|---|---|---|
| per-cell CHOSEN (deciding) | 11/16 | 3/8 (5.385x) | 8/8 (1.308x) | yes | yes | NO |
| per-cell uniform FORM-Q (anatomy) | 12/16 | — | — | NO | yes | NO |
| per-cell uniform FORM-LQ (anatomy) | 11/16 | — | — | yes | yes | NO |

The deciding reconstruction improves one limb over
1251: the argmin condition now holds at BOTH centres
(whole-B FORM-Q failed it at L15; whole-B FORM-LQ held
it). But the factor condition fails exactly where it
failed before: at L15 the misses are large and in both
directions (pred 139.7 vs true 244.9; pred 151.8 vs
true 426.1; pred 1218.4 vs true 557.4; pred 192.9 vs
true 1038.5; pred 129.0 vs true 220.9). At L16 the
reconstruction is clean (8/8, worst 1.308) — as in
1251, the failure is L15's alone, and L15 is the
binding centre: a pass at L16 does not open the
screen.

## Why the repair cannot work at this granularity

The anatomy is decisive and was measured on banked
reads (p1254_anatomy.json, 0 charge):

- The four deciding cells of a centre are near-copies
  of one another: their true B values agree to within
  0.52% (max relative spread 0.00524) at every one of
  the 38 truly-read points. The binding-cell index does
  vary across theta (counts 14/13/8/3 over the four
  cells), but switching between cells that agree to
  half a percent cannot move B by the factors of
  2–5.4 the L15 response exhibits.
- Consequently the per-cell reconstruction reproduces
  1251's whole-B FORM-LQ held-out predictions to
  within 3.4e-4 relative at every held-out point —
  same pooled count (11/16), same worst factor at L15
  (5.385), same clean L16. Fitting the cells
  separately changes nothing because, at this
  granularity, there is only one surface to fit.
- The switching 1251's anatomy inferred is therefore
  NOT between the deciding cells. It lives INSIDE
  each cell's own bound: a cell's B is itself a max
  over the cell's internal variation structure (the
  bound prices the sharpest feature inside the cell),
  and that internal binding feature is what switches
  across theta at L15. A finer decomposition would
  have to resolve sub-cell structure — that is a
  different instrument question, not a response-form
  question, and it is not registered here.

## The screen — NOT RUN

Per the registration gate, predictability failing
closes the screen. p1254_screen.json banks the
not-run record with its reason. The direct true-read
fallback screen is NOT part of this phase (parent's
disposition at entry 2448): with both B-design forms
decided, the route closes. 1251's banked true-read
anatomy stands as the route's last word on levels: no
truly-read point met the 2x line at either centre
(L15's best 82.354 vs the 77.116 target; L16's 82.686
vs 47.353).

## Verdict basis

- K1p — not met. Per-cell predictability fails at
  L15; the screen did not run; no confirmed variant
  exists.
- K2 — met on the first limb: the per-cell forms also
  fail the tolerance at the binding centre. The
  B-design route closes with both response forms
  decided (whole-B and per-cell); B stays a read-only
  verdict.

## Incidents

- I-1254-1: the inherited p752 RuntimeWarning in
  read-route logs (standing lineage warning; no
  deciding read affected — every EC read reproduced
  at diff 0.0). The I-1251-2 cache-tag defect did NOT
  recur: the tag discipline was applied and verified
  from the start (see Entry controls).

## Accounting

Spend {0 audits / 0 screens / 334 refined}
against caps {40 / 200,000 / 6,000} — inside every
axis. By stage: EC-B redux 334 (unsplit 146 + split
146 + decoupling 42); fits, choices, validation,
anatomy and the screen gate are arithmetic on banked
values, 0 charge. No cap guard was softened; the
guard read the cumulative file before every charged
block. JSON only; no pickle anywhere.

## What remains

- The B-design route is closed in both registered
  response forms. The certificate's B remains what it
  was: a verdict read at deciding cells, priced per
  builder at ~146 refined per 8-cell evaluation.
- The anatomy leaves one named, unregistered
  observation: the non-smoothness is intra-cell. Any
  future B-predictability proposal would have to
  resolve the cell bound's internal structure (a
  sub-cell decomposition of the variation bound) —
  a new registration's hypothesis, not this phase's,
  and not priced here.
- The honesty clause held throughout: nothing here is
  a continuum defence or a certificate pass, and no
  standing moved. BREP, BREP2 (in audit) and 982's
  member remain NOT FTL-legal.
