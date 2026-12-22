# PHASE 1130 MEMO — THE WELL ATTACK, SCOPING AND KILL-TEST

VERDICT: **W1** — the dependence is measured and the
kill-test passes. The well's envelope point rises
37.25× (bar: ×3), the QS record is intact at every
audited point, and the full well campaign stands
priced. The feasibility floor falls from T_min(sf=1)
= 106.36908158409892 to **22.297900963712927** (design
floor at sf = 0.5: 44.59580192742585, against the
212.8425681004271 schedule currently carried).

Spend: 14 audits / 5,919 screens / 527 refined against
caps 20 / 6,000 / 900.

## 1. ENTRY CONTROLS (all pass)

EC-A: 1128's field re-derived from 1127's banked
budgets by p1128_field.py's own construction — T_min
(sf=1) = 106.36908158409892 at diff 0.0, segments
identical to the banked record. EC-B: the well pair's
bracket re-located on 1105's path by 1127's stage2b
code path — [0.0005861241748085454,
0.0007326552185106818] exactly, floor control min_mm
= 1.0587595340900586e-05, ceiling n_bad = 26. EC-C:
1129's carried schedule record on file (T =
212.8425681004271, grid debt 0). EC-D: 1105's path
loads with 156 morph writes, self-dirty empty, QS
record holds 28/28.

## 2. THE DEPENDENCE (charge i)

Instrument: JetSchedule prescribed-jet ladders at
(beta*, r*) = (1.0171787103611842, 24.2656185899),
per-direction mm_ec / D3 / im / typeI against
betadot, with the segment's right end (1.082885, r*)
as the stability read.

**The binding fold is the EC margin.** At the
bracket's upper edge (betadot =
7.326552185106818e-4) the first 13 bad directions
are EC-bad (mm_ec < 0) with Type-I intact and im =
0; Type-I fails only deeper (betadot >= 1e-3, where
all 26 directions flip and the EC legs go NaN). D3
at r* is at noise scale — |D3| ~ 1e-31 in every
direction, frozen and moving — so its fitted
crossing is an artefact and is not used. (At beta2,
where the state is healthy, D3 is a real quantity:
M0 = 4.435079727916753.)

**The law is a square-root law.** The frozen EC
margin erodes quadratically in betadot through the
BDR channel (JB1·betadot through the Gamma-Gamma
terms — 1127's attribution: BDR share 1.0000 at the
well pair):

  mm_ec,min(bd) = M0 − c1·bd − c2·bd²,
  M0 = 1.0587595340900586e-05,
  c1 = −0.0027284353509488195 (≈ 0),
  c2 = 24.65639932784524,

so budget ≈ sqrt(M0/c2). Fitted crossing
0.0007129513011159642, inside the located bracket
[0.0005861241748085454, 0.0007326552185106818] — the
registered control passes. Consequence stated
before any write was posed: at fixed c2, a ×3
budget needs a ×9 frozen margin; the construction
target was filed as M0 >= 1.0e-4.

**The coefficient is a property of the visited
state's jet structure, not of the radius.** At
(1.082885, r*): M0 = 0.9344121865265671 and c2 =
0.0021874649671872184 — four orders of magnitude
below the well's c2, which is why no budget binds
at r* at the segment's right end despite the same
radius. Cross-address (banked pairs at beta*): the
frozen margins at the band radii 24.11–24.17 are
3.8e-6–4.0e-6 — the same order as the well's
1.06e-5 — yet their budgets are 0.0255–0.0275,
~45× the well's: their coefficients, not their
margins, are small. The well is the well because
JB1 at the visited state is large there relative
to a small margin.

**The coefficient also moves under the writes**
(measured at re-fit, section 3): it is a property
of the path's write structure at the address, and
the genus's solves act on it directly.

## 3. THE KILL-TEST (charge ii)

Construction in 1092's F1 form: design instant
beta_j = beta*, segment [0.9671787103611842,
1.0171787103611842] (end-pinned — the ramp's
beta-jet vanishes at the binding state; the base
point risk was registered and is answered by guard
(a) below). Pre-write recount at beta*: debt 0.

One round: 17 target radii in the immediate band
[24.09, 24.42] (the near-binding population, rmin
< 5e-6, plus r*), one cluster, assembled residual
4.440892098500626e-16, accepted. **+68 writes**; the
path now carries 224 morph writes; the dirty set is
28/28, as registered.

Acceptance: recount at beta* debt 0 → 0; band clean
on the post-write margins read; and the EC-fold
frozen margin at (beta*, r*):

  M0: 1.0587595340900586e-05 → **0.8615781989021256**
  (×81,376, against the ×9.4 target),

with the re-fit on the written path: c1 =
0.16357396735048016, **c2 = 8.746874331086654e-05**
— the quadratic BDR coefficient itself collapsed
by a factor of ~282,000. The cluster solve drove
the address's jets to a configuration whose
JB1-weighted Gamma-Gamma response is nearly zero:
the genus moved both levers, the margin and the
coefficient. The re-fit EC crossing extrapolates
to 5.252456116960815 — the EC fold at r* no longer
binds anywhere near the schedule's range.

**Re-location (the bar).** All 8 pairs at beta*,
the 8 footprint-window pairs at beta2, a new
location at (beta2, r*), and the entry-edge
location at (beta_e = 1.0085893551805922, r*):

