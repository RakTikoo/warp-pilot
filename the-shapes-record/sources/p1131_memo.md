# PHASE 1131 MEMO — THE WELL CAMPAIGN: BANK THE PATH, RE-LOCATE THE FIELD, FLY THE NEW FLOOR

VERDICT: **K3** — the path banks 28/28 and the field
re-locates in full (the account falls again, to
T_min(sf=1) = **12.916686866374045**), but the
confirming flight at the new design floor **fails**:
mp debt **66** on the 13-slice grid, all at two
slices in band_hi. The failure is attributed in the
standing channel form (BDR carries everything) and
the raised field's strength is restated in section
6: the field is exact at its located points, and
convicted as a design instrument over interpolated
states. No densified carry at the new floor is
claimed; the carried densified record remains
1129's 212.8425681004271 on 1105's path.

Spend: 64 audits / 22,771 screens / 3,064 refined
against caps 79 / 26,950 / 4,700 (expected actuals
{70 / 21,760 / 3,009}).

## 1. ENTRY CONTROLS (all pass, uncharged)

EC-1131-OBJECT: the working path loads with 224
morph writes; measure_dirty against 1105's path ==
1130's construction dirty set (28/28).
EC-1131-CARRIED-QS: 1130's four passes (beta = 1.0,
1.005, 1.01, 1.015) each debt 0, reposed_ok,
Tier_M_nonvac identical to 1105's record at diff
0.0. EC-1131-CARRIED-CENTRES: 1130's four centres
debt_ok / tierM_ok, Tier_M bit-identical to 1125's.
EC-1131-STATE: 1129's carried record on file
(T = 212.8425681004271, grid mp debt 0); 1125's
centre record and 1105's QS record (28/28, holds)
on file. EC-1131-SPEND: the spend files are this
phase's own; caps {79 / 26,950 / 4,700}.

## 2. STAGE 1 — QS COMPLETION: THE PATH BANKS

The remaining 24 QS points, fresh audits in
1101/1105's form on the 224-write path, ascending:
**all 24 pass** — debt 0, reposed_ok, and
Tier_M_nonvac identical to 1105's record at diff
0.0 at every point (the well writes move no Tier M
attainer anywhere on the grid). With 1130's four
carried passes the record is **28/28**, and the
path banks as phase1131/results/p1131_path.json —
224 morph writes, kind on its face stating it
supersedes phase1105/results/p1105_path.json as
the standing path. Stage spend {48 / 20,305 /
2,976} against the priced expected {48 / 20,304 /
2,976} (screens +1) and the sub-guard {48 /
21,600 / 3,600}.

## 3. STAGE 2 — CENTRE COMPLETION: 7/7

The remaining 3 centres of the extended form at
T = 8.126464, re-read on the banked path: u = 0.6
Tier_M 3.235841781730112e-14, u =
0.7886751345948129 Tier_M 3.204135455462539e-14,
u = 1.0 Tier_M 3.166782786427843e-14 — debt 0 at
all 3, Tier_M >= 1125's banked values at all 3.
With 1130's 4 carried centres the extended form's
centre record on the banked path is **7/7, pass**.
Stage spend {3 / 150 / 0}, as priced.

## 4. STAGE 3 — THE FULL FIELD: CONTROL PASSES, THE ACCOUNT FALLS AGAIN

Control: 6 of 1130's 19 pairs re-located on the
banked path reproduce at **diff 0.0** on (outcome,
bracket, E_contribution, floor_control,
ceiling_control) — the anchor pair (hairline-
bearing), the well pair (ceiling_clean), a located
beta* pair, a located beta2 pair, a ceiling_clean
beta2 pair, and the entry-edge pair. The remaining
60 banked pairs then re-located; the merged record
holds 79 located pairs (78 campaign pairs + the
entry-edge pair), each with its provenance on its
face. No floor_breaks pair anywhere.

Partial-field control: 1130's re-account,
recomputed from its banked relocation record by
its own arithmetic, reproduces T_min(sf=1) =
22.297900963712927 and T_min(sf=0.5) =
44.59580192742585 at diff 0.0 — **pass**, before
the full account was quoted.

The full envelope (min E_contribution per visited
beta, log-linear between, edges floored):

  beta                 E            argmin pair
  1.0085893551805922   0.2517403330802702   edge (r*)
  1.0171787103611842   0.02183312551161832  anchor 2.5906185899
  1.082885             0.024102951189683322 anchor 2.5906185899
  1.14782              0.02509199323192722  0.55|24.4656185899
  1.18837807327745     0.006609157018703499 0.69434|24.4906185899
  1.22805807327745     0.02975849546251013  anchor 2.5906185899

