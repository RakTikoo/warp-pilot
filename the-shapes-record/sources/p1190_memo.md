# Phase 1190 memo — THE EXPANDED-VARIABLE
# GUARD CYCLE + RIGHT-CORE ALT-RIGHT SCAN
# (POSE LINE)

**VERDICT: K2 FAIL (prescribed-jet slice reads).**
Freeing the neighbour/test pairs recovered 2 of
the 8 joint states the two cures cost over parity
(joint 54 -> 52, both cures held, inside the
guard) — where 1188's alt-left-only cycle
recovered zero — but recovery stopped at 52:
cycle 2 (run under the registered progress rule)
recovered nothing further, no third beta cured
inside the guard, and the right core did not move
materially in either arm (Arm R best guard-held
relief 1.448x; cycle best guard-held right relief
2.369x; no right cure anywhere, right n_bad
26/26 directions in every Arm R read). Neither
K1p limb is met (recovery 2 < 4; no third cure;
no right material relief >= 10x), so K1 is not
met and no final evaluation ran. The conserved
cost partly lived in the fixed test pair — both
recovered states were bought by test-pair-only
motion at the cure knots — and the remaining +6
vs parity is conserved under every motion found
in two expanded cycles. Spend {0 audits / 47,498
screens / 0 refined} vs caps {40 / 120,000 /
6,000}; stage 0 {0 / 2,618 / 0} inside sub-cap
{4 / 20,000 / 600}; no guard softened; no pickle;
results ~12 MB (306 banked recovery states with
full expanded state; see Incidents for the
lossless slimming of the constant alt-right
block).

Scope on the face: all reads are prescribed-jet
reads on the deleted background. The parity
footprint/flank carries remain the banked GRID
f64+mp reads (1176/1177); the two-cure and the
52-state footprints were not read in this phase
(no K1 candidate), so no multi-knot footprint
carry is claimed. Acceptance still fails
everywhere: joint 52 vs parity 46, right core
and 18 other core states bad. The 52-state is a
banked core-progress record, not a successor;
parity remains the footprint-held baseline.

## Entry controls

Both PASS. EC-PARITY-46: joint 46 (test 22,
neighbour 24), centre_bad 0, core 22/22, bad keys
exact vs 1176 survivor_keys, score diff
+1.46e-11 inside A-1166-1. EC-TWOCURE-54: joint
54 (test 30, neighbour 24), centre_bad 0, core
20/22, both cure depths exact (diff 0.0:
+619.0456789293261 at beta = 1.0025,
+95.50357715421671 at beta = 1.02), score diff
0.0 vs banked -148413.0762404803, alphas exact.
The expanded seed state is exactly the 1188 seed
at alphaR = 0, as registered.

## Stage 0 Arm R — alt-right scan (1,870 screens)

AlphaR in {0.3, 0.5, 0.65, 0.8, 0.95} at each
knot separately from the two-cure seed, alt-right
perts fixed at 1178's anchor-interpolated
demand-min, lambda_R = 0; test-pair writes scaled
(1 - alpha)(1 - alphaR). Both held cures intact
in 55/55 reads; centre_bad 0 in 55/55; right
core n_bad = 26/26 directions in 55/55 reads —
not one direction cured at any alpha/beta.
Right relief grows monotonically with alphaR at
every beta but ceilings low: best raw relief
3.601x (beta = 1.015, alphaR = 0.95, joint 65);
best raw at the shallowest beta 1.045 is 2.345x
(joint 65). Joint cost is +2..+11 states
(joint range 56-65): only ONE of 55 reads is
inside the guard — beta = 1.0025, alphaR = 0.95,
joint 56, right relief 1.448x — the knot where
the test fraction is already small (alpha = 0.8),
so replacing it costs least. No right cure, no
material relief inside the guard with both held;
the demand-min alt-right transplant is slice-poor
in blend form exactly as it was as a replacement
seed in 1178 (99/187). Gate disposition filed in
p1190_stage0.json before cycle spend: cycle runs
seeded from the two-cure combination.

## Cycle trajectory (count, depth, all-in rate)

Two cycles, block-DE per knot in order
[1, 5, 2, 6, 3, 9, 10, 4, 7, 8, 0], 60 evals/knot,
70 vars/knot (alt-left 24 + test 23 + neighbour
23), population 40 with single-family clouds
(12 alt-only, 12 test-only, 12 neighbour-only at
sigma 0.3, plus template, 2 alpha variants, 1
all-family sigma 0.1), objective as registered
(1188 form). 1,320 evals, 44,880 cycle screens;
47,498 all-in with ECs + Arm R.

Cycle 1 recovered 2 states: first recovery at
eval 25 (joint 53), joint 52 first at eval 84;
143 recovery evals in cycle 1. Cycle 2, seeded
from the best-recovery state under the progress
rule (52 <= 52), recovered zero further states
in 660 evals (163 recovery evals, all at joint
52-53). All-in rate: 22,440 screens for the first
2 states in cycle 1 (11,220/state), then zero in
cycle 2 — the rate decayed to zero at 52, so no
extrapolation to 46 (6 more states) is priced
from it. Guard+both-cures evals 603/1,320 with
joint distribution {52: 224, 56: 114, 54: 93,
55: 90, 53: 82} — the guard-held both-cures set
never reads below 52 after eval 84, at any knot,
in either cycle (per-knot guard+both 14-42/60,
min 52 at every knot from cycle-1 knot 5 on).
Both cures held in 1,227/1,320 evals; centre_bad
> 0 in 250 evals; minimum joint anywhere 49
(cure-losing, correctly rejected); minimum joint
with both held 52.

