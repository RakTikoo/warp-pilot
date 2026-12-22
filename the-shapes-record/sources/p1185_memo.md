# Phase 1185 memo — THE BETA-SPREAD
# KILL-TEST (POSE LINE)

**VERDICT: K1p POSITIVE (prescribed-jet slice
reads) via the relief-tally limb.** The cure
spreads to one further beta inside the guard and
material relief (≥10x) holds at three more:
left core cured at beta = 1.02 (banked, alpha
0.65) and beta = 1.0025 (alpha 0.8, min_mm_ec
+619.0456789293261, joint 54), MATERIAL at
beta = 1.01 (20.91x), 1.04 (11.04x) and 1.045
(12.25x) — relief tally 5/11 betas ≥ the K1p
bar of 4. The spread limb (≥3 cures total) is
not met (2 cures), K1 is not met (2 < 6 cures,
no right-core cure), and the right core radius
is NEITHER at every beta (best relief 1.73x).
Combination of the two curing alphas reads
joint 54 (test 30, neighbour 24), centre_bad 0,
core 20/22, guard-held, additivity exact.
Plainly: acceptance still fails everywhere —
joint 54 vs parity 46, right core and 18 other
core states bad, no final evaluation ran (no K1
candidate). Spend {0 audits / 21,318 screens /
0 refined} vs caps {40 / 120,000 / 6,000};
stage 0 {0 / 20,570 / 0} inside sub-cap
{6 / 40,000 / 600}; no guard softened; no
pickle; results ~288 KB.

Scope on the face: all reads are prescribed-jet
reads on the deleted background. The parity and
cure-state footprint/flank carries remain the
banked GRID f64+mp reads (1176/1177, 1183); no
morph read was charged in this phase.

## Entry controls

Both PASS. EC-PARITY-46: joint 46 (test 22,
neighbour 24), centre_bad 0, core 22/22, bad
keys exact vs 1176 survivor_keys, score diff
inside A-1166-1. EC-CURE-50: joint 50 (test 26,
neighbour 24), centre_bad 0, core 21/22,
left-core beta = 1.02 min_mm_ec
+95.50357715421671 exact (diff 0.0), score diff
inside A-1166-1 vs banked -137175.10347065877,
alphas exact (0.65 at 1.02,
0.029218600303378972 at 1.025, 0 elsewhere).

## Stage 0 arm A/B — per-beta scans

Alpha at the scanned knot in {0.3, 0.5, 0.65,
0.8, 0.95} from the cure state, 10 betas,
18,700 screens. Arm B (right core) read off the
same tables at no extra spend, as registered;
deciding beta 1.045 (right shallowest, parity
depth -2420.91). Classification is best
guard-held read (joint ≤ 56, centre_bad = 0);
raw = best regardless of guard.

| beta | left | alpha | joint | left min_mm / relief | right | right relief |
|---|---|---|---|---|---|---|
| 1.0 | NEITHER | — | 57–60 | raw 5.24x @0.95 | NEITHER | raw 1.26x |
| 1.0025 | CURE | 0.8 | 54 | +619.05 | NEITHER | 1.12x |
| 1.005 | NEITHER | 0.5 | 55 | 2.05x; raw CURE @0.95 (+143.42, joint 57) | NEITHER | 1.17x |
| 1.01 | MATERIAL | 0.95 | 56 | 20.91x (-77.52) | NEITHER | 1.73x |
| 1.015 | NEITHER | 0.65 | 55 | 2.06x; raw 4.98x @0.95 | NEITHER | 1.34x |
| 1.02 | CURE (EC) | 0.65 | 50 | +95.50 | NEITHER | 1.20x |
| 1.025 | NEITHER | 0.3 | 56 | 1.63x; raw CURE @0.8 (+96.87, joint 58, centre 1) | NEITHER | 1.04x |
| 1.03 | NEITHER | 0.3 | 56 | 1.40x; raw 10.06x @0.95 (joint 58) | NEITHER | 1.06x |
| 1.035 | NEITHER | 0.95 | 55 | 9.40x (-372.85) | NEITHER | 1.22x |
| 1.04 | MATERIAL | 0.95 | 56 | 11.04x (-437.23) | NEITHER | 1.34x |
| 1.045 | MATERIAL | 0.95 | 55 | 12.25x (-496.02) | NEITHER | 1.07x |

Anatomy. Left-core depth falls monotonically
with alpha at every beta (finite reads); the
blend always buys core depth. What binds is
slice cost: each blended knot adds +4 to +10
joint states over the cure state's 50 (extra
radii at that beta), while removing at most one
core state. Guard headroom above the cure state
is 6 states, so at most one further knot blends
inside the guard at scan alphas. Raw left cures
exist at four betas (1.0025, 1.005, 1.02, 1.025);
1.005 misses the guard by one joint state,
1.025 by two plus centre_bad 1 at alpha ≥ 0.65.
Beta = 1.0 has no guard-held read at any alpha
(joint 57–60). Beta = 1.035 sits just under
material inside the guard (9.40x at joint 55).
Non-finite left-core reads at alpha 0.3 (betas
1.0, 1.0025, 1.005) and alpha 0.5 (1.025, 1.045)
— singular prescribed jets at intermediate
blend; never counted as relief. Centre_bad
appears only at beta = 1.025, alpha ≥ 0.65.

