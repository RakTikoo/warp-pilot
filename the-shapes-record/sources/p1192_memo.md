# Phase 1192 memo — TEST-PAIR MICRO-SOLVES
# (LOGICAL) + EXTRA-RADII-CANCELLING WRITE
# FORM STAGE-0 (WILD) (POSE LINE)

**VERDICT: K2 FAIL (prescribed-jet slice reads).**
Both arms fail their gates. Arm L's focused
micro-solve at the first cure knot recovered zero
states in 240 evals (minimum joint over all evals
52, the seed value itself), so the registered
kill-test gate refused the second solve. Arm W's
cancelling form never produced a feasible demand
read in 600 evals: the required-set bad-direction
count never fell below the seed's 104 (four extra
radii x 26/26 directions), even though demand
itself fell 11x — the form moves demand freely
and the extra-radii signature not at all. Neither
K1p limb is met (recovery 0 < 4; cancelling-form
gate failed), so K1 is not met and no final
evaluation ran. The +6 over parity is now
conserved under three distinct attack forms:
broad expanded cycles (1188/1190), a focused
test+alt micro-solve at the cure knot (1192
Arm L), and a by-construction cancelling form
with per-member cancellation coefficients (1192
Arm W). Spend {0 audits / 14,908 screens /
0 refined} vs caps {40 / 120,000 / 6,000};
stage 0 {0 / 6,748 / 0} inside sub-cap
{6 / 40,000 / 600}; no guard softened; no pickle.

Scope on the face: all reads are prescribed-jet
reads on the deleted background. The parity
footprint/flank carries remain the banked GRID
f64+mp reads (1176/1177); the 52-state's footprint
is still unread (no K1 candidate; the read is
priced below). Acceptance still fails: joint 52
vs parity 46, right core and 18 other core states
bad. The 52-state remains the banked
core-progress record, not a successor candidate;
parity remains the footprint-held baseline.

## Entry controls

Both PASS. EC-PARITY-46: joint 46 (test 22,
neighbour 24), centre_bad 0, core 22/22, bad keys
exact vs 1176 survivor_keys, score diff
+1.46e-11 inside A-1166-1. EC-52STATE: joint 52
(test 28, neighbour 24), centre_bad 0, core
20/22, both cure depths exact (diff 0.0:
+463.76228480621984 at beta = 1.0025,
+57.467380974510604 at beta = 1.02), bad keys
exact vs the banked 1190 record, score diff
+2.91e-11 inside A-1166-1.

## Stage 0 — Arm W cancelling-form demand
## kill-test (6,000 screens)

Form control (as corrected by Amendment
A-1192-1): PASS. The seed block in the cancelling
parameterisation reproduces the 52-state's
beta = 1.02 reads at all 8 shared radii: n_bad
exact everywhere; min_mm_ec diffs 0.0 at 7 radii
and 2.27e-13 at the left core (z round-trip
rounding scale, banked on the record's face).
Seed eval: required-set bad dirs 104 (the four
extra radii at 26/26 each; left core cured,
centres clean), right core 26/26, demand
max|ds2| = 8589.1599182944 — exactly the
registered incumbent reference level.

Solve outcome (DE, 49 vars, 600 evals x 10
states): feasible evals 0; gate-pass evals 0.
The required-set count NEVER fell below the
seed's 104 — minimum 104 (seed and 373/600 evals
sat exactly at 104; the rest were worse). Every
extra radius reads 26/26 bad directions in the
best-fitness eval (eval 549), exactly as in the
seed: the signature is a full-direction failure
at each radius, not a hairline. Demand, by
contrast, is freely movable: minimum demand over
the run 775.95, best-fitness demand 893.90 —
an 11x fall at constant signature. Demand and
the extra-radii signature are decoupled in this
form: per-member lambdas and full pert motion at
the knot buy demand reduction and buy nothing at
the extra radii. The gate (feasible with demand
<= 8589.1599182944) therefore fails on its
feasibility limb, not its demand limb; no
construction is priced from a failed gate (the
K1p limb requires the pass). The right core was
untouched (26/26 in seed and best).

Anatomy: at beta = 1.02 the extra radii sit in
the flanks of the test/alt member writes, where
the HO jet polynomial is slaved to the members'
centre data. Giving each member its own
cancellation coefficient changes the polynomial's
higher-order terms but not the flank reads'
sign: 600 evals of joint pert/lambda/alpha
motion never moved one direction at any extra
radius. A form that could cancel there needs
independent profile content AT the extra radii
(nodes there with their own jets), which is a
new write family, not a re-parameterisation of
this one — registered under What remains.

