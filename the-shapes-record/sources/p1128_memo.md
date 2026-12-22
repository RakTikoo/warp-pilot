# Phase 1128 — Memo: THE BUDGET-SHAPED SCHEDULE, SCOPING AND KILL-TEST

Verdict: **S3 — no compliant schedule exists at T = 8.126464.**
Charged in ledger entry 2207. Registration:
phase1128/results/p1128_registration.md (written before any
deciding read of this phase).

## 1. Entry controls (stage 0 — all pass)

Spend 6 audits / 352 screens / 17 refined.

- EC-1128-FIELD (uncharged arithmetic): the budget field
  re-derived from phase1127/results/p1127_budgets.json; the five
  envelope points, the six segment integrals and all five T_min
  variants match the registration's quoted values and the banked
  p1128_field.json at diff 0.0.
- EC-1128-BUDGETS: the five envelope-argmin pairs re-located by
  1127 stage 2b's code path verbatim — every bracket, floor
  control, ceiling control and bisection count reproduced at
  diff 0.0 (52 screens; 3 refined for the anchor pair's hairline
  contingency, exactly as banked).
- EC-1128-DEBT: the 6 mid-slices re-read at f64 under the
  extended form, checkpointed slice by slice — every record
  canon-equal to phase1127/results/p1127_midslices.json, the
  608-debt census reproduced slice by slice (62 / 0 / 254 / 215
  / 63 / 14); the 14 events of u = 0.8943375672974064
  adjudicated at mp and matched at diff 0.0 on (typeI_mp, mm,
  mp_failed) against p1127_adj.json (9 hairline kills with mm
  at −1e-14 scale, 5 true Type-I breaks).

## 2. The budget field (charge i)

Banked in full in p1128_field.json. Binding set: the 43 radii
carrying 1127's 77 located pairs (the anchor 2.5906185899; the
band_lo radii 9.4406185899–12.600973929; 17.6156185899; the
band_hi radii 22.7906185899–24.500973929); radii never read for
a budget are excluded, with the kill-test — not an assumption —
as the check on the exclusion. Grouped by the visited state
beta (the path state is a function of beta alone), the envelope
points (min bracket lower bound per beta) are:

| beta | E(beta) | argmin pair |
|---|---|---|
| 1.0171787103611842 | 5.861241748085454e-4 | 0.10566243270259354\|24.2656185899 |
| 1.082885 | 0.0026570182413824138 | 0.4\|24.350973929 |
| 1.14782 | 0.016042421902379693 | 0.55\|24.3906185899 |
| 1.18837807327745 | 0.006609157018703499 | 0.6943375672974064\|24.4906185899 |
| 1.22805807327745 | 0.02975849546251013 | 0.8943375672974064\|2.5906185899 |