Right core: NEITHER at all 11 betas, relief
1.04x–1.73x, including 1.07x at its shallowest
beta 1.045. The alt-left blend (centres
24.2046185899/24.2056185899) is left-localised;
the right core radius 24.2074588316 sits at its
support edge and barely responds at any alpha.
No alpha in the registered grid touches it.

## Stage 0 arm C — slice-recovery read

Three joint reads, 1,122 screens. None recovers
slice states: alpha(1.02) = 0.62 (cure kept,
+32.18284056201361) joint 50; alpha(1.02) =
0.64 (cure kept, +75.20949123721994) joint 50;
alpha(1.025) = 0 joint 50 — identical survivor
sets in all three. Cure crossing at beta = 1.02
bracketed to alpha in (0.60, 0.62]. The +4 joint
cost of the cure state vs parity (five extra
radii bad 1/11 at beta = 1.02, left core 10/11
vs 11/11) is not alpha-tunable in the registered
set; recovery needs perts/lambda motion, not
blend depth. Cheapest registered move toward
parity 46 without losing the cure: none found.

Gate disposition filed in p1185_stage0.json
before stage-1 spend: positive signal (tally 5),
combination reads run.

## Stage 1 — combination reads

Cure combination (alpha 0.8 at 1.0025 + 0.65 at
1.02, else cure state): joint 54 (test 30,
neighbour 24), centre_bad 0, core 20/22, both
cures held (+619.05, +95.50), guard-held,
additivity exact (54 = 50 + 4). Banked in
p1185_search.json / p1185_best_state.json with
full state. Not adopted as successor: joint 54
vs parity 46, acceptance untested at morph
strength and failing at slice strength.

Material combination (adding alpha 0.95 at
1.01, 1.04, 1.045): joint 71 (test 46,
neighbour 25), centre_bad 0, core 20/22, guard
broken, additivity exact (71 = 50 + 4 + 6 + 6 +
5). Per-knot slice costs are exactly additive;
there is no coupling discount to harvest. No
final evaluation: no K1 candidate, as registered.

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The cure state
(joint 50, core 21/22, footprint 0/300 GRID
verified in 1183) and the two-cure combination
(joint 54, core 20/22, guard-held at slice
strength, footprint not read) are the banked
core-progress states. Neither is adopted.

## Campaign re-priced (not run)

Measured rates this phase: beta scan 1,870
screens; combination read 374; slice-recovery
read 374. Prior measured: guard cycle 22,440;
final evaluation 933 screens + 2,679 refined;
micro-solve 8,160/beta (1180 form).

The binding constraint is now slice cost per
blended knot (+4..+6 joint) against guard
headroom (6 above cure state, 10 above parity),
not core-depth response. Priced next steps,
kill-test gated:
(a) Guard cycle seeded from the two-cure
combination (joint 54, core 20), core-cure
objective with joint-cost pressure, one cycle
22,440 screens: decides whether perts/lambda
motion recovers slice states while holding both
cures and pulling the raw-cure betas (1.005
needs -1 joint, 1.025 needs -2 and centre fix)
inside the guard. This is the cheapest deciding
read for the whole left-core line.
(b) Per-beta micro-solves at 1.005/1.025
(8,160 each) if (a) stalls: buy the specific
joint states those betas miss by.
(c) Right-core address: symmetric alt-right
blend scan (1,870) once a seed form is posed —
1178's alt-right seed was slice-poor (99/187)
with demand relief 189–2569x; construction
unpriced, no relief signal from the left form.
Per-centre campaign to a K1-class state
(≥6 left cures inside guard + final eval),
re-priced from measured rates: scans done
(18,700); (a) 22,440 + possible second cycle
22,440 + final eval 933/2,679 refined ≈
46–68k screens + ~2.7k refined, gated at (a).
Unknowns stated, not assumed: slice-recovery
rate under cycling (1183's basin cycle removed
0 joint states on its path), right-core form,
offset/interior acceptance, footprint of any
multi-knot blend state (unread).

Logical next if charged: (a), then (b) on stall.
Wild: alpha as a designed function of beta
against the non-monotonic core depth profile
with per-knot slice-cost pricing in the design
(schedule re-pose in blend form); a right-side
blend pair anchored between the core radii
whose support covers 24.2074588316 without the
alt-right seed's slice poverty.

## Incidents

None in driver execution; no lost pre-charges,
no re-spend. Inherited p752 RuntimeWarning
only, no deciding read affected. Design note:
arm B read off arm A tables per registration
section 4(B) — identical states, no double
spend.
