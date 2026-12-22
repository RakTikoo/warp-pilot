# Phase 1162 memo — THE FAR-OFFSET READ AND THE ONE-CENTRE-KNOT DEEP KILL-TEST

**VERDICT: K2 FAIL (GRID footprint strength; acceptance f64+mp).**
Stage 0 decides the far disease is **not deletion-caused**: the
standing morph is bad at all 72 far states and deletion improved
every far radius, so restoration is not the cure — new far
correction centres are required. Stage 1's deep kill-test at the
worst reachable centre-knot (24.2066185899 @ beta 1.025) found
**no pert holding centre+offsets+interiors together** in 966
candidate evaluations (best 16/27 objective states bad, depth
unbounded throughout), although the footprint guard held
(0/300 at GRID strength on the incumbent morph) and the flank
watch is clean. The per-centre single-pert correction form
closes at this segment at the measured stall. Spend
{6 audits / 30,679 screens / 728 refined} vs caps
{30 / 45,000 / 3,000}; stage 0 {2 / 132 / 0} inside its sub-cap
{2 / 2,000 / 300}. No guard softened; no pickle. The flight
does not bank; no carry is quoted beyond GRID footprint
strength.

## Stage 0 — entry controls and far-offset disposition

EC-1162-FAR PASS: candidate morph (w = 0.0025 transplant) at
the 5 far radii × 12 footprint betas reproduces the banked
table at diff 0.0 on min_mm and n_bad_f64 for all 60 states,
including the 23 far bad states (24.2161185899 6 betas,
24.2411185899 3, 24.251473929 12, flank offsets 1+1). No
hairline adjudications fired.

Standing-morph read (6 radii × 12 betas): **bad at 72/72
states**, 12/12 betas at every radius, 26/26 bad directions
everywhere. Worst min_mm per radius: 24.2151185899
-13.444471236896923; 24.2161185899 non-finite (min_mm None at
every beta); 24.2411185899 -5.80184836547876; 24.251473929
-61.30165186698868; 24.254309295 -94.83166083105841;
24.2553092949 -109.45527145086528. At the far radii the
candidate morph is identical to the deleted morph (correction
reach <= 24.2156185899), and the deleted bad set is a strict
subset of the standing bad set at every radius (6/3/12/1/1
deleted vs 12 standing each). **Disposition: BASE/MEMBER
disease at every far address; deletion improved the far radii;
restoration of the standing needle writes would worsen them.**
The cure form is new far correction centres {24.2156185899,
24.2406185899, 24.250973929, flank} (or equivalent repair of
the standing writes), acceptance re-registered reach-checked
(entry 2261). Filed in `p1162_stage0_disposition.json` before
stage-1 spend.

## Stage 1 — kill-test anatomy

Test centre-knot 24.2066185899 @ 1.025 (worst reachable centre;
interior knot). Variables: 11 pert keys within Arm E global
bounds (no trust box) + width in [0.0015, 0.003]. Objective:
27 states (9 radii: centre, ±0.0001/±0.0005 offsets,
±w/2/±3w/4 interiors; betas {1.02, 1.025, 1.03}), 1161 score
form, footprint guard = centre states in-objective (the
footprint-for-offsets trade is barred by construction).

- Seed (Arm E pert, w = 0.0025): score -68157.23632288516,
  24/27 bad (centre clean, every offset/interior bad), depth
  unbounded (sentinel 1e6: at least one state has no finite
  EC margin — true of **every** candidate evaluated, 966/966).
- Seed scan: width alone best at w = 0.0015 (-65615.99631121031,
  still 24/27); lambda-scalings of the Arm E pert all worse
  (27/27, centre breaks immediately at lambda <= 0.85) —
  scaled-down perts do not trade centre for interiors.
- Powell (350 evals) -> -45048.61074400337, 16/27 bad; DE
  (336) -> -44894.33427503078; Powell polish (268) ->
  -44891.51293093381 at eval 964. Minimum n_bad over the whole
  trajectory is 16/27; no clean candidate; evals-to-clean
  unmeasured because clean was never approached.
- Incumbent (w = 0.0016482634733151163): centre margins large
  positive (+2.86/+5.85/+3.55 at betas 1.02/1.025/1.03) — the
  centre is over-satisfied — while near offsets ±0.0001 read
  -55.75..-110.70 and the left interior -3202.81 (beta 1.025).
  Five pert keys sit at/near their global bounds (da0, dm0,
  dm1, da2, dm2): the form wants centre jets beyond the Arm E
  box and still cannot buy the interiors. At the knot beta the
  right side cures (offsets/interiors clean) but the left
  interior and both near offsets stay bad; at intermediate
  beta 1.02 every non-centre state is bad — a single knot's
  pert, interpolated against neighbouring knots' Arm E perts,
  cannot cure intermediate betas. Centre-clean candidates are
  common (509/966) but never with interiors.

Final evaluation of the incumbent morph: footprint **0/300**
bad at GRID strength (worst +1.0555846747063067e-07, the
transplant's invariant state), objective states 16/27 bad on
the morph route (prescribed/morph agreement), offsets near
centre 44/48 bad, interiors 16/27 bad at mp (worst mp margin
-3202.8108548885125), flank watch clean f64 0/12 and mp
(+2.2366671446669317e-05 at 1.045). K1 fails (no clean pert);
K1p fails (depth did not fall — unbounded at seed and
incumbent alike — despite the footprint being held).

## What the interior break scales with / next form

The break is not a width or amplitude tuning problem: it
persists at every width in [0.0015, 0.003], at every lambda
scaling, with five keys driven to their bounds, and depth
unbounded in 966/966 candidates. The centre jet demand
(ds2 ~ 4330, dsg2 ~ 1800-1900 at this centre) forces flank
jets (P·B2/w^2 form) that break the support interior and near
offsets no matter how the remaining keys are arranged within
the box; intermediate betas additionally inherit neighbouring
knots' unrepaired perts. The per-centre single-pert form
closes at this segment. Named next forms, in order of the
evidence: (1) **joint multi-knot (and multi-centre) search
with interiors in-objective** — all knots move together so
intermediate betas are curable — with a smarter solver
(Jacobian/LP + log-im, 1159 Arms C/D lessons) since DE/Powell
at ~1k evals/block only reached 16/27 here and a full
campaign at that rate is ~1M screens (1161 pricing); (2) a
**different write form per centre** (spanning/multi-write, the
member-side cure of entry 2254) if joint search stalls the
same way; (3) in either case the **far centres**
{24.2156185899, 24.2406185899, 24.250973929, flank} join the
centre set per stage 0, acceptance reach-checked. Widening
the pert bounds is a form change the incumbent's bound-active
keys argue for pricing explicitly, not assuming.

## Incidents

- I-1162-1: EC far-bad derivation defect in the driver — the
  banked `p1161_final_eval.json` offset_states are compacted
  (bad_final stripped), so deriving the 23 from bad_final
  returned 0 and halted stage 0 after the EC reads. Fixed to
  derive from the summary bad_keys; EC reads themselves
  reproduced at diff 0.0 and were not re-spent (resume from
  banked states).
- I-1162-2: registered depth is sentinel-valued (1e6) at seed
  and incumbent alike because at least one objective state has
  no finite EC margin in every candidate; the K1p depth ratio
  is therefore only measurable as "no fall". Future depth bars
  should use a finite statistic (e.g. worst finite margin, or
  count of non-finite states) alongside.
- Inherited p752 RuntimeWarning throughout; no deciding read
  affected (EC diff-0.0 evidence).

Ledger not touched.