Anatomy of the recovery: the two recovered
states are exactly the extra radius 24.2086289525
at the two cure betas (seed survivors: five extra
radii x 2 betas; best-recovery survivors: four
extra radii x 2, 24.2086289525 gone). Both were
bought by TEST-PAIR-ONLY motion: eval 25 (a
test-family cloud member at knot 1.0025, joint
53) has family attribution alt-left 0.0 /
neighbour 0.0 / test max|dz| 0.422, alphas
unchanged; eval 84 (joint 52) likewise alt-left
0.0 / neighbour 0.0 / test 0.533. So part of the
cost 1188 found conserved did live in the fixed
test pair, and it is refundable at the cure knots
without touching the blend. The remaining extra
radii {24.2061185899, 24.2071185899,
24.2061082273, 24.2071289525} x 2 betas (net +6
vs parity after the 2 cures) did not move under
any family motion in either cycle. Best-recovery
state (eval 1178, joint 52 = test 28 + neighbour
24, core 20/22) holds the cures at +463.76228480621984
(beta = 1.0025) and +57.467380974510604
(beta = 1.02) — shallower than seed, held — with
small alphas drifted in at three further knots
and all three families displaced (max|dz|
alt-left 1.032, test 0.913, neighbour 0.693);
worst finite core depth -5702.199250382057
(seed -6076.19899599409). Depth moved inside the
plateau; count did not move past 52.

Third beta: extra cures appeared in 5/1,320
evals, all raw and outside the guard — beta =
1.005 (+143.41511266362522, joint 59, evals 123
and 783; best-by-key state, core 19/22) and
beta = 1.025 (+96.8748340069489, joint 60, evals
183/843; +84.83741331869805, joint 76, eval 228).
From the 52-state the third cure still needs
-3 joint states at 1.005 (59 vs guard 56) with
both held cures intact; no motion found it.
Right core in-cycle: no cure in 1,320 evals;
best right relief guard-held+both-held 2.369x,
best anywhere 3.862x — the expanded variables do
not touch the right core either.

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The two-cure
combination (54, core 20/22) is superseded as
the banked core-progress record by the 52-state
(best-recovery, eval 1178, full state banked in
p1190_search.json; footprint unread, acceptance
still failing) — a record, not a successor
candidate. No successor produced or adopted.

## What remains (priced, not run)

Measured rates: joint read 374; beta scan 1,870;
expanded cycle 22,440 (2 states in cycle 1, 0 in
cycle 2); micro-solve 8,160/beta (1180 form);
final-evaluation form ~933 screens + 2,679
refined. No campaign is priced as viable from
the recovery rate: it is zero at the 52 plateau.

Logical next, kill-test gated:
(a) Test-pair-focused micro-solves at the cure
knots (8,160 each, 16,320 total): the recovery
address is measured (test block, cure knots,
extra radius 24.2086289525 refunded); a deeper
per-beta solve in test+alt variables (47/knot)
with joint-cost objective and cure constraint
at beta = 1.0025/1.02 asks whether the remaining
four extra radii refund at the same address.
Kill-test form: one knot first (8,160), gate on
any state below 52 with both held.
(b) Multi-knot footprint/offset/interior read of
the 52-state (final-evaluation form, ~933 +
2,679 refined, charged as a read): its footprint
is unread; acceptance accounting needs it before
any campaign arithmetic. Same read owed for the
two-cure state is subsumed.
(c) Right-core slice-solved alt-right: Arm R
convicts the demand-min transplant, not the
address. Kill-test: blend-form micro-solve at
one beta (1.015, best raw relief; or 1.045,
shallowest) with alphaR + alt-right perts free
(24 vars) inside the guard, both cures held,
8,160 screens; gate on material relief inside
the guard.

Wild designs at stage-0 depth (K2 requirement):
(d) Alpha(beta) schedule design with per-knot
slice-cost pricing. Design variables: alpha_k
schedule + test-pair perts per knot; cost model
from banked reads (1185 alpha scans: per-knot
gross cost +4..+10, additive; 1190: test motion
refunds 1 state at a cure knot). The design
question is which betas pay: raw cures exist at
four betas (1.0025, 1.005, 1.02, 1.025); a
schedule blending all four with test-pair refunds
priced in targets core 18/22 at joint <= 56.
Stage-0 kill-test: construct the four-blend
schedule state from banked alphas (joint read
374) + test-pair micro-solve at the two new
cure knots 1.005/1.025 (2 x 8,160); gate on
joint <= 56 with four cures held. Total stage-0
price ~16,694 screens.
(e) Write form cancelling at the extra radii by
construction. The remaining extra set
{24.2061185899, 24.2071185899, 24.2061082273,
24.2071289525} (plus refunded 24.2086289525) is
the same at both cure betas and conserved under
motion — a form signature. Design: a profile
basis for the test/alt writes with nodes at the
extra radii (generalised higher-order family:
per-radius cancellation coefficients in place of
the single lambda), or equivalently a demand
solve with the extra radii as constraint rows.
Stage-0 kill-test: demand-form DE at beta = 1.02
with read radii = core + extra set + centres
(600 evals x ~10 states = ~6,000 screens, 1178
demand pricing form), gate on a feasible
both-cures-held read with extra radii clean;
construction pricing from the stage-0 result.

## Incidents

Inherited p752 RuntimeWarning only (invalid value
in log, background route), no deciding read
affected. No lost pre-charges, no re-spend, no
registration deviation. Post-run bookkeeping:
the 306 banked recovery states each carried the
constant alt-right pert block (identical to
1178's banked perts, alphaR = 0 throughout the
cycle); it was replaced by a reference field in
p1190_search.json after verifying identity
record by record — lossless, best records retain
full state, noted on the file's face
(slimming_note). Driver one process, 913 s.
