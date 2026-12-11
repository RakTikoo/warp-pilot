# PHASE 714 — THE ADDITIVE SHOULDER SCOPING

GOALS: (1) a working FTL drive; (2) a functional
wormhole; (3) the best subluminal record — all
without exotic matter (the total stress satisfies
NEC/WEC/DEC/SEC pointwise).

DESK: NO DATA CONTACT.

## VERDICT

**(3) THE WIN DOES NOT TRANSFER.**

Neither registered additive variant closes the
inner flank's β = 1 SEC deficit on either band.
The narrow variant shallows the surviving B699
deficit by 2.2× (R 1.3997 → +0.6291) but leaves it
negative and extinguishes every finite Bch point;
the wide variant leaves no finite point in either
band. On this record the flank effect is specific
to the exactly-flat shelf — S′ ≡ 0 on
[9.0, 10.25] — which both earlier realisations
(706's profile reshaping, 707's source form) carry
and the smooth additive bump does not: its shelf
slope is ~0.023 in magnitude, not 0, and it
reverses sign mid-shelf. The shoulder therefore
closes at scoping scope for the additive form,
unless the parent rules otherwise. The phase's
second read adds the supporting anatomy: at slow
speed the additive seed also fails its screen,
with the failure concentrated on the shelf span
itself (96 of 140 / 96 of 112 bad points in the
'rise' zone), not in the multiplier anatomy's
transitions-only form.

Registration: `phase714/work/p714_registration.md`,
filed before any deciding read. All arithmetic
float64. No ledger append (the parent enters
verdicts).

## WHAT WAS BUILT

