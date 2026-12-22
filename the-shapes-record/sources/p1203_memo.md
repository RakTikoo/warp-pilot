# Phase 1203 memo — THE SEGMENT-LEVEL RE-POSE (pose line)

**VERDICT: K1p POSITIVE (footprint limb).** The segment's
writes, solved jointly with the footprint + offset acceptance
set in the objective from the start, cleared the footprint at
TD strength: **footprint 3/300 → 0/300** on a guard-held state
with the slice at exactly 52 and both cures held. Offsets fell
only 44 → 41 TD, so K1 (offsets ≤ 12) is not met, and the
combined fall (47 → 41) meets neither the ≥50% limb nor the
unthinned-cures standard. Ledger entry 2344 charged this
phase; the verdict enters through the parent from this memo
and the banked records.

## Entry controls — ALL PASS

- EC-PARITY: joint 46 (test 22 / neigh 24), centre_bad 0,
  core_bad 22, bad keys exact vs 1177's banked record;
  footprint TD 0/300.
- EC-52STATE: joint 52 (test 28 / neigh 24), centre_bad 0,
  core_bad 20; both cure depths exact (diff 0.0:
  +463.76228480621984 @β=1.0025, +57.467380974510604
  @β=1.02); bad keys exact vs 1190's record; score diff
  +2.91e-11 (inside A-1166-1). Footprint TD 3/300, offsets
  TD 44 bad, keys exact vs 1200.
- Stage-0 spend {3 audits / 1,492 screens / 0 refined}.

## Stage 0 — seed read, reach, form control, gate

- Union seed read (63 radii × 11 slice betas, prescribed-jet
  strength): joint 52, centre_bad 0, core_bad 20.
  Jet-strength baselines: **fp0 = 2** (the β=1.01 and β=1.04
  states at 24.2036185899; the third TD state, β=1.04077, is
  off-knot by construction), **off0 = 39** (of 121 unique
  jet states; TD reads 44 of 132 — the difference is the
  off-knot footprint betas).
- Reach diagnostic: segment jets (full minus background-only
  correction jets) are nonzero at every bad radius — the
  segment owns jets at all 59 priced addresses' radii.
- FORM CONTROL PASS: the seed through the solve evaluator
  reproduces the EC joint read on every radius-set-
  independent read (joint 52, centre 0, core 20, cure depths
  diff 0.0). The evaluator score is not compared: it sums
  over all radii passed, so a 63-radii score differs from
  the 34-radii EC score by construction (recorded in
  p1203_stage0.json).
- Gate: PROCEED (fp0 + off0 = 41 ≥ 1). Stage-0 total
  {3 / 2,977 / 0} vs sub-cap {6 / 25,000 / 1,200}.

## Stage 1 — the joint segment solve (tranche 52,000)

Block-DE over the 11 knots, 47 vars/knot (test-pair perts +
test lambda + alt-left perts + alt-left lambda + alpha),
footprint + offset bad counts in the objective from the
first eval; 825 evals used of 825 (51,975 screens of the
52,000 tranche), two cycles. 553/825 evals guard-held
(joint ≤ 56, centre_bad 0, both cures held incl. the
half-depth floor registered for this phase).

- Jet strength: fp 2 → **0**, off 39 → **36**, joint held
  at 52 on the best state. The footprint first read clean
  at eval 400 (guard-held); the best guard-held state is
  eval 772 (cycle 2, knot β=1.04), fp+off 36, joint 52.
  The final applied state is the same state (verified
  once, as best).
- Depths at jet strength: footprint worst finite
  −62.29 → **+1.0555846747063067e-07** (cleared, hairline-
  positive); offsets worst finite −6011.89 → −6840.71
  (deepened — the solve spent offset depth to buy the
  footprint and the count); non-finite jet offset states
  3, unchanged.

## Verification (TD strength, on the best guard-held state)

- Slice: joint **52** (test 28 / neigh 24), centre_bad 0,
  core_bad 20 — exactly the seed's slice.
- Footprint TD: **0/300 bad**, worst finite min_mm
  +1.0555846747063067e-07, zero non-finite, **zero
  unadjudicated hairline dirs** (the shallowest footprint
  point is hairline-positive and adjudicated).
- Offsets TD: **41 bad** of 132 (seed 44). Cleared:
  1.02|24.2045185899, 1.04077|24.2055185899,
  1.04|24.2055185899. **Zero new bad states.** All 41
  survivors sit at four left-flank radii
  (24.2041185899, 24.2045185899, 24.2055185899,
  24.2057185899). Worst finite TD depth −5081.41 →
  −2739.10; non-finite states 5, unchanged from the seed.
