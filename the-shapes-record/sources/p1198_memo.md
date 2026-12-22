# Phase 1198 memo — THE CURE-HELD NODED SOLVE
# (POSE LINE)

**VERDICT: K2 FAIL (the kill gate stops
tranche 1).** The cure-held noded solve at
ki = 5 (beta = 1.02) ran its first 6,000-screen
tranche with the core/centre directions at
cure-loss weight (100,000 per bad direction;
extra-radii dirs at 1,000). The signature fall
did not survive the weighting: of 600 evals, 51
were cure-held (left core and all four centres
clean), and EVERY cure-held eval read the
signature at exactly its seed level — extra_dirs
= 104, 26/26 at all four radii, not one
direction moved. The signature did fall in 24
evals, six of them to <= 23 and four to zero —
and every one of those evals paid with the left
core (26/26) and the centres (26–52 dirs): the
fall is a relocation, exactly what the kill
gate was registered to exclude. Gate evals 0,
qualifying evals 0. Per the charge, tranche 1b,
tranche 2 (ki = 1), the transplant and the
final evaluation did not run. Spend {0 audits /
6,384 screens / 0 refined} vs caps
{40 / 60,000 / 6,000}; stage 0 {0 / 384 / 0}
inside sub-cap {6 / 15,000 / 600}; no guard
softened; no pickle.

Scope on the face: all search reads are
prescribed-jet demand reads on the deleted
background at the single knot beta = 1.02. The
parity footprint/flank carries remain the
banked GRID f64+mp reads (1176/1177); the
52-state's footprint is still unread. Acceptance
still fails: the standing best remains parity
(joint 46) as the footprint-held baseline and
the 52-state (joint 52, core 20/22, cures
+463.76/+57.47) as the core-progress record.
Nothing in this phase is a successor.

## Entry controls

Both PASS. EC-52STATE: joint 52 (test 28,
neighbour 24), centre_bad 0, core 20/22, both
cure depths exact (diff 0.0:
+463.76228480621984 at beta = 1.0025,
+57.467380974510604 at beta = 1.02), bad keys
exact vs the banked 1190 record, score diff
+2.91e-11 inside A-1166-1. EC-N155: 1195 Arm
N's eval-155 block through this phase's noded
evaluator at ki = 5 — required 75 exact,
signature exactly {24.2061185899: 0,
24.2071185899: 10, 24.2061082273: 0,
24.2071289525: 13}, demand diff 0.0 vs
8297.902138719823.

Stage-0 gate setup (no evaluations): the ki = 5
demand reference computed from the seed block's
pert data equals the registered incumbent level
8589.1599182944 exactly; the ki = 1 seed block's
reference is 3278.989139418478 (banked in
p1198_stage0.json; tranche 2 never ran, so it
was never used).

## Tranche 1a (ki = 5, 6,000 screens)

Form control PASS (eval 1, the seed block:
n_bad exact at all 8 shared radii, min_mm_ec
diffs at rounding scale vs the EC joint read —
the seed reads required 104, core and centres
clean, demand 8589.1599182944 = reference).

Population: seed block, the five banked 1195 K1
blocks, alpha variants, single-family clouds
(RNG 119801). Under the re-posed fitness the
banked K1 blocks sit at evals 2–6 and read
exactly as 1195 banked them — eval 2 (the
eval-155 block): extra 23, core 26, centre 26,
demand 8297.90; evals 4–6 (the signature-zero
blocks): extra 0, core 26, centre 52, demands
7420.35 / 7433.68 / 6627.89 — cure-losing every
one, as registered.

Trajectory (600 evals):
- Cure-held evals: 51/600. Extra_dirs in every
  cure-held eval: 104 (the seed level; the
  distribution has a single value). Best
  cure-held eval (218): signature 26/26 at all
  four radii, demand 5638.43 — demand fell by a
  third at constant signature, the 1192
  decoupling again, now inside the cure-held
  set itself.
- Signature-falling evals (extra < 104): 24,
  of which cure-held: 0. Six read extra <= 23;
  four read extra = 0 (evals 4, 5, 6, 87). All
  24 carry core_dirs = 26; centre_dirs 26–52.