Field: log-linear interpolation in beta between the points,
floored at the nearest located value on the unlocated edges.
Strength, as registered: located at its five points (each a
located bracket's proven-clean side); interpolated between
them, carrying no strength beyond the stated form. The clean
midpoint (beta = 1.0375637103611843, betadot =
0.01668516659225983, debt 0) is a one-sided bound on the
envelope, not a field point; the field reads ~9.4e-4 there,
below the bound — consistent. The field is a betadot-only
envelope; its beta-double-dot-insensitivity is inherited from
1121's D0 control and 1127's census (BDD share exactly 0.0
over 608 points), not re-derived. Safety factor sf = 0.5,
registered before the account.

## 3. The feasibility account (charge ii) — the deciding read

A schedule with dbeta/dt <= sf * E(beta) at every visited state
needs T >= int dbeta / (sf * E(beta)) over the path's
Delta-beta = 0.25. The account (closed form; quadrature agrees
to 2e-11):

- T_min(sf = 1) = 106.36908158409892 — 13.089x the rung
  T = 8.126464; the feasibility gap is exactly
  98.24261758409892.
- T_min(sf = 0.5, the design factor) = 212.73816316819784.
- The account is decided by one segment: beta in
  [1.0171787103611842, 1.082885] alone costs 57.81 time units
  at sf = 1 (the deep, narrow budget well at
  r = 24.2656185899 near beta = 1.017, E = 5.86e-4, opening
  only to 2.66e-3 by beta = 1.083), and the floored entry edge
  costs 29.31 more. The located segments alone (both edges
  discarded) total 76.32275363481311 — 9.4x the rung.
- Sensitivity: bracket upper bounds, log-linear: 91.088;
  lower bounds, linear: 93.116. No reading of the located
  field admits the rung.

Per the registered verdict logic, the pose therefore does not
execute and the kill-test of registration section 6 does not
run; their non-execution is the S3 form, not an omission. For
the record, the shaping's worth is measured against 1127's
uniform-stretch price (T ≈ 416): the shaped field's floor
(sf = 1) is 106.37, a factor ~3.9 better; its design figure
(sf = 0.5) is 212.74, a factor ~2.0 better. The rung needed a
factor 51.2 against the uniform price, 13.089 against the
shaped floor and 26.18 against the shaped design figure. The
budget field is real and the shaping is worth 2–4x — and it
is not within an order of magnitude of carrying this rung.

## 4. The confirming kill-test (priced, not charged here)

Posed at the design figure, per registration section 8:

- Object: the budget-shaped schedule (the integrated
  rate-shaped form of section 4 of the registration, dense
  compliance check on the 10,001-point u-mesh) posed at
  T = T_min(sf = 0.5) = 212.73816316819784, read on the
  TD-DENSE-13 grid as a plain grid, adjudication checkpointed
  in tranches of 40 (the I-1126-3 rule), bar mp debt 0,
  classification in 1127's form, QS attribution of post-mp
  kills.
- Construction: arithmetic — 0 audits / 0 screens / 0 refined.
- Entry controls: this phase's stage-0 set — 6 audits / 352
  screens / 17 refined (measured actuals), plus the posed
  schedule's slice-table verification (uncharged arithmetic).
- Grid read: 13 audits / 650 screens (13 slices at the banked
  50 screens per slice); QS attribution 1 screen per post-mp
  kill.
- Adjudication: refined = that run's own f64 census count;
  the refined cap is set from that census before adjudication
  begins (1126/1127's rule — not guessed here; at the design
  T the schedule's betadot sits ~26x below the rung's, so the
  census is expected far under 608, and the cap follows the
  count, whatever it is).
- Envelope: 28 audits / 4,000 screens / 900 refined.

A pass there would be the campaign's first densified carry,
at T ≈ 212.74 in the budget-shaped form; a failure attributes
in the standing channel form and re-prices the field (its
interpolated strength is the named suspect, per the S2 form).

## 5. Incidents

- I-1128-1: stage 0's first run banked all of EC-1128-DEBT's
  reads (6 slices canon-equal, 14 adjudications) and then
  crashed in the comparison loop: adjudicate_event's return
  for a true Type-I break carries no 'mm' key (1127's banked
  entries have the same form), and the comparison indexed
  want['mm'] directly. The reads were unaffected; the fix is
  comparison-only (both sides through .get, under which the
  absent key and a stored None are the same value), and the
  re-run resumed from the banked blocks with no re-charge —
  final stage-0 spend is the single-pass figure above. The
  pre-existing p752_lib import RuntimeWarning appears in the
  stage logs, as throughout the lineage; no deciding read
  touched it.

## 6. Spend

6 audits / 352 screens / 17 refined against caps
28 / 13,000 / 900. The kill-test's envelope is unspent by the
verdict's form: the deciding instrument was the feasibility
account, reproduced at diff 0.0 under EC-1128-FIELD.

## 7. Campaign state after this verdict

The re-timed descent's densified record stands: slice-grid
carries at T = 12.6976 / 10.15808 / 8.126464 in slice-grid
strength (1122–1125); densified, no rung read carries (1127),
and the budget-shaped genus — the construction the densified
anatomy pointed at — is decided at this rung: infeasible by a
factor 13.089 against the field's own floor (106.36908158409892
vs 8.126464), robust across the field's located uncertainties
(76.32–106.37 over every registered variant). The remaining
posed route to a densified carry is the confirming kill-test
of section 4 at the design T ≈ 212.74, priced above; the
alternative on file is route (B)'s budget certificate scoped
by 1127 (~20 audits / 6,000 screens / 900 refined), which
would certify the envelope itself rather than spend it.
