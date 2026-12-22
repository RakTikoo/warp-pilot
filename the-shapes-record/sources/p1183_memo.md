# Phase 1183 memo — THE MATERIAL-SEEDED
# GUARD CYCLE (POSE LINE)

**VERDICT: K1 PASS (prescribed-jet slice reads;
final evaluation morph frozen-TD, footprint at
GRID strength).** The material basin deepens to a
cure: raising the beta = 1.02 blend alpha from the
banked material state's 0.6 to 0.65 cures the left
core radius at beta = 1.02 (min_mm_ec
+95.50357715421671, all 26 directions good) inside
the guard — joint bad 50 (test 26, neighbour 24),
centre_bad 0, core 21/22 — and the cure persists
in final evaluation: morph slice bad 50 with exact
search-key agreement, slice core bad 21, footprint
0/300 bad at GRID strength (worst min_mm
+1.0555846747063067e-07), flank mp
+2.2366671446669317e-05 unmoved, zero
unadjudicated hairlines. This is the first core
cure inside the guard in the pose line. It is a
cure inside the charge guard (joint <= 56), NOT
the parity guard: joint 50 > parity 46, test slice
26 > 22, offsets 45/132 bad, interiors mp 12/102
bad — acceptance still fails, stated plainly.
Spend {4 audits / 27,487 screens / 2,678 refined}
vs caps {40 / 120,000 / 6,000}; stage 0
{0 / 4,114 / 0} inside sub-cap {4 / 20,000 / 600};
no guard softened; no pickle; results ~10.7 MB
(search record with 578 banked material states).

Scope on the face: EC, stage-0 and cycle reads are
prescribed-jet reads on the deleted background;
final slice/footprint/offsets/flank are morph
frozen-TD reads, interiors/flank mp as labelled.
The parity footprint/flank carries remain the
banked 1176/1177 GRID f64+mp reads.

## Entry controls

Both PASS. EC-PARITY-46: joint 46 (test 22,
neighbour 24), centre_bad 0, core 22/22, bad keys
exact vs 1176 survivor_keys, score diff inside
A-1166-1. EC-MATERIAL-51: joint 51 (test 27,
neighbour 24), centre_bad 0, core 22/22, left-core
beta = 1.02 min_mm_ec -18.299773147499764 exact
(diff 0.0), score diff inside A-1166-1, alphas
exact vs banked (0.6 at beta = 1.02,
0.029218600303378972 at 1.025, 0 elsewhere).

## Stage 0 — alpha-refinement reads

Nine joint reads, 3,366 screens. The basin
profile at beta = 1.02 is monotone and crosses
cure between alpha 0.55 and 0.65:
- alpha 0.50: joint 51, core 22/22, relief 7.51x.
- alpha 0.55: joint 51, core 22/22, relief 14.95x.
- alpha 0.65: joint 50, core 21/22, left core
  beta = 1.02 CURED at +95.50357715421671.
- alpha 0.70: joint 50, core 21/22, cured at
  +191.5093678255406.
- alpha 0.80: joint 50, core 21/22, cured at
  +373.82475645048913.
Cure depth grows with alpha at no further slice
cost (joint 50 at all three). Neighbouring-knot
reads: alpha(1.025) 0.0 leaves the seed relief
unchanged at joint 51; alpha(1.025) = 0.1 and
alpha(1.015) = 0.3 each cost +4 joint states
(55) with no core gain; alpha(1.03) = 0.3 breaks
the guard (joint 57). Blend depth pays only at
the shallow core beta itself. Evals-to-cure:
third alpha read; 1,122 screens of refinement
(1,870 including both ECs). Gate disposition
filed before cycle spend: cycle runs, stage-0
cure is a final-eval candidate alongside cycle
candidates.

## Cycle 1 — material-basin guard cycle

One full cycle, 660 evals, 22,440 screens charged
(11 knot tranches of 2,040), block-DE 24 vars/knot
under the registered core-cure objective. The
basin holds under cycling: 612/660 evals retain a
guard-held core cure, 611/660 inside the guard,
578/660 material (every material eval banked with
its state). No eval deepened relief beyond the
seed 59.92055438172002x (that figure is the
pre-cure seed point; once cured, the state leaves
the relief table). Spread occurred in 40 evals:
best-fitness state (eval 633, joint 55, test 31,
neighbour 24, core 21/22) cures left core
beta = 1.02 at +165.05053078352125 (alpha profile
peaked 0.87 at 1.02, 0.6 at 1.0025) and relieves
left core beta = 1.0025 by 10.638708977576854x
(-2760.8367254436234 -> -259.5086237684124) —
the same relief value as 1182's second material
eval, now identified: alpha = 0.6 at the
beta = 1.0025 knot. No second core cure was found;
the right core radius remains bad 11/11 in every
guard-held state, and best-by-key never improved
on the stage-0 cure state (joint 50). Slice cost
of the cure state vs parity: +4 test states (five
extra radii bad 1/11 each, core left 10/11 vs
11/11), neighbour unchanged at 24. Cycle 2 was
refused by the registered progress rule (cure
reached; final evaluation instead).