- Best count (minimum required_dirs): 52, at
  eval 87 — extra 0 bought with core 26 +
  centre 26, demand 8005.22. Even the
  total-count minimum under the cure-loss
  weighting is a relocation state.
- Gate evals (cure-held, extra <= 23, demand
  <= 8589.1599182944): 0. Qualifying evals
  (required = 0 at demand <= reference): 0.
- All-in rates: 0 gate evals and 0 qualifying
  evals in 6,000 screens — no rate exists; no
  extrapolation is priced. The un-run tranches
  (1b, 2a, 2b) are NOT re-priced as viable: the
  gate they were gated on returned a clean
  negative, not a near miss.

## Anatomy

1195 established that independent node jets CAN
zero the extra-radii signature at incumbent-
level demand. This phase prices the other half
of that result: at the beta = 1.02 knot, the
directions the nodes must cancel at the extra
radii and the directions that hold the left
core and the centres are the same directions.
With relocation priced at 100,000 per
direction, the search still found the
signature-zero states — they are the cheapest
states in the landscape even at that weight,
because 104 extra dirs at 1,000 outweigh 78
relocated dirs at 100,000 only in the count,
not in feasibility — and it found nothing
between: the cure-held set and the
signature-falling set are disjoint, with no
eval holding the cure and moving the signature
by even one direction. The noded form breaks
the centre-to-flank slaving (1192) for the
signature considered alone; it does not break
the coupling between the signature and the
cure at this knot. Whether the coupling is a
property of the knot (the cure knot is where
the +6 cost sits) or of the form is not decided
here — tranche 2 at ki = 1 was gated off by
the registered design before it could speak,
and this memo does not price its revival on
this evidence.

## Best state

Unchanged. Parity (joint 46, core 22/22,
footprint-held) remains the acceptance
baseline; the 52-state (joint 52, core 20/22,
both cures held, footprint unread) remains the
banked core-progress record. This phase banks
no new state: its best cure-held eval is a
seed-class block (signature unmoved), and its
signature-zero evals are relocations already
banked in kind by 1195.

## What remains (registered, not run)

Logical:
(a) 52-state footprint/offset/interior read
(~933 screens + 2,679 refined): its footprint
is still unread; acceptance accounting needs
it before any further campaign arithmetic on
the 52-state.
(b) Slice-solved alt-right micro-solve (8,160
screens): the right core remains untouched by
every form tried, including both noded solves
(26/26 throughout 1195 and here).
(c) The ki = 1 noded question, re-posed only
with a new mechanism (anti-loop rule): e.g. a
cure-held solve whose node set also covers the
alt-left centres' own radii, so the relocation
target is inside the form — scoping only, no
price banked.
Wild:
(d) Global schedule re-pose against the
non-monotonic core depth profile (1180's wild
item, still unrun).
(e) A two-knot simultaneous noded solve (both
cure knots in one form, joint cure-loss
weighting across knots) — the single-knot
form cannot express a cross-knot trade; priced
only if (c)'s scoping supports it.

## Incidents

I-1198-1 — tranche 1a first-attempt crash and
deterministic restart. The first driver run
crashed inside tranche 1a's initial population
evaluation (IndexError: the population builder
produced 38 members against population-40
indexing — a driver defect in the cloud
composition counts, not a parameterisation
defect). The crash consumed 38 of the 600
tranche evals; no tracker record was banked
and no deciding read rests on them (the form
control had not completed). The
tranche_1a_ki5 charge (6,000 screens) stood
once; after the fix (node-pert clouds 11 -> 13,
population exactly 40; DE loops indexed by the
actual population size), the DE restarted
deterministically (same RNG seed 119801)
inside the same charged tranche and completed
all 600 evals. Entry controls and the stage-0
gate setup had banked before the crash and
were not re-run. No uncharged evaluation of
any kind was run (entry 2322). The incident is
also noted in the registration. Verdict bars
unchanged; the restarted run's form control
passes.
I-1198-2 — inherited p752 RuntimeWarning only
(invalid value in log, background route), no
deciding read affected. No lost pre-charges
beyond I-1198-1's charged-once tranche, no cap
approached, no other registration deviation.
