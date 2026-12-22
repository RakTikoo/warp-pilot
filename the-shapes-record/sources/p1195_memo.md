# Phase 1195 memo — ALPHA(BETA) SCHEDULE
# STAGE-0 (LOGICAL) + NODED WRITE FAMILY
# STAGE-0 (WILD) (POSE LINE)

**VERDICT: K1 PASS (the noded-form limb).**
The noded write family breaks the centre-to-flank
slaving that convicted every previous form: in
600 demand-read evals at beta = 1.02 the
extra-radii signature fell from the seed's 104
(26/26 at all four radii) to ZERO at all four
radii in three separate evals, at demand below
the incumbent reference level — the first
movement of that signature in the whole attack
line (1188/1190 cycles, 1192 micro-solve, 1192
cancelling form all moved it by exactly nothing).
Five evals meet the charged K1 noded limb
(required-set count < 104 with demand at the
alt-left level, fall located at the extra radii);
the best reads required 75 at demand 8297.90 <=
8589.1599182944. The composition caveat is on
the face below: every K1 eval pays for the
clearing with the beta = 1.02 core cure and the
alt-left centres inside the demand read, so no
eval is feasible (required = 0 never occurred)
and the campaign is a cure-held constrained
solve, priced from the measured form in What
remains — not run. Arm A (the schedule) also
produced a third cure inside the guard
(beta = 1.025 at joint 56, the guard's edge),
meeting the K1p schedule limb, but no state
reached joint <= 52 with three cures, so the
schedule limb of K1 is not met and no final
evaluation ran. Spend {0 audits / 39,762 screens
/ 0 refined} vs caps {40 / 120,000 / 6,000};
stage 0 {0 / 23,442 / 0} inside sub-cap
{6 / 40,000 / 600}; no guard softened; no pickle.

Scope on the face: all search reads are
prescribed-jet reads on the deleted background;
Arm N reads are single-knot (beta = 1.02)
demand reads in the 1192 Arm W form. The parity
footprint/flank carries remain the banked GRID
f64+mp reads (1176/1177); the 52-state's
footprint is still unread. Acceptance still
fails: the standing best remains parity (joint
46) as the footprint-held baseline and the
52-state (joint 52, core 20/22) as the
core-progress record. Arm A's best third-cure
state (joint 56, three cures) and Arm N's K1
blocks are banked records, not successors.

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

## Stage 0 — Arm A: alpha(beta) schedule
## (16,694 screens)

Construction read (374 screens): the schedule
state (52-state + alpha(1.005) = 0.95,
alpha(1.025) = 0.8, the banked 1185 raw-cure
alphas) reads joint 72, centre_bad 2, core_bad
19 — NOT guard-held. The transplant does cure
the left core at beta = 1.025 in the raw read
(cure count 3: 1.0025, 1.02, 1.025), but at
joint 72 with two centres bad it buys nothing
usable: the banked alphas were measured on a
different base state, and on the 52-state's
perts the naive schedule is expensive. HELD_A
therefore stayed the seed set S.

Micro-solve 1 at ki = 2 (beta = 1.005; 240
evals, 8,160 screens): no guard-held state
below the seed, no third cure (best fitness
joint 61). The 1.005 blend, a raw cure on the
1185 base, does not cure at this knot under
solve from the 52-state.

Micro-solve 2 at ki = 6 (beta = 1.025; 240
evals, 8,160 screens): A THIRD BETA CURES
INSIDE THE GUARD. Best third state: joint 56
(the guard's edge), centre_bad 0, both seed
cures held, left core cured at {1.0025, 1.02,
1.025} (cure count 3), core 19/22. First third
eval at cumulative search eval 371. One third
eval in this solve; best fitness / best
recovery joint 52 (the seed's own level, no
recovery below 52).

## Stage 1 — Arm A deepening (16,320 screens)

Triggered as registered (a guard-held
three-cure state at joint 56 in (52, 56], no K1
candidate). Micro-solves at ki = 8
(beta = 1.035) and ki = 10 (beta = 1.045), the
two cheapest remaining material knots by the
1185 slice cost, template alpha set to 0.95:
each found further third-cure states (1 and 2
evals; four third evals across the phase) but
none at joint <= 52 — best third stayed 56,
best recovery stayed 52. The schedule buys the
third cure at exactly the guard's edge and no
cheaper: per-knot slice costs remain additive
(1185's law), and refunding the +4 to reach 52
is the same conserved extra-radii cost Arm N
attacks. No K1 candidate; no final evaluation.

Arm A all-in rate: the third cure cost 16,694
stage-0 screens (construction + two solves) and
sits at joint 56; 16,320 further deepening
screens bought no joint reduction. No campaign
is priced from Arm A alone (see What remains —
the routes converge on Arm N's transplant).

## Stage 0 — Arm N: noded write family
## (6,000 screens)

Form control: PASS. The seed block (Arm W
cancelling parameterisation + node perts 0,
node lambdas 0) reproduces the 52-state's
beta = 1.02 reads at all 8 shared radii: n_bad
exact everywhere; min_mm_ec diffs 0.0 at 7
radii and 2.27e-13 at the left core (the
A-1192-1 rounding-scale form). Seed eval:
required-set bad dirs 104 (the four extra radii
at 26/26; left core cured; centres clean),
exactly the 1192 Arm W seed.

Solve outcome (DE, 97 vars, 600 evals x 10
states): feasible evals 0; K1-limb evals 5
(evals 155, 201, 391, 535, 588); K1p-limb evals
40. THE SIGNATURE MOVES. Best eval (155, also
best fitness): required 75, demand (8-pert)
8297.902138719823 <= 8589.1599182944, signature
{24.2061185899: 0, 24.2071185899: 10,
24.2061082273: 0, 24.2071289525: 13} — two extra
radii fully clean, the other two fallen. By
eval 391 the signature is ZERO AT ALL FOUR
RADII (0/26 each; also evals 535, 588), at
demands 7420.35 / 7433.68 / 6627.89, all below
the reference. The 8-pert demand maximum in the
best eval is carried by a member pert, not a
node — the nodes cancel at the extra radii
without needing jets beyond the incumbent's own
demand level. Right core untouched (26/26 in
seed and every tracked eval).

Composition caveat (deciding for what this
buys): in EVERY K1 eval the left core reads
26/26 (the beta = 1.02 cure is lost inside the
demand read) and both alt-left centres read
26/26 each; test and neighbour centres stay
clean. The count arithmetic is a relocation as
well as a clearing: at eval 155 the extras fall
104 -> 23 (−81) against +52 relocated (core 26
+ one alt centre 26); at evals 391+ the extras
fall 104 -> 0 (−104) against +78 relocated
(core 26 + alt centres 52), netting 78. The
registered fitness (−1000 per required dir,
location-blind) found the cheapest total, and
the cheapest total spends the cure. What the
stage-0 establishes is the FORM result: the
signature is cancellable at the extra radii by
independent node jets at incumbent-level
demand — the slaving that 1192's anatomy
proved for centre-slaved forms does not bind a
noded form. What it does not establish is a
state: holding the cure and the centres while
the nodes cancel is a constrained solve that
this fitness did not pose. Feasibility
(required = 0) was never approached (minimum
required over 600 evals: 75).

## Best state

Parity remains the footprint-held acceptance
baseline (joint 46, core 22/22). The 52-state
(joint 52, core 20/22, cures +463.76/+57.47,
footprint unread) remains the banked
core-progress record. New banked records, not
successors: Arm A's best third state (joint 56,
three cures at {1.0025, 1.02, 1.025}, footprint
unread) in p1195_schedule.json; Arm N's five K1
blocks (full 97-var blocks) in p1195_arm_n.json
k1_evals. Acceptance still fails.

## What remains (priced, not run)

The campaign priced from Arm N's measured form
(the charge's K1 pricing obligation):

(a) Cure-held noded solve at ki = 5
(beta = 1.02): the Arm N form with the fitness
re-posed — left-core and centre dirs at
cure-loss weight (100,000 class, the joint
machinery's form), extra-radii dirs at 1,000 —
so the solve must hold the cure and the centres
while the nodes cancel. Measured basis: the
unconstrained signature reached zero by eval
391 of a 6,000-screen tranche; the constrained
rate is unmeasured, so two tranches are priced
(2 x 6,000 = 12,000 screens) with a kill gate
after the first: continue only if some eval
holds core + all four centres clean with extra
signature <= 23 (the eval-155 level) at demand
<= 8589.1599182944.
(b) The same cure-held noded solve at ki = 1
(beta = 1.0025), the other cure knot where the
+6 cost sits: 12,000 screens, same gate form.
(c) Transplant: both cured knot blocks into the
full state (noded groups enter state_groups as
their own group type) + joint read, 2 x 374 =
748 screens. Success reads joint <= 46 + the
extra-radii cost refunded with both cures held
— the 52-state at parity cost — or better with
Arm A's third cure (the schedule's ki = 6 third
state is a separate knot and composes by 1185
additivity).
(d) Final evaluation of the transplanted state
(1192 section 5 form): ~933 screens + 2,679
refined.
Campaign total: ~25,700 screens + 2,679
refined, stepwise gated at (a). This is now the
pose line's lead construction: it is the only
form in the line's history that has moved the
extra-radii signature at all.

Logical, still open:
(e) 52-state footprint/offset/interior read
(~933 screens + 2,679 refined): its footprint
is unread; acceptance accounting needs it
before any campaign arithmetic beyond (c).
(f) Slice-solved alt-right micro-solve (8,160
screens): the right core remains untouched by
every form tried, including the noded form's
demand read (26/26 throughout).
Wild:
(g) Global schedule re-pose against the
non-monotonic core depth profile (1180's wild
item, still unrun).
(h) Noded forms at the neighbour pair's extra
radii and at non-cure knots — the node idea is
now a general instrument, priced per knot at
the (a) tranche rate.

## Incidents

I-1195-1 — Arm N first-attempt crash and
deterministic restart. The first driver run
crashed inside Arm N's initial population
evaluation (UnboundLocalError: the nested
evaluate() closure rebound the best/best_count
trackers instead of mutating them — a driver
defect, not a parameterisation defect). The
crash consumed 1 of the 600 tranche evals (the
seed eval's read completed; its bookkeeping did
not). The stage0_arm_n tranche charge (6,000
screens) stood once; after the fix (nonlocal
trackers), the DE restarted deterministically
(same RNG seed 119505) inside the same charged
tranche and completed all 600 evals; Arm A had
already banked and was not re-run. No uncharged
evaluation of any kind was run (entry 2322).
The incident is also noted in the registration.
Verdict bars unchanged; the restarted run's
form control passes.
I-1195-2 — inherited p752 RuntimeWarning only
(invalid value in log, background route), no
deciding read affected. No lost pre-charges, no
cap approached, no other registration deviation.
Driver three runs (Arm A + crash, restart,
completion), stage-0 + stage-1 as recorded in
the spend file.