Template-seeding deviation (I-1183-1, below):
the cycle template was the stage-0 alpha = 0.65
cure state, not the alpha = 0.6 material seed.
The two states differ in exactly one component
(alpha at beta = 1.02), the K1 candidate came
from stage 0 and its final evaluation is
independent of the cycle, so no deciding read is
affected; the cycle trajectory is a basin test
seeded from the basin's cure point.

## Final evaluation (stage-0 cure candidate)

Candidate: alpha = 0.65 at beta = 1.02, all else
banked material state. Morph slice: bad 50/374
(test 26, neighbour 24, core 21), bad keys exact
vs search (agreement True), worst min_mm
-7549.414852571452. Footprint: 0/300 bad GRID,
worst +1.0555846747063067e-07 — held, identical
worst value to the parity footprint carry.
Offsets: 45/132 bad, worst -5001.5099535383215.
Interiors mp (anchors 1.0/1.025/1.045): 12/102
bad (test 6, neighbour 6, core 6 — both core
radii bad at all three anchors; the cure beta
1.02 is not an anchor). Flank f64 0/12 bad, mp
min +2.2366671446669317e-05, unmoved.
Unadjudicated hairline dirs: 0. K1 conditions
met as registered: core cure inside guard,
persists in morph slice (core 21 < 22), slice
joint 50 <= 56, footprint 0/300 GRID.

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The cure state
(joint 50, core 21/22, footprint 0/300 GRID
verified in final evaluation, flank mp unmoved)
is the first guard-held core-cured state and is
banked in p1183_search.json / p1183_best_state.json
(best_cure_guard, full state). It is not adopted
as a successor member: slice and offset/interior
acceptance still fail, and the right core and 20
other core states remain bad.

## Anatomy and what it means

The 1182 relief point was not a point the cycle
cannot hold — it was the shallow edge of a cure
basin. Blend depth at the shallow core beta
crosses cure at alpha in (0.55, 0.65] with slice
cost falling (joint 51 -> 50) as the core state
leaves the bad set, and cure depth then grows
freely with alpha. The demand/slice decoupling
is schedule-uniformity artefact, now with a cure
as proof: per-beta blend depth at the betas where
the core is shallow buys core states the global
forms could not buy at any slice price measured.
What is NOT shown: cure at deep betas or the
right core radius (bad 11/11 throughout), slice
recovery to the parity guard (joint 50 vs 46),
or offset/interior acceptance.

## Core campaign priced (not run)

Measured rates: alpha scan to cure at one shallow
beta = 5 reads x 374 = 1,870 screens (cure found
at read 3); guard cycle = 22,440 screens;
final evaluation = 933 screens + 2,678 refined.
Priced campaign per centre: alpha scans at the
10 remaining betas (5 alphas each, 18,700
screens) + two cure-seeded cycles (44,880) +
final evaluation (933 + 2,678 refined) =
~64.5k screens + ~2.7k refined; both centres
~129k screens + ~5.4k refined, kill-test gated
per beta (a beta whose alpha scan shows no
relief growth closes at scan depth). Open risks
priced as unknowns, not assumed: right-core and
deep-beta cure (no relief signal yet at either),
slice recovery 50 -> 46 under the parity guard,
offset/interior acceptance. Logical next if
charged: beta-by-beta alpha scans ordered by
core depth (shallowest first: left 1.0025 already
shows 10.64x at alpha 0.6), then a parity-guard
cycle seeded from the cure state. Wild: alpha as
a designed function of beta against the
non-monotonic core depth profile (schedule
re-pose in blend form), demand reads per knot
before construction.

## Incidents

I-1183-1 (registration deviation): stage-0
material/cure reads were folded into the search
trackers before cycle 1, so best-fitness — the
cycle template — was the stage-0 alpha = 0.65
cure state rather than the registered alpha = 0.6
material seed. Disclosed above; K1 candidate and
final evaluation are stage-0 products independent
of cycle seeding; no deciding read affected, no
spend changed.
I-1183-2: runtime restart killed the driver
during cycle1_k9 after its 2,040-screen tranche
charge, before any k9 eval banked (360 evals
banked through k3). Resumed from banked state;
k9 re-ran under the standing charge (no
re-charge), no banked read lost or re-spent.
Material-eval records were compacted on resume
(per_state/per_beta stripped; state, analysis and
core retained for all 578 material evals).
Inherited p752 RuntimeWarning only.