- Cures held at the guard standard: +275.476761908396
  @β=1.0025 and +47.55801230662015 @β=1.02 — above the
  registered half-depth floors (231.88 / 28.73) but
  **thinned**: 59.4% and 82.8% of banked, below the 90%
  unthinned bars (417.39 / 51.72). Unlike 1201's best
  state (+5.09 at β=1.02, one thin margin from the line),
  both cures here hold with real depth; unlike the seed,
  they are not intact.
- Interiors at mp: 12/102 bad — **exactly parity's bad-key
  set**, unchanged (this limb holds, as on the 52-state).
- Flank mp: +2.2366671446669317e-05, unmoved (the segment
  has no support reach to the flank, as registered; the
  read confirms it).

## Verdict basis

- K1 NOT met: the offsets limb (41 > 12). Every other K1
  limb passes on this state: footprint 0/300, slice at 52,
  centre_bad 0, cures held at guard standard, zero
  unadjudicated hairlines.
- K1p MET on the footprint limb: footprint TD cleared
  (0/300) on a guard-held verified state. The fall limb
  is not met (combined 47 → 41 = 12.8%, and cure depths
  thinned below the unthinned standard).
- Rate, stated plainly: 6 combined TD states cleared over
  52,793 screens (stage-1 used + verification) = 8,799
  screens/state, which does NOT beat the per-address
  form's 1 per 8,085 on the combined basis — so this is
  not a rate result. What the segment form bought that the
  per-address form never touched is the footprint itself:
  1201's rate was measured on offset states at one address,
  and the footprint addresses were priced to the segment
  class precisely because no per-address form reaches
  them. The segment re-pose is the first construction to
  clear the footprint at TD strength.
- The best state (p1203_solve.json final_state = the
  eval-772 guard-held state) is banked as the pose line's
  new full-strength record: the first pose state carried
  at full strength with a clean footprint. It is NOT a
  successor candidate: acceptance still fails (offsets 41,
  interiors 12), and parity remains the acceptance
  baseline. The 52-state's core record (20/22, both cures)
  is preserved inside it at equal slice and core counts.

## Anatomy

Acceptance-in-the-objective works where read-after failed:
with the footprint in the fitness from eval 1, the joint
segment motion found what neither the per-address block
(1201: alt-left alone, 1 knot at 1 address) nor the
slice-only searches could — a state whose far-left centre
is clean at every footprint beta including the off-knot
1.04077. The cost landed in two places: offset depth
(jet worst deepened ~14% while the TD count fell only 3)
and cure depth (59%/83% of banked). The offsets now look
like the footprint did before this phase: a band disease
at four radii that count-based segment motion barely
moves — 36 jet / 41 TD after 825 evals, with the count
improving mostly in cycle 1 and depth traded away in
cycle 2. The remaining offset block is deep (worst TD
−2739.10) and beta-broad (the two fully-bad radii are
still bad at 11–12 of 12 TD betas).

## What remains (registered, not run)

- LOGICAL: an offsets-weighted continuation from the
  banked segment state — same segment form, second
  tranche (~52k screens + ~0.9k screens / ~2.7k refined
  verification), with the now-clean footprint held as a
  GUARD (footprint jet bad = 0 required for eligibility)
  and the objective re-weighted to offset count + offset
  depth. Priced from this phase's measured behaviour;
  the kill question is whether offset depth can be
  bought back without re-breaking the footprint.
- LOGICAL: cure-depth restoration — a depth-recovery
  solve from the segment state with footprint + offsets
  held as guards (unthinned standard: ≥417.39 / ≥51.72);
  unpriced, scoping only.
- LOGICAL: the 12 interior states (parity's set, core
  radii) remain with the per-centre campaign class
  (~64.5k screens + ~2.7k refined per centre, 1183-priced,
  kill-test gated) — untouched by this phase, as on the
  52-state.
- WILD: global schedule re-pose (1180's item, still
  unrun) — change the segment schedule the offsets are
  read against. Two-knot noded scoping (1198's registered
  re-pose: node set covering the centres' own radii)
  remains scoping-only under the anti-loop rule.
- The test-pair-inclusive per-address form named in
  1201's memo is subsumed by this phase (the test pair
  was in the segment block); it is not a separate
  remaining item.

## Spend

{5 audits / 56,591 screens / 2,678 refined} vs caps
{40 / 120,000 / 6,000}; stage-0 {3 / 2,977 / 0} vs
sub-cap {6 / 25,000 / 1,200}. Inside every axis. No guard
softened; no pickle; no uncharged evaluations of any kind
(entry 2322 kept — the solve's final full read was charged
separately, 693 screens, outside the tranche evals).
Results footprint 1.3 MB.

## Incidents

I-1203-1: inherited p752 RuntimeWarning (invalid value in
log) only; no deciding read affected, no lost pre-charges,
no registration deviation.