The host is 706's control builder
(GradedProcaccia16P at 668's y, the lineage host).
The additive variant swaps only the carried spline:
S_new = S_host + B on the builder grid, via 706's
form_builder; the source chain (k, F, g, λ) and
(ρ, a, m) are the host's own — no k_p
renormalisation exists in this form. B is the
piecewise C1-smoothstep interpolation through
(a, 0), (9.0, −Δ1), (10.25, +Δ2), (b, 0), with
Δ = 0.0555104565063127 read off the host spline
(matching 706's banked value) and Δ1/Δ2 split by
706's rule. Narrow: spans [8.0, 9.0] /
[10.25, 12.25], Δ1 = 0.0076285118434299155,
Δ2 = 0.047881944662882786 (706's own split, digit
for digit). Wide: spans [7.0, 9.0] / [10.25, 14.25],
Δ1 = 0.005133334288629314,
Δ2 = 0.05037712221768338. Both variants pass every
registered integrity check exactly (node values,
support, endpoints and total drop at diff 0.0;
shelf rise = Δ). Diagnostics: max |S_new′| on the
shelf core [9.25, 10.0] is 0.022906 against the
host's 0.051916 — flatter by 2.3×, not flat — and
max S_new′ anywhere is +0.022906 at r = 9.57: the
additive shift locally RISES mid-shelf, where the
smoothstep's slope overshoots the host's.

## ENTRY CONTROLS — BOTH PASS

- EC-714-1 (the host = 706's control): 39 checks
  pass — the β = 0 block at diff 0.0 (Tier M
  +2.4388738952942545e-07, both bands' minima,
  per-EC blocks, Type-I fractions, legality); at
  β = 1, Tier M −5.701033168801524e-04, B699
  sec_min −3.399445244445296e-04 at r = 11.75, Bch
  sec_min −2.454201432225381e-04 at r = 10.25, all
  inside the registered bands; R computed from
  these reads 1.3996552863006901.
- EC-714-2: (a) the zero bump reproduces the
  control's β = 1 deciding fields at diff 0.0 —
  the swap machinery is inert at B ≡ 0; (b) the
  β = 0 metric identity holds at diff 0.0 on the
  full SET point set for both variants, so each
  variant's endowment E is the control's
  (E_B699 = 2.428773197027734e-04,
  E_Bch = 9.199012998200391e-05).

## READ 1 — THE WIN'S TRANSFER (β = 1, 706's form)

| object | B699 sec_min (argmin) | Bch sec_min (argmin) | R | R_ch | Tier M |
|---|---|---|---|---|---|
| control | −3.399445e-04 (11.75) | −2.454201e-04 (10.25) | 1.3997 | 2.6679 | −5.701033e-04 |
| narrow | −1.527871e-04 (11.75) | **no finite point** | +0.6291 | — | −7.445791e-04 |
| wide | **no finite point** | **no finite point** | — | — | −5.701033e-04 |
| 706 shoulder (for reference) | +1.130849e-04 (9.25) | +1.130849e-04 (9.25) | −0.4656 | −1.2293 | −5.701033e-04 |

The band form reads the minimum over the finite
significant points (706's form, identical for all
objects). At β = 1 most significant points carry
undefined (NaN) margins in this family — the
control itself has only 7 of 182 finite in B699
and 5 of 147 in Bch — so the finite-point pattern
is part of the price, and a diagnostic
(p714_diag_nan_pattern.json, set reads at β = 1)
names it. Finite SEC radii (h = 0.0375; the finer
spacing agrees):

- control, 29 of 1239: single finite directions at
  7.0, 8.0, 9.0, 9.25, 9.75, 10.25, 10.75, 11.25,
  11.75 (plus 3.75/4.0/5.0/6.0) — the shelf radii
  retain defined margins.
- narrow, 32 of 1237: NOTHING finite in
  [8.0, 10.25] — the bump's support interior loses
  every finite direction the control retains —
  but 8 finite at 11.75 (control: 1) with the
  shallower min above, and 3 at 12.25.
- wide, 22 of 1237: nothing finite in
  [7.0, 12.25]; the set's finite SEC min is
  −2.804616e-05 at r = 13.75, outside both bands.

Binders: narrow's Tier M is DEC −7.445791e-04 at
r = 11.75 (the surviving finite island carries all
four EC minima there; worse than the control's
binder). Wide's Tier M is the control's own
−5.701033e-04 (DEC at r = 16.8, h = 0.01875).
Dense nan-aware worsts at β = 1: narrow
−2.441856e-04, wide −2.106053e-04 (control
−4.397572e-04) — shallower, and not the deciding
column. Under the registered rule (transfer iff
both bands' sec_min > 0), neither variant
transfers: narrow's B699 stays negative
(R = +0.629071175446781) and its Bch is undefined;
wide's bands are both undefined.

## READ 2 — THE SCREEN (β = 0.1363, 707 Step 1's form)

Both variants fail; no polish was run (the
charge's screen reads the seed).

- narrow: 140 bad points at EACH spacing
  (Type-I fraction 0.8878 of 1248 significant).
  Radii: 8.0 (23, dip), 9.0 (25), 9.25 (25),
  9.75 (21), 10.25 (25) — 96 in 'rise', the shelf
  span itself — and 10.75 (21, fall); none
  elsewhere. Tier M −2.9641242359236395e-05, the
  dense worst (SEC at r = 8.4556185899, in the
  dip, mid-repayment). SET per-EC: positive at
  h = 0.0375; SEC −2.5701417392596496e-06 at
  r = 10.25 at h = 0.01875.
- wide: 112 bad points at each spacing (Type-I
  fraction 0.9103). Radii: 7.0 (16, dip), 9.0 (25),
  9.25 (25), 9.75 (21), 10.25 (25) — again 96 in
  'rise'; none in 'fall', none elsewhere. Tier M
  −3.8284135129502126e-05, entirely the dense
  worst (SEC at r = 10.4156185899, in the fall,
  just outside the shelf's outer corner); the SET
  per-EC minima are positive at both spacings
  (set worst +2.608630160420141e-07).

The screen's anatomy is the same fact as READ 1's
from the other side: the additive shelf's own span
is where the tensor fails — the residual slope
ripple (down to −0.0519 → ±0.0229, with a sign
reversal at r = 9.57) does not buy what the
exactly-flat shelf buys. This is NOT verdict
(4)'s anatomy (failures at the transitions only):
96 of the bad points sit inside the shelf span in
both variants. It is reported as READ 2's record;
the verdict is (3) on READ 1, and no election was
taken on the screen.

## WHAT THIS DECIDES AND WHAT IT LEAVES

Decided: the additive smoothstep bump, in both
registered spans, does not carry the shoulder's
win. The win's carrier on the full record
(706/707/711/712/713/714) is now narrow: the
shelf must be EXACTLY flat in S (S′ ≡ 0 on the
shelf) — realised by 706's profile reshaping and
by 707's source form, both of which then fail at
slow speed on their transitions (711–713), and
not realised by a smooth additive correction,
which fails the flank at β = 1 and the shelf span
at slow speed. Left on 711's reopening-(iii)
menu, unspent by this phase: host re-selection
(the other non-multiplier option 711 named). No
successor is charged here; the choice is the
parent's.

## BUDGET AND FENCE

Full audits 7 of 60 (EC-714-1: 2; EC-714-2(a): 1;
READ 1: 2; READ 2: 2), plus 3 diagnostic set reads
(the finite-margin pattern; not deciding reads).
Screens 0 of 10,000 (no polish in this phase).
First launch 2026-12-08T19:13:16Z; verdict
assembled ~0.25 h later, far inside the 72 h
fence. VM only; float64. Every read banked under
phase714/results/; no failed runs. No running
phase was disturbed (read-only contact with
stored records of 668/706/707/711/712/713 only).

## FLAGGED FOR PARENT RATIFICATION

- E-714-1..7: applied as registered (the bump
  family and its calibration; the two variants;
  EC bands; the β = 0 identity route; zone
  boundaries; budget counting; construction
  failures banked as such — none occurred).
- I-714-1 (incident, minor): the verdict-assembly
  driver crashed on its first run (a TypeError
  taking −None for a band with no finite point —
  the case READ 1's records contain). Fixed in
  place (R/R_ch are None-safe); no read was
  affected or re-run, and the banked verdict was
  assembled from the unchanged banked records.
- J-714-1 (judgement call, flagged although it is
  an application of the registered rule): a band
  with no finite significant point scores as
  not-positive under the transfer rule (None is
  not > 0). The rule was registered before the
  reads; the None pattern is itself reported as a
  finding above (the diagnostic), not silently
  absorbed into the verdict.

## THREE GOALS

1. Working FTL drive: NOT ADVANCED by this phase,
   and the route honestly narrowed. The shoulder's
   β = 1 flank win remains a measured fact of the
   exactly-flat shelf; its third carrier candidate
   (the additive form) is now priced and closed at
   scoping scope, alongside the multiplier carriers
   (711–713). Nothing here is FTL-legal; at β = 1
   every object in this line still breaks on DEC
   at the tail even where the flank is endowed.
2. Functional wormhole: NO BEARING. No throat data
   was read or touched.
3. Best subluminal record: UNTOUCHED. The defended
   standings stand (Gate-67's object; fastest
   verified moving configuration β = 0.166115625;
   the paused record 0.194921875c). No variant here
   is a defended object: both fail the seed screen
   at β = 0.1363.

Boundary: no theorem is bypassed, disproved, or
dodged. The measured results are that a smooth
additive shelf does not reproduce the flat shelf's
flank effect at β = 1, and that its seed fails the
slow-speed screen on the shelf span itself.

DESK: NO DATA CONTACT.
