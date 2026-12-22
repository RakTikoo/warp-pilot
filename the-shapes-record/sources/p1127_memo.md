# Phase 1127 memo — TD-DENSE-13-MP: the mp completion and the channel attribution

**Verdict: M1.** The mp completion lands, the f64 census stands in
substance — mp confirms every one of the 608 events — and the
attribution names the carriers and the binding budgets. The rung
T = 8.126464 does NOT carry at densified strength.

## Entry controls (both pass)

EC-1127-RECORDS (record-level): 1125's K1 and stage 0, 1126's stage 0
all-pass, and 1126's banked census integrity — 608 events, per
mid-slice 62 / 0 / 254 / 215 / 63 / 14, 51 at the anchor radius, 433
Type-I-flag (typeI_free false, equivalently mm non-finite) and 175
margin-only. EC-1127-CENTRES (live, 1126's code path): 1125's
re-probe reproduced on the 7-slice centre grid canon-equal at diff
0.0 (entry, slices, adjudications, attributions; the schedule
provenance string excluded), debt 0 as banked. Stage 0 spend
7 audits / 350 screens / 0 refined, as priced. The spend file is
this phase's own (phase1127/results/p1127_spend.jsonl), verified
before the first charge.

## Part 1 — the mp completion (registration section 5)

The 6 mid-slices were re-read one at a time and checkpointed to
p1127_midslices.json before any adjudication; the re-read census is
canon-equal to 1126's banked recovery record at all 6 slices. The
608 events were adjudicated at mp in 16 tranches of 40, each tranche
banked to p1127_adj.json as it completed; QS attribution ran in
tranches of 40, banked to p1127_attributions.json. Nothing was lost
at any point; no guard stop occurred.

**The mp debt is 608 — every f64 event is an mp-confirmed kill;
0 cleared, 0 mp_failed.** Per mid-slice (u, betadot): 0.10566
(0.0375): 62 · 0.25566 (0.0167): 0 · 0.4 (0.0972): 254 · 0.55
(0.1053): 215 · 0.69434 (0.0434): 63 · 0.89434 (0.0479): 14 —
identical to the f64 census, slice by slice. At mp, 433 kills are
Type-I breaks (typeI_mp false) and 175 are margin kills (typeI_mp
true, mm_mp < 0); mm_mp is negative at all 608.

Classification (1105/1126's verbatim form): **D 0 / E 0 / F17 0 /
C 51 / other 557.** C's 51 anchor-radius events are all mp-confirmed
kills (see the C paragraph below).

QS attribution: **qs_bad = 0 at all 608 kills.** Every midpoint kill
is frozen-clean at its own (beta, radius, direction) — the entire
densified debt is motion-carried; none of it lives in the frozen
states the midpoints visit.

**The densified bar, judged on the mp record: FAILS.** The centres
reproduce canon-equal (clause 1 passes); the mid-slices' mp debt is
608, not 0 (clause 2 fails). Campaign state in both strengths:
slice-grid — the rung carries (1125 K1, reproduced here); densified
— T = 8.126464 fails with 608 mp-confirmed kills, and the failure is
not this rung's alone: the part-2 growth reads show **479 of the 608
points were already deciding-bad at the previous rung
T = 10.15808** at these midpoints (f64 deciding reads, per point, at
the census points — the midpoints were never read at that rung
before). No densified T* is quoted.

## Part 2 — the carrier census (registration section 6)

Per kill point, the deciding statistic (im_over_scale for the 433
Type-I kills, mm for the 175 margin kills) was decomposed over the
five channels {VJ, BDD, BDV, BDR, DEV} (17 registered masks less
dedup = 14 distinct masked reads + 1 growth read = 15 screens per
point; 9,120 screens for 608 points). Controls: **IC-1 and IC-2 pass
at all 608 points** (FULL == the banked f64 value, EMPTY == the QS
value, both at diff 0.0).

Summed telescoping shares over the whole population:

| channel | VJ | BDD | BDV | BDR | DEV |
|---|---|---|---|---|---|
| share | 0.0 | 0.0 | 5.2e-17 | **0.9540** | **0.0460** |

By statistic: Type-I kills (433): BDR 0.9568 / DEV 0.0432. Margin
kills (175): BDR 0.9913 / DEV 0.0087.

By radial band: **band_hi (r 22.79–24.51, 450 points): BDR 0.9649** ·
**band_lo (r 9.44–12.61, 103 points): DEV 1.0000** · **anchor
(r = 2.5906185899, 51 points): DEV 1.0000** · other radii (4 points):
BDR 0.9972. By slice, DEV's share is material only at u = 0.10566
(0.111) and u = 0.55 (0.071), and total at u = 0.89434 (1.000, a
14-point slice whose population is the anchor plus two band_hi
radii).

**Anatomy in one line: the between-slices failure is carried by
exactly two betadot channels — BDR (the morph writes' JB1·betadot,
dominant in the outer band) and DEV (the device's own betadot·v_S,
the whole inner band and the whole anchor population) — and by
nothing else: betaddot (BDD), betadot² (VJ) and BDV contribute
exactly 0.** Both carriers vanish at betadot = 0, which is why the
centres are clean; both are properties of the frozen states the
midpoints visit, not of the schedule's acceleration.

## The betadot budgets (1121's form)

All **77 (slice, radius) pairs** carrying kills were read: **77
located brackets, 0 unreached**, 22 hairline mp reads, no floor
control breaks, no ceiling anomaly. Each bracket is the located
betadot boundary at that slice's frozen state (beta, betaddot held),
quoted against the schedule's actual betadot there:

- The binding address: (u = 0.10566, r = 24.2656185899, 26 kills):
  budget **[5.861e-4, 7.327e-4]** against actual 0.03751 — **51.2×
  over**.
- The 26-kill cluster at u = 0.4 (r = 24.1156185899, 24.1406185899,
  24.150973929, 24.1656185899): budget [0.00702, 0.00721] against
  0.0972 — 13.5× over.
- u = 0.55 (r = 24.3906185899, 24.400973929, 26 kills each):
  [0.01604, 0.01625] against 0.1053 — 6.5× over.
- The anchor pairs are mild: [0.02183, 0.02198] at u = 0.10566,
  [0.02813, 0.02830] at u = 0.69434, [0.02976, 0.02995] at
  u = 0.89434 — 1.5–1.7× over. Many small pairs sit at 1.0–1.3×.

The over-ratios are address-specific (51× at one address, ~1.1× at
its neighbours at the same slice): the budgets are a property of
the frozen state visited, and no uniform rescaling answers them.

## C, as read

C's 51 anchor-radius events at the dirty midpoints are mp-confirmed
kills, DEV share 1.000 at the anchor band, at betadot 1.5–1.7× over
the anchor pairs' located budgets. Reported against the centre
record — C reads 0 at every centre of the extended form — as a
material read at non-centre slices, per the standing disposition.
C was not acted on; PROMOTED is not fired by this phase.

## The stopping rule — answered against the attribution

(A) Two successive densifications carrying: a convention, not a
certificate — and this phase measured its cost curve: the 13-grid
census at this rung was already 608 adjudications, so a 25-grid
read carries a refined exposure in the thousands per rung, spent on
rungs that must first pass. Not the next step.

**(B) The betadot-budget certificate: the route the anatomy
supports.** The failure is purely betadot-carried, through exactly
two named channels, with betaddot and betadot² at exactly 0, and the
budget locates cleanly at every binding pair (77/77, tight
brackets, controls clean, 22 hairline reads all decided). A
certificate of the form "the schedule's betadot profile sits under
the located budget at every (state, radius) the morph visits" is a
finite instrument. Measured unit cost here: 832 screens / 77
brackets ≈ 10.8 screens per bracket. Scoping price for the
certificate's pose (a beta-mesh of budgets over the pieces'
beta-ranges at the ~20 kill-carrying radii, the interpolation /
conservatism rule stated, and a first certificate read at this
rung): ~20 audits / 6,000 screens / 900 refined.

(C) The TD margin-variation certificate (the 986/987 route in the
TD auditor) remains the only TRUE certificate of the three; nothing
in this anatomy changes that. It is an instrument build, priced at
scoping depth only.

The schedule-side alternative, priced for comparison: a 13-knot
form (the midpoints made centres) kill-tested on the slice grid at
the campaign envelope (28 / 4,000 / 500), plus its TD-DENSE-25 read
with a census-set refined cap (≥ ~2,000 at this rung's population
scale) — combined ≈ 48 audits / 9,000 screens / 2,900 refined, and
its deciding content would live at the quarter points, one
densification further out. The longer-T trade, re-priced at band
scale: betadot scales as 1/T at fixed shape, and the worst pair is
51.2× over, so a uniform stretch prices at T ≈ 416 — not a
candidate; the budgets ask for a shape change, not a stretch.

**Floor statement if neither is charged:** slice-grid T* ≤ 8.126464
(1125, in its stated strength); at densified strength the re-timed
descent has no carried rung on record.

## Incidents

I-1127-1 — the first run of stage 0's EC-1127-RECORDS counted the
census's Type-I-flag class on the wrong field (e['typeI'] for
e['typeI_free']) and the control FAILED as designed, before any
charge (the control is uncharged and the centre run never started;
spend at the failure: 0). The class definition was verified against
1126's primary records (Type-I-flag = typeI_free false =
mm non-finite, 433; the 175 margin-only events are the typeI-true
ones), the control was corrected, the failed stage-0 record was
removed, and stage 0 re-ran in full, all-pass. No other incident.
(Non-incident observation: the pre-existing p752_lib RuntimeWarning
in the stage logs; no deciding read touched it.)

## Spend

**13 audits / 11,210 screens / 630 refined against caps
20 / 13,000 / 900.** Part 1: priced 13 / ~1,300 / ~700, actual
13 / 1,258 / 608. Part 2: priced ≤ 10,944 screens, actual 9,120
(attribution; 15 screens per point after the registered mask
dedup) + 832 (budget brackets). Refined 630 = 608 adjudications
+ 22 budget hairline reads. No guard stop occurred; every tranche
and point was banked before the next began.
