# Phase 1207 memo — THE OFFSETS-WEIGHTED CONTINUATION (pose line)

**VERDICT: K1p POSITIVE (limb (b), cure-depth
restoration).** The continuation, seeded from 1203's
banked segment state with the clean footprint held as
a guard and a cure-depth restoration term in the
objective, produced a guard-held state whose cure
depths are not merely restored to the 90% bars — they
**exceed the banked 52-state depths themselves**:
+602.9287075777888 @β=1.0025 (130.0% of banked
463.76228480621984) and +100.34253474831665 @β=1.02
(174.6% of banked 57.467380974510604), with footprint
TD 0/300 held, slice at exactly 52, and offsets TD
40 ≤ 41 (not rising). K1 is not met: the offsets limb
only (40 > 12). Ledger entry 2352 charged this phase;
the verdict enters through the parent from this memo
and the banked records.

## Entry controls — ALL PASS

- EC-PARITY: joint 46 (test 22 / neigh 24), centre_bad
  0, core_bad 22, bad keys exact vs 1177's banked
  record; footprint TD 0/300.
- EC-SEGMENT: the segment state reproduced from
  `p1203_solve.json final_state` (the registered
  primary representation; the fallback reconstruct
  path was NOT needed and was not read): slice joint
  52 (28/24), centre_bad 0, core_bad 20; cure depths
  +275.476761908396 / +47.55801230662015 exact
  (diff 0.0, same code path as 1203's verify); slice
  score diff 0.0 vs −143289.54337242804 (inside
  A-1166-1); survivors exact; footprint TD 0/300;
  offsets TD 41 bad, bad keys exact vs
  p1203_verify_best.json.
- Stage-0 spend {3 audits / 1,492 screens / 0 refined}.

## Stage 0 — seed read, form control, gate

- Union seed read (63 radii × 11 slice betas,
  prescribed-jet strength): joint 52, centre_bad 0,
  core_bad 20, cure depths diff 0.0. Jet baselines:
  **fp0 = 0**, **off0 = 36** (TD reads 41 of 132; the
  difference is the off-knot footprint betas, as in
  1203).
- Reach diagnostic: segment jets nonzero at every
  EC-bad (offset) radius.
- FORM CONTROL PASS (radius-set-independent reads
  exact; the union score is not compared, by
  construction).
- Gate: PROCEED (off0 = 36 ≥ 1; footprint jet-clean
  on the seed and held as a guard). Stage-0 total
  {3 / 2,977 / 0} vs sub-cap {6 / 25,000 / 1,200}.

## Stage 1 — the continuation solve (tranche 52,000)

Block-DE over the 11 knots, 47 vars/knot (form
identical to 1203), footprint + offsets in the
fitness from eval 1 under the 1207 objective:
footprint bad = 0 as a GUARD condition (no objective
term), offset count at −1000/state plus the clipped
offset depth term, cure restoration at
+100·(r_10025 + r_102) with r clipped to [−1, 1];
guard = joint ≤ 56, centre_bad 0, fp_bad = 0, both
cures at or above the half-depth floors
(231.88114240310992 / 28.733690487255302). 825 evals
used of 825 (51,975 screens), two cycles; **535/825
evals guard-held**.

- Jet strength: fp 0 → **0** (never broke on any
  guard-held eval, by guard construction), off
  36 → **35**, joint held at 52 on the best state.
- Cure restoration was a basin, not a knife-edge:
  the first guard-held eval with both cures at ≥90%
  of banked is eval 184, and 421 of the 535
  guard-held evals sit at or above the 90% bars.
- Best state = eval 815 (cycle 2, knot β=1.045):
  tracked identically as best_offsets (min jet
  off_bad 35) and best_restore (min cure ratio
  clipped at 1.0 — both ratios at or above banked);
  it is also the final applied state. Verified once,
  in full.

## Verification (TD strength, on the best state)

- Slice: joint **52** (test 28 / neigh 24),
  centre_bad 0, core_bad 20, score
  −143301.57295722567.
- Footprint TD: **0/300 bad**, worst finite min_mm
  +1.0555846747063067e-07 — the seed's own
  hairline-positive point, unchanged; zero non-finite,
  **zero unadjudicated hairline dirs**.
- Offsets TD: **40 bad** of 132 (seed 41). Cleared:
  1.035|24.2055185899. **Zero new bad states.** Worst
  finite TD depth −2739.10 → −2875.48 (deepened
  ~5%); non-finite states 5 → 4 (one non-finite seed
  state now reads finite).
- Cures: +602.9287075777888 @β=1.0025 and
  +100.34253474831665 @β=1.02 — **130.0% and 174.6%
  of the banked 52-state depths**, far above the 90%
  bars (417.38605632559785 / 51.72064287705955) and
  the not-falling reference (the seed's own
  +275.476761908396 / +47.55801230662015). The
  thinning 1203 paid for the footprint is fully
  repaid with surplus, at no footprint, slice, or
  core cost.
- Interiors at mp: 12/102 bad — **exactly parity's
  bad-key set**, unchanged (this limb holds, as on
  the segment state and the 52-state).
- Flank mp: +2.2366671446669317e-05, unmoved.

## Verdict basis

- K1 NOT met: the offsets limb only (40 > 12). Every
  other K1 limb passes on this state: footprint
  0/300, slice at exactly 52, centre_bad 0, core_bad
  20, both cures ≥ 90% of banked, zero unadjudicated
  hairlines.
- K1p MET on limb (b): both cure depths restored to
  ≥90% of banked (in fact ≥130% / ≥175%), offsets
  not rising (40 ≤ 41), footprint 0/300 held.
  Limb (a) is not met (40 > 20).
- Rate, stated plainly: 1 TD offset state cleared
  over 53,614 stage-1 screens = 53,614 screens/state
  — as a pure offset-count instrument this
  continuation is poor, worse than both the segment
  form's combined rate and the per-address form.
  That is not what it bought. What it bought is the
  cure depth: 1203's exit state held the footprint
  at the price of cures thinned to 59%/83%; this
  state holds the same footprint with cures at
  130%/175% of banked. The footprint-versus-cure
  trade that structured 1201–1203 does not bind at
  this point: both are held at once, and the binding
  constraint is now the offset block alone.
- The best state (p1207_solve.json final_state = the
  eval-815 guard-held state) supersedes the segment
  state as the pose line's full-strength record:
  first pose state carried at full strength with a
  clean footprint AND cures beyond banked depth. It
  is NOT a successor candidate: acceptance still
  fails (offsets 40, interiors 12), and parity
  remains the acceptance baseline. The 52-state's
  core record (20/22) is preserved inside it at
  equal slice and core counts, with deeper cures.

## Anatomy

With the footprint promoted from objective to guard,
the search stopped spending cure depth to defend it —
the 1203 trade was an artefact of the weighting,
not of the landscape: once footprint-breaking evals
were simply ineligible, the restoration term found
deep-cure states early (eval 184) and the population
lived there. The offsets, by contrast, barely moved
under the same motion that transformed the cures:
count 36 → 35 jet / 41 → 40 TD in 825 evals, worst
depth slightly deepened. The offset block at the
four left-flank radii (24.2041185899, 24.2045185899,
24.2055185899, 24.2057185899) is now the pose line's
single binding acceptance deficit on this state —
deep (worst TD −2875.48), beta-broad, and largely
insensitive to segment-level count+depth motion in
either weighting tried (1203: footprint-weighted;
1207: offsets-weighted with restoration). The state
the line carries into that fight is materially
stronger than any before it: footprint clean, cures
at 130%/175% of banked, guard floor far below the
state's actual depths.

## What remains (registered, not run)

- LOGICAL: the offset block itself. A further
  segment tranche is priced at the same class
  (~52k screens + ~0.9k screens / ~2.7k refined
  verification), but the measured count rate
  (1 TD state / 53,614 screens here; 3 TD states /
  52,793 in 1203) says count-only continuation is
  poor value; a depth-first objective (offset depth
  as the primary term, count secondary) is the
  untested weighting. Cure-depth restoration —
  1203's scoping item — is DISCHARGED by this phase.
- LOGICAL: the 12 interior states (parity's set,
  core radii) remain with the per-centre campaign
  class (~64.5k screens + ~2.7k refined per centre,
  1183-priced, kill-test gated) — untouched here,
  as on every state since the 52-state.
- WILD: global schedule re-pose (1180's item, still
  unrun) — change the segment schedule the offsets
  are read against. Two-knot noded scoping (1198's
  registered re-pose: node set covering the centres'
  own radii) remains scoping-only under the
  anti-loop rule.

## Spend

{5 audits / 56,591 screens / 2,678 refined} vs caps
{40 / 120,000 / 6,000}; stage-0 {3 / 2,977 / 0} vs
sub-cap {6 / 25,000 / 1,200}. Inside every axis. No
guard softened; no pickle; no uncharged evaluations
of any kind (entry 2322 kept). Results footprint
1.3 MB.

## Incidents

I-1207-1: inherited p752 RuntimeWarning (invalid
value in log) only; no deciding read affected, no
lost pre-charges, no registration deviation. The
registered EC fallback representation was not
needed: `final_state` reproduced the banked segment
record exactly.
