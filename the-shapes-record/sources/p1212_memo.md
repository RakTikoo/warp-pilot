# Phase 1212 memo — THE DEPTH-FIRST KNOT-STATE ATTACK ON THE OFFSET BLOCK (pose line)

Charged at ledger entry 2362. Registration:
`p1212_registration.md` (filed before any charged
evaluation). Phase 1211 (continuum line) was not
touched.

## Verdict: K2 FAIL

Neither depth nor count moves at the knot states. Both
verified guard-held candidates miss every limb — and
both also miss the bars' base condition (slice joint
exactly 52), independently of the offset limbs.

## Entry controls — ALL PASS

- EC-PARITY: joint 46 (test 22 / neigh 24), centre_bad
  0, core_bad 22, bad keys exact vs 1177's banked
  record; footprint TD 0/300.
- EC-RECORD: the 1207 record state reproduced from
  `p1207_solve.json final_state` — slice joint 52
  (28/24), centre_bad 0, core_bad 20; cure depths
  +602.9287075777888 / +100.34253474831665, diffs
  0.0 / 0.0; slice score diff 0.0 vs
  −143301.57295722567 (inside the A-1166-1 bar);
  survivors exact; footprint TD 0/300; offsets TD 40
  bad with bad keys exact vs p1207_verify_offsets.json.
- EC spend {3 audits / 1,492 screens / 0 refined},
  charged stage0=True.

## Stage 0 — gate PROCEED

Union seed read (63 radii × 11 slice betas): fp0 = 0,
off0 = 35 (the banked jet baseline), F4 jet bad = 33
of 44 (24.2041185899: 11/11 betas; 24.2045185899: 9;
24.2057185899: 9; 24.2055185899: 4). Two F4 knot
states are NON-FINITE at jet strength on the seed:
1.01|24.2057185899 and 1.04|24.2057185899 — so the
seed's worst_f4_clip sits at the −1e5 clip. Form
control PASS (joint 52 / centre 0 / core 20 / fp 0 /
cure diffs 0.0). F4 TD seed read (48 states):
38 bad, worst finite −2754.674890889529, 4 non-finite
— matching the EC offsets keys at these radii.
Segment-jet reach nonzero at every EC-bad radius.
Stage-0 spend {4 / 3,025 / 0} vs sub-cap
{6 / 25,000 / 1,200}. Gate disposition (PROCEED) was
filed in p1212_stage0.json before the solve.

## Solve outcome (825 evals, 52,000 tranche screens; 534 guard-held)

Depth-first block-DE, form identical to 1203/1207,
fitness per the registration (worst_F4 primary at
weight 0.1, sum_F4 at 0.01, sum_OFF at 0.002, count
tertiary at −10/state; guard = joint ≤ 56, centre 0,
fp jet 0, cures ≥ 90% bars).

- **The primary term saturated.** Every one of the
  534 guard-held evals — and the final applied state —
  read worst_f4_clip = −100000.0 exactly: at least one
  F4 knot state stayed non-finite at jet strength in
  every guard-held state the solve visited, the seed
  included. The depth-first primary never had a finite
  worst to climb; selection ran on sum_f4, which
  improved from −231,643.37 (seed) to −131,456.01
  (best_depth, eval 816) — a 43% fall in the clipped
  F4 depth sum at jet strength.
- **best_depth** (eval 816, jet): joint 55, off_bad
  37, f4_bad 33, cures 436.69805270539314 /
  82.82598908912959 (≥ 90% bars, below the seed's
  record depths).
- **best_count** (eval 688, jet): joint 53, off_bad
  34 (the solve's best jet count; seed 35), f4_bad 32,
  same cure depths.
- The final applied state read joint 52 / off 35 /
  worst_f4_clip −1e5 at jet strength — the seed's own
  counts; it was not a tracked candidate and was not
  verified (registered selection rule).

## Verification at TD strength

**best_depth** (verified in full): footprint 0/300
(worst finite +1.0555846747063067e-07 — the seed's own
hairline-positive point; zero non-finite); offsets
**42/132 bad** (seed 40 — the count ROSE), worst
finite −2848.37294766857 (seed −2875.4834020553644;
factor 1.0095×, against the ≥10× line
−287.54834020553644), non-finite 1 (seed 4); slice
joint **55** (seed 52), centre_bad 0, core_bad 20;
cure depths 436.69805270539314 / 82.82598908912959 —
above the 90% bars (417.38605632559785 /
51.72064287705955), below the seed's record depths
(cures_not_falling false); interiors at mp 15/102
bad — NOT parity's set (parity: 12/102; interiors are
not a verdict limb in this phase, stated here on the
face); flank mp +2.2366671446669317e-05, unmoved;
zero unadjudicated hairline dirs.

