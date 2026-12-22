# Phase 1188 memo — THE TWO-CURE
# GUARD CYCLE (POSE LINE)

**VERDICT: K2 FAIL (prescribed-jet slice reads).**
One guard cycle (660 evals, 22,440 screens)
seeded from the banked two-cure combination
recovered zero joint states and pulled in no
third cure: best-recovery joint stays 54 (test 30,
neighbour 24), core 20/22, both cures held; no
eval in the cycle read joint < 54 with both cures
held, and the only extra cures were the two
already-known raw cures outside the guard
(beta = 1.005 at joint 61, beta = 1.025 at joint
62 with centre_bad 1). Neither K1p limb is met
(recovery 0 < 4; no third cure inside the guard),
so K1 is not met and no final evaluation ran.
Slice cost is the wall as posed: perts/lambda/
alpha motion in the registered cycle form does
not buy back any of the +8 joint states the two
blended knots cost over parity. Spend
{0 audits / 23,188 screens / 0 refined} vs caps
{40 / 120,000 / 6,000}; stage 0 {0 / 748 / 0}
inside sub-cap {4 / 20,000 / 600}; no guard
softened; no pickle; results ~768 KB. Cycle 2
refused by the registered progress rule (no
recovery to <= 52, no third cure inside guard).

Scope on the face: all reads are prescribed-jet
reads on the deleted background. The parity
footprint/flank carries remain the banked GRID
f64+mp reads (1176/1177); the two-cure state's
footprint was not read in this phase (no K1
candidate), so no multi-knot footprint carry is
claimed. Acceptance still fails everywhere:
joint 54 vs parity 46, right core and 18 other
core states bad.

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
Stage-0 gate disposition filed in
p1188_stage0.json before cycle spend: cycle runs
on EC pass, seed = two-cure combination.

## Cycle trajectory

One cycle, block-DE per knot in order
[1, 5, 2, 6, 3, 9, 10, 4, 7, 8, 0], 60 evals/knot,
24 vars/knot (alt-left perts 22 + lambda + alpha,
alphas free), neighbour and test pairs fixed,
objective as registered (joint recovery primary,
100,000 per held cure lost, +25,000 per extra
cure, guard/centre penalties). 660 evals charged
22,440 screens; all-in recovery rate undefined
(0 states recovered; 22,440 screens per zero
recovery, 23,188 all-in with ECs).

Per-knot outcome (best-recovery joint after each
knot): 54 at every knot. No knot bought a state.
Guard+both-cures evals: 373/660, with joint
distribution {54: 315, 55: 12, 56: 46} — the
guard-held both-cures set never reads below the
seed joint. Both-cures evals 576/660; guard-held
421/660; centre_bad > 0 in 35 evals; non-finite
reads in 67 evals (never counted as relief).

Cure knots are the stiffest: at knot 1
(beta = 1.0025) only 4/60 evals are guard-held
with both cures, at knot 5 (beta = 1.02) 6/60;
most perturbations lose a cure or break the
guard. The only joint < 54 evals in the whole
cycle (2/660, both joint 50) are the alpha = 0
population variants at the cure knots — i.e.
un-blending one cure knot, which recovers its
+4 slice cost exactly by losing that cure
(cure_loss 1, correctly rejected by penalty and
tracker eligibility). Recovery and cure loss are
the same move in this form; there is no eval
that separates them.

Raw-cure knots did not move: knot 2
(beta = 1.005) reproduced the raw cure only at
the seeded alpha = 0.95 population member
(eval 123, left +143.41511266362522, joint 61,
core 19/22, both held cures intact, guard
broken by 5); knot 6 (beta = 1.025) likewise
only at alpha = 0.8 (eval 183, left
+96.8748340069489, joint 62, centre_bad 1).
No perts/lambda motion at those knots reduced
their slice cost toward the guard; the third
cure needs -5 joint states at 1.005 and -6 plus
a centre fix at 1.025 from the two-cure seed,
more than the 1185 scan arithmetic suggested
(-1/-2 from the one-cure state), because the
second cure's +4 is already spent.

Depth/count both reported: count never moved
(best joint 54, core 20/22 throughout the
guard-held both-cures set); depth did move
inside the plateau. Best-fitness state (eval 625,
joint 54, core 20/22, both cures held) deepened
the beta = 1.02 cure to +656.6497563928801
(alpha 0.8815 at that knot, small alphas
0.01-0.08 drifted in at seven other knots at no
joint cost) and improved worst finite core depth
to -5731.208638723815 (seed -6076.19899599409).
Best-recovery by the registered rank (eval 25,
joint 54) holds the beta = 1.0025 cure at
alpha 0.5122 with depth +325.2240647158812 —
perts motion lets that cure survive at lower
blend — but its survivor set merely trades extra
radii (24.2086289525 2->1, new 24.2053582273
1/11); joint unchanged. The extra-radii cost
(5 radii x 2 betas = 10 states, offset by the
2 cured core states, net +8 vs parity) is
conserved under every motion the cycle found.

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The two-cure
combination (joint 54, core 20/22, guard-held at
slice strength, footprint unread) remains the
banked core-progress state; this cycle produced
no successor and adopted none. Best-fitness and
best-recovery states above are banked in
p1188_search.json / p1188_best_state.json as
records of the plateau, not candidates.

## What remains (priced, not run)

Measured rates: guard cycle 22,440 screens
(0 recovered — rate undefined); joint read 374;
beta scan 1,870; final-evaluation form ~933
screens + 2,679 refined; micro-solve 8,160/beta
(1180 form). The per-centre K1-class campaign
priced in 1185 (~46-68k screens + ~2.7k refined,
gated on this cycle) is NOT priced as viable on
current evidence: its gate read removed zero
states, so no recovery rate exists to extrapolate.

Logical next, kill-test gated:
(a) Expanded-variable cycle: neighbour-pair (and
test-pair) perts/lambda motion added to the
variable set, same 22,440-screen cycle form
(47 vars/knot if neighbour joins; screens/eval
unchanged). This cycle held both pairs fixed;
the neighbour slice (24, unchanged since parity)
and the test pair's own extra-radii response are
untested recovery addresses. Decides whether
recovery lives outside the alt-left form.
(b) Per-beta micro-solves at the cure knots
1.0025/1.02 (8,160 each, 16,320 total) with a
joint-cost objective and cure constraint: deeper
per-beta search than 60 DE evals, at the two
betas where the +8 actually sits.
(c) Multi-knot footprint/offset/interior read of
the two-cure state (final-evaluation form,
~933 + 2,679 refined, charged as a read not a
candidate evaluation): the two-cure state's
footprint is still unread; acceptance accounting
needs it before any campaign arithmetic.
(d) Right-core form: symmetric alt-right blend
scan (1,870) once a seed form is posed (1185
pricing stands; no relief signal from the left
form, right core untouched again here — best
right relief in-cycle remains ~1.2x class).

Wild: alpha as a designed function of beta with
per-knot slice-cost pricing in the design
(schedule re-pose in blend form — the cycle shows
cost is conserved under local motion, so the
design variable is which betas pay, not how);
a right-side blend pair anchored between the core
radii; a write form whose interior jet cancels at
the five extra radii by construction (the
extra-radii set {24.2061185899, 24.2071185899,
24.2061082273, 24.2071289525, 24.2086289525} is
the same at both cure betas and conserved under
motion — it is a form signature, not a tuning
residue).

## Incidents

Inherited p752 RuntimeWarning only (invalid value
in log, background route), no deciding read
affected. No lost pre-charges, no re-spend, no
registration deviation. Driver one process,
406 s.