**T_min(sf=1) = 12.916686866374045** (design floor
sf = 0.5: **25.83337373274809**) — below the
partial-field 22.297900963712927, because the
partial account carried the old field's standing
segments while the full re-location prices the
writes at every beta they touch (they are fully
on above beta*): the old standing segment
[1.082885, 1.14782] falls 11.340923447607707 ->
2.6406170146546395, and [1.14782, 1.18837807327745]
is now the largest segment at 3.3882753460538924
(26.2% of the account), then [1.18837807327745,
1.22805807327745] at 3.1039538377918356 and the
old well segment at 2.8654371106432364. The beta*
envelope point still sits on the anchor pair
(0.02183312551161832), as 1130 left it. Stage
spend {0 / 676 / 22} against the sub-guard
{0 / 1,200 / 200}.

## 5. STAGE 4 — THE FLIGHT: POSED CLEAN, READ DEBT 66

The pose (1129's construction on the rebuilt
field, filed before the read): design T =
25.83337373274809; achieved T =
**25.835630901481387** (deviation
+0.002257168733297732, +0.0087% — the corner
epsilon on the raised field, analytic per end,
plus the 1e-7 rate margin's stretch; closed form
agrees with the numeric table). Dense compliance:
max betadot/(sf*E) = 0.9999999001551036 over
20,001 evaluations — compliant everywhere, slack
9.98e-08. Flight entry controls pass (the field
re-derived from the merged pair record at diff
0.0; the banked path's QS record 28/28 on file).

The read — TD-DENSE-13 as a plain grid at the
achieved T, slices checkpointed before
adjudication, adjudication in tranches of 40:

  u        beta               betadot      Tier_M_nonvac   mp debt
  0.0      1.0                0.0          +3.4118e-14     0
  0.10566  1.0435395676059718 0.01135844   +2.0197e-14     0
  0.21132  1.0752934185051926 0.01191454   +2.0043e-14     0
  0.25566  1.0890665254989893 0.01209770   +2.0077e-14     0
  0.3      1.1029841141066217 0.01220242   +2.0233e-14     0
  0.4      1.1348216613512516 0.01244541   -0.03611566     14
  0.5      1.1628018735849683 0.00766448   +2.6905e-14     0
  0.55     1.1713725782523754 0.00578158   +2.8920e-14     0
  0.6      1.178050820099292  0.00464136   -inf (Type-I)   52
  0.69434  1.1876679828672523 0.00338267   +3.0916e-14     0
  0.78868  1.1969971888933835 0.00458204   +2.9994e-14     0
  0.89434  1.2139553059673378 0.00871628   +2.6048e-14     0
  1.0      1.25               0.0          +3.1668e-14     0

f64 census 66; all 66 adjudicated at mp; **all 66
confirmed kills, 0 cleared, 0 mp_failed**;
adjudication complete. Classification (1127's
form): D 0 / E 0 / F17 0 / C 0 / other 66 — every
kill is at band_hi radii 24.4656185899 /
24.4906185899 / 24.500973929, at u = 0.4 (14) and
u = 0.6 (52). The other 11 slices — both
endpoints, the whole well segment, and the whole
[1.18838, 1.25] stretch — read debt 0 at the posed
rates. **The bar (mp debt 0) fails.** Stage spend
{13 / 716 / 66} against the sub-guard {28 / 4,000
/ 900}.

## 6. THE ATTRIBUTION AND THE FIELD'S STRENGTH, RESTATED

Channel decomposition of all 66 kills (1127's
five-channel form {VJ, BDD, BDV, BDR, DEV};
IC-1 and IC-2 at diff 0.0 at every point — the
decomposition is tied to the banked record
exactly): **BDR carries the whole defect** —
summed telescoping shares BDR 1.00004, DEV
-3.5e-05, VJ / BDD / BDV exactly 0.0. Per slice:
u = 0.4 BDR 0.9988 (DEV 0.0012); u = 0.6 BDR 1.0.
QS attribution: 48 of 66 motion-carried
(frozen-clean), 18 frozen-bad. Two named
addresses:

**(a) u = 0.4 — the interpolation is not a bound.**
At (beta = 1.1348216613512516, r =
24.4656185899), 14 margin kills at the posed
betadot 0.012445406457426835, on frozen floors
+0.020..+0.033 (clean). The schedule rode the
field at ratio ~1.0 there by construction — the
log-linear interpolation between the located
points at beta = 1.082885 and beta = 1.14782
promised E ~= 0.0249 — but the state's true
betadot budget is below the posed rate: at this
radius the budget dips mid-segment by more than
2x against its own located value at beta =
1.14782 (0.02509199323192722, this segment's
envelope argmin). BDD reads exactly 0.0 at these
points, so the dip is not a betaddot effect: it
is the budget's own variation between located
betas, which the interpolation does not bound.

**(b) u = 0.6 — an unlocated state fails Type-I
through BDR, on a hairline frozen dip.** At
(beta = 1.178050820099292, r = 24.4906185899 and
24.500973929), all 26 directions at both radii
break Type-I at mp (im defect ~ +0.64 per point
from a frozen im of exactly 0.0) at the posed
betadot 0.0046413591408924525, BDR share 1.0.
This beta is visited by **no located pair and no
QS grid point** (it sits between QS points 1.175
/ 1.1875 and located betas 1.14782 /
1.18837807327745). 18 of the 52 also carry a
hairline-negative frozen EC margin there
(qs_mm -3.31e-6..-2.88e-5): a shallow frozen dip
of the banked path at that address, invisible to
every prior read; the remaining 34 are
frozen-clean in margin and Type-I and break
under BDR alone.

**The field's strength, restated.** The rebuilt
field is exact at its located points on the
banked path — 79 pairs, every control at diff
0.0, the account T_min(sf=1) =
12.916686866374045 its own arithmetic — and the
pose it designed was compliant with it everywhere
on the dense check. As a design instrument over
states it never located, it is convicted at the
two addresses above: the interpolation between
located points does not bound the budget
mid-segment, and unlocated states can fail
Type-I through the very channel the field prices
(and can carry a hairline-negative frozen
margin). Route (B)'s instrument, validated by
1129 on 1105's path at that field's located
structure, **does not transfer to interpolated
states on the banked path at sf = 0.5**. The
floor figures of section 4 stand at located
strength. The densified floor does **not** fall:
the carried densified record remains 1129's
212.8425681004271 on 1105's path, and the banked
1131 path's own TD standing is its centre record
(section 3, slice-grid strength) and its QS
record (section 2). Stage-5 spend {0 / 924 / 0}.

## 7. THE SUCCESSOR, PRICED (not charged)

The anatomy names its own next reads:

1. Deciding pairs at the two convicted addresses
   on the banked path — (beta =
   1.178050820099292, r = 24.4906185899), (same
   beta, r = 24.500973929), (beta =
   1.1348216613512516, r = 24.4656185899): a
   floor-break vs hairline read at the dip decides
   whether it is a path defect (repair required)
   or a crawl-through the field must price.
   Price {0 / ~100 / ~30}.
2. If the dip is a floor break: a path-repair
   construction round at the dip address in
   1130's genus, plus QS re-completion of its
   dirty set at the measured per-audit rate
   {2 / 847 / 124} — worst case 28 points.
   Price {59 / 26,616 / 3,592} (1130's stage-2
   actuals {3 / 2,900 / 120} + 28 x the audit
   rate).
3. The visited-state field: budget pairs located
   at the flight's own 13 slice states, so the
   field is located on the states the schedule it
   designs actually visits (~80 pairs at the
   measured per-pair rates). Price {0 / 900 /
   200}.
4. The re-flight at the re-accounted floor
   (1129/1131 form). Expected {19 / 1,002 / 17},
   envelope {28 / 4,000 / 900}.

## 8. INCIDENTS

None. No guard stop at any stage, no external
kill, no rescaling: every stage landed inside its
priced envelope on its first run, and every
banked record was written by the run that read
it.

## 9. STANDING AFTER 1131

The standing path is now the banked 1131 path
(224 writes; QS 28/28; centres 7/7 at slice-grid
strength). Its budget field is fully located at
79 pairs with T_min(sf=1) = 12.916686866374045 at
located strength. The budget-shaped pose at that
field's design floor (25.83337373274809; flown at
25.835630901481387) does not carry: debt 66,
confined to band_hi at two slices, BDR-carried,
with the field's interpolation and its unlocated
states convicted at the named addresses. The
carried densified record stands at
212.8425681004271 (1129, on 1105's path). What
would change the standing is section 7's line: a
field located on the flight's own visited states,
and — if the dip reads as a floor break — a
repair of the path at beta ~= 1.17805,
r ~= 24.49–24.50.