**best_count** (verified at slice + footprint +
offsets + flank strength): footprint 0/300; offsets
**39/132 bad** (one cleared vs seed), worst finite
−2848.37294766857 (identical to best_depth's — the
worst TD address is a state neither candidate moved),
non-finite 1; slice joint **53**; cures identical to
best_depth's; flank unmoved; zero unadjudicated
hairlines.

## Verdict basis

- K1 not met on either candidate: offsets 42 / 39
  (bar ≤ 12) and slice 55 / 53 (bar exactly 52).
- K1p limb (a) (depth) not met: worst finite TD
  depth −2848.37 is a 1.0095× fall, not ≥10×; the
  depth candidate's count also rose (42 > 40).
- K1p limb (b) (count) not met: 39 > 30 (the ≥25%
  line); depths did not worsen, but the count fall is
  one state.
- K2 met: neither depth nor count moves at the knot
  states on any verified guard-held state.

All-in rate, stated plainly: stage-1 screens 54,433;
TD offsets cleared −2 (best_depth) / +1 (best_count);
worst-depth factor 1.0095×. There is no positive rate
to price from this form.

## Anatomy

1. **The block's worst knot states are non-finite at
   search strength.** The depth-first premise — that
   a finite depth exists at jet strength for the
   objective to climb — fails at exactly the two
   states that matter most (1.01 and 1.04 at
   24.2057185899, non-finite at jet strength on the
   seed and in every guard-held eval). A clipped
   depth objective cannot see past a non-finite
   worst; what it optimised instead (the clipped sum)
   improved 43% at jet strength and bought a 1.01×
   move at TD strength. Jet-strength depth, like
   jet-strength count before it, is not a faithful
   proxy for the TD offset read at these radii.
2. **Depth was bought with slice states.** The guard
   admitted joint ≤ 56 and the depth terms outweighed
   the −10000·max(0, joint − 52) term; both tracked
   candidates settled at joint 53–55. Even had an
   offset limb moved, both candidates fail the bars'
   slice-52 base condition. Any future registration in
   this form should hold slice at exactly 52 as a
   guard condition, not a priced term — or register
   the slice bar at the guard's own number.
3. **The cure floor held, the record depths did
   not.** Both candidates sit at 436.70 / 82.83 —
   the 90% floor did its registered work; the depth
   objective spent the surplus 1207 banked.
4. **What did hold:** footprint 0/300 on both
   candidates at the seed's own worst point; centre
   and core counts exact; flank mp unmoved; the TD
   non-finite offset count fell 4 → 1 on both
   candidates (a real improvement no bar in this
   phase prices).

## Standing state after 1212

The 1207 record state stands unchanged as the pose
line's full-strength record (footprint TD 0/300,
offsets 40, interiors 12 at parity's set, cures at
130%/175% of banked). Parity remains the acceptance
baseline. Nothing in this phase is a successor
candidate. The pose acceptance gap is exactly:
offsets 40 + interiors 12 — now attacked at the knot
states in both count-first (1203/1207) and depth-first
(1212) forms, and schedule-invariant (1208).

## What remains (not run)

- **Logical:** the per-centre interior campaign for
  the 12 interiors (~64.5k screens + ~2.7k refined
  per centre, 1183-priced, kill-test gated) — the
  other half of the acceptance gap, untouched by the
  offset forms.
- **Wild:** two-knot noded scoping (1198's registered
  re-pose: node set covering the centres' own radii),
  scoping only under the anti-loop rule.
- A TD-strength (not jet-strength) objective for the
  offset block would be a different instrument, not a
  re-run of this form: the jet proxy is now twice
  convicted at these radii (count in 1203/1207 at
  ~1 state per 8,085–53,614 TD-verified screens;
  depth here). Pricing it belongs to a future
  registration, not this memo.

## Spend and incidents

Spend {8 audits / 57,458 screens / 2,704 refined} vs
caps {40 / 120,000 / 6,000}; stage-0 {4 / 3,025 / 0}
vs sub-cap {6 / 25,000 / 1,200} — inside every axis.
No guard softened; no pickle; no uncharged
evaluations (entry 2322 kept); results footprint
~1.9 MB. VM-serial throughout, per the registration.

- I-1212-1: inherited p752 RuntimeWarning (invalid
  value in log) on the route, as on every phase of
  this lineage; no deciding read affected, no lost
  pre-charges, no registration deviation.