- the well pair: **ceiling_clean** — the written
  path does not break at r* even at the old
  slice's actual betadot 0.037511947187746905
  (E contribution 0.037511947187746905, a certified
  lower bound 64× the old bracket's lower bound);
- the four band pairs 24.1156–24.1656 at beta*:
  ceiling_clean likewise;
- 24.250973929: bracket reproduced exactly
  [0.035460512575916994, 0.03560704361961913];
- 17.6156185899: [0.03370214005149136,
  0.033848671095193496], reproduced;
- the anchor pair 2.5906185899:
  [0.02183312551161832, 0.021979656555320453],
  reproduced — **and now the envelope**:

  E_new(beta*) = **0.02183312551161832**
  ≥ bar 1.7583725244256362e-3 — **PASS, ×37.25**
  over the old envelope point.

- at beta2 every footprint pair is ceiling_clean
  at the slice actual 0.0971709528276997, including
  the new (beta2, r*) location;
- the entry edge: E(beta_e) located at
  0.2517403330802702 — the writes, ~87% on at
  beta_e, already hold the edge.

**Re-account** (1128's closed-form code; standing
segments stated as standing):

  well segment: 57.80869333897286 → 2.8654371106432364
  entry edge:   29.30899474807634 → 0.18107035602097477
  standing:     19.251393497048717
  **T_min(sf=1) = 22.297900963712927**
  (design floor at sf = 0.5: 44.59580192742585)

**Guards.** (a) QS: fresh audits ascending — beta
= 1.0, 1.005, 1.01, 1.015 all pass (debt 0,
reposed_ok, Tier_M_nonvac identical to 1105's
record at diff 0.0). The base point, where the
writes sit at ~77.5% amplitude, passes. Envelope
stop before 1.016746824526945; the remaining 24
points are priced into the campaign (section 4).
No failure at any audited point. The path does
NOT bank in-phase — per the registration it banks
only on a full 28/28 pass; the working path is
banked as p1130_path_working.json and the campaign
carries the completion. (b) Centres: 4 of 7 centre
slices of the extended form re-read — debt 0 at
all 4, Tier_M_nonvac bit-identical to 1125's
banked values at all 4 (the writes do not touch
the Tier M attainer); envelope stop before the
last 3, priced into the campaign. No worsening at
any read centre.

## 4. THE CAMPAIGN PRICE (charge iii)

From the kill-test's measured unit rates, in
1129's form (full record: p1130_campaign_price
.json):

1. QS guard completion: 24 points — expected
   {48 audits / 20,304 screens / 2,976 refined};
   the path banks on the full pass.
2. Full field re-location on the written path:
   78 pairs total, 19 done here at a measured
   5.16 screens/pair — expected {0 / 304 / 16},
   envelope {0 / 1,200 / 200}.
3. The confirming budget-shaped schedule +
   TD-DENSE-13 read at the re-accounted floor
   (T_min(sf=1) = 22.297900963712927; design floor
   at sf = 0.5: 44.59580192742585): expected
   {19 / 1,002 / 17} (1129's actuals), envelope
   {28 / 4,000 / 900}; deciding clauses as in
   1129 (compliance ≤ 1; grid census 0 and mp
   debt 0; the pose completes on the banked path
   and the re-located field).
4. Centre guard completion: {3 / 150 / 0}.

Totals: expected {70 / 21,760 / 3,009}; envelope
{79 / 26,950 / 4,700}.

Named for the campaign's registration (outside
this phase's charge): on the raised field the
account's largest standing segment is [1.082885,
1.14782] at 11.340923447607707 — half the new
floor — and the beta* envelope point is now set
by the anchor pair at r = 2.5906185899, an address
the well writes did not touch.

## 5. INCIDENTS

- **I-1130-1 (guard rescale).** The stage-2 guard
  was rescaled at construction start from the
  registration's {2 audits / 1,800 screens / 120
  refined} to {3 / 2,900 / 120} on the measured
  recount unit price (1 audit / 847 screens per
  recount, QS route): the registered figure funded
  less than one round. The rescaled guard funded
  the pre-write recount, one round and its
  acceptance recount. A second round was not
  needed (round 1 landed).
- **I-1130-2 (acceptance instrument).** The TD
  route's frozen_radius_margin is restricted to
  the pose-jet radius set and cannot read the
  band's recount radii (radius off-set assertion,
  0.1116). The band acceptance was read through
  the QS-route margins read plus the recount's
  per-radius bad set — the recount's own route
  family.
- **I-1130-3 (target narrowing).** Targets were
  the charge's "immediate band" reading — radii
  in [24.09, 24.42] with pre-write frozen rmin
  < 5e-6 (17 radii) plus r* — not the
  registration's unrestricted band reading (32
  radii at rmin < 1e-3), which the measured
  recount prices made unaffordable inside the
  envelope alongside the guards. The narrowing
  and its reason are on the construction record.
- **I-1130-4 (stage-4 kill and resume).** Stage
  4's first run was SIGTERM'd externally after
  ~77 minutes with 2 QS audits banked and a third
  partial. The partial audit's QS charges stand
  in the phase's QS scratch and were mirrored on
  resume; no deciding read was lost (every
  completed audit and slice banked before the
  kill; the stage is restart-safe). The resumed
  run completed the funded prefix of both guards
  and banked both envelope stops with remainders
  priced.

## 6. STANDING AFTER 1130

The pose line's floor is no longer set by the
well. The written path (224 writes,
p1130_path_working.json) carries a re-accounted
T_min(sf=1) = 22.297900963712927 on the partially
re-located field; its QS record stands 4/28
fresh-passed with no failure and 24 points priced;
the campaign (section 4) completes the record,
re-locates the full field, and poses the
confirming schedule at the new design floor
44.59580192742585. Until that pose lands, the
campaign's carried schedule remains 1129's at
T = 212.8425681004271 on 1105's path — the floor
figures above are the budget-field account on the
written path at the located points, in the same
strength as 1128's account and 1129's validation.