## Stage 1 — Arm L micro-solve 1 (8,160 screens)

Solve 1 at knot ki = 1 (beta = 1.0025), 47 vars
(test+alt sub-block, neighbour fixed), 240 evals
x 34 states from the 52-state, 1190 fitness form.
Trajectory: minimum joint over ALL 240 evals is
52 — no eval, cure-losing or not, read below the
seed. Guard-held both-held evals 118/240, minimum
52; 12 evals at exactly 52; recovery evals 0;
no third cure, no right-core state. Best fitness
52 with the seed's survivor structure (four extra
radii x 2 betas, left core 9/11, right core
11/11, neighbour cores 11/11 + 11/11,
24.2108789525 x 2). All-in rate: 0 states
recovered in 8,160 screens — no rate exists and
no extrapolation is priced.

Kill-test gate (registration section 5): solve 2
at beta = 1.02 required a guard-held both-held
state at joint <= 51 from solve 1. NOT MET
(best 52). Solve 2 was not run; 8,160 screens
unspent. The focused solve at the measured
recovery address (1190: both refunds were
test-pair motion at the cure knots) finds
nothing further at 240-eval depth: the refund
1190 bought was the shallow part of the test
block's freedom at these knots, and the
remaining four radii do not refund at the same
address at this depth.

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The 52-state
(joint 52, core 20/22, cures +463.76/+57.47,
footprint unread) remains the banked
core-progress record — no successor produced or
adopted in this phase. Acceptance still fails.

## What remains (priced, not run)

Logical:
(a) Alpha(beta) schedule stage-0 (1190 design
(d), ~16,694 screens): construct the four-blend
schedule state from banked alphas (joint read
374) + test-pair micro-solves at the two raw-cure
knots 1.005/1.025 (2 x 8,160); gate on joint
<= 56 with four cures held. This is now the only
priced route that changes WHICH betas are cured
rather than re-attacking the conserved +6.
(b) Footprint/offset/interior read of the
52-state (final-evaluation form, ~933 screens +
2,679 refined, charged as a read): its footprint
is unread; acceptance accounting needs it before
any campaign arithmetic.
(c) Slice-solved alt-right micro-solve (1190
design (c), 8,160 screens): blend-form solve at
one beta (1.015 best raw relief, or 1.045
shallowest) with alphaR + alt-right perts free
inside the guard, both cures held; gate on
material relief inside the guard. The right core
remains untouched by every form tried.

Wild:
(d) A write family with independent profile
content at the extra radii (nodes at
{24.2061185899, 24.2071185899, 24.2061082273,
24.2071289525} carrying their own jets), posed
against Arm W's anatomy: the flank-slaved
polynomial cannot cancel there by construction,
a noded family could. Stage-0 demand kill-test
in Arm W's form (~6,000 screens) with the gate
as registered here.
(e) Global schedule re-pose against the
non-monotonic core depth profile (1180's wild
item, still unrun).

No campaign is priced as viable from this
phase's rates: Arm L's recovery rate is zero at
the 52 plateau and Arm W's gate failed.

## Incidents

I-1192-1 — Arm W form-control halt and
Amendment A-1192-1. The first driver run halted
after the ECs (both PASS) at the Arm W form
control: the implementation demanded bit-exact
min_mm_ec equality between the direct EC read
and the z-round-tripped seed eval, which
rounding (~1 ulp in the jets) makes unattainable;
that demand exceeded the registered control
(reproduction of the reads: n_bad per radius).
Amendment A-1192-1 was filed in the registration
before the restarted tranche ran, correcting the
control to its registered form (n_bad exact;
min_mm_ec diffs banked with a 1e-6 relative
rounding-scale tolerance — a real defect moves
min_mm_ec by O(1)+ and still halts). The
corrected control PASSES (diffs 0.0 at 7 of 8
radii, 2.27e-13 at the eighth). The Arm W
tranche was charged once (6,000 screens); the
halted attempt used 40 of its 600 evals; the DE
restarted deterministically (same RNG seed)
inside the same charged tranche; no uncharged
evaluation of any kind was run (entry 2322).
Verdict bars unchanged.
I-1192-2 — inherited p752 RuntimeWarning only
(invalid value in log, background route), no
deciding read affected. No lost pre-charges, no
cap approached, no other registration deviation.
Driver two runs (halted + full), ~7 min total.
