# Phase 1057 — memo

THE MARGIN TRADE AT THE CONSTRUCTION'S
OWN LEVELS: stage A posed the window's
levels at 1054's bracket-manifold
content and re-verified the constructed
state at deciding strength; stage B
(the margin LP) was gated on the bank.
Verdict: **Z4** — the bank fails on the
phi clause at located strength; stage B
did not run. This memo carries the
record: the correction instruction and
its adoption, controls, the level pose,
the exact re-reads, the gate, the
incidents, the spend.

## The parent correction instruction
## (Amendment A1 — acknowledged here,
## as instructed)

Received before any computation in
this phase (ledger entry 2127, phase
1055's landing): (1) the construction
line's sampled interval-phi reads are
WITHDRAWN — 1051's banked 3.9227e-11
does not survive the exact re-read
(interval 33 located maximum
1.0000001429086391 at r =
4.69064073774038, offset 0.0043 from
knot 33); phi was solved at the
construction's sample points, not on
the intervals. (2) 1054's state carries
the same construction and sampled read;
its headline is downgraded to
sampled-strength pending exact re-read.
This phase was instructed to adopt
1055's instrument for every deciding
interval read, to re-read 1054's phi
exactly (all intervals, 33 first) and
its sigma exactly as well, before
banking anything. (3) If phi falls, the
bank fails as a Z4 with an
interval-exact phi construction as the
named successor genus, and stage B
does not run on a fallen premise.
(4) Psi (proved), the scale contents
and level provenance (point reads),
and the bracket rank/nullity stand
exactly. The instruction was followed
in every particular; the registration
carries it as Amendment A1. The B2
upper was never computed for the
record and is quoted nowhere.

## Entry controls (stage 0 — 1,214
## screens, all pass; p1057_stage0.json)

(a) SAMPLED CONTROL: 1054's banked
sampled record reproduced through the
original path (p1054_joint.sweep47,
1054's own configuration — the engine
configured with SREQ_R per
p1054_final.py line 81) at diff 0.0 on
every field: interval E_sigma
1.3609840559804908e-17 (sampled),
E_phi 3.9226807970262207e-11 (sampled),
E_psi 0.0, max knot EOM
8.268390662985281e-12, eom_bad 0,
n_bad 16, worst margin
-8549.610806167128, scale_bad TRUE
under the old levels, held scales
{0.43495639238742134,
0.43332680064931095, 4.829348808934456,
0.44507773815716245}. (b) EVALUATOR
VALIDATION: the copied 1055 Evaluator
vs read_at at five radii (including
r = 4.69064073774038): max |delta| =
0.0, bit-exact. (c) PSI-ZERO:
IntervalReader.psi_zero on 1054's Z is
True (proved, state data).

## Stage A — the pose and the exact
## re-read (3,111 screens;
## p1057_stageA.json, p1057_levels.json)

Levels: L_k = (1 - 1e-3) * C_k =
{31: 0.4345214359950339, 32:
0.4328934738486616, 33:
4.824519460125521, 34:
0.4446326604190053}; slack rule and
provenance in p1057_levels.json (the
bracket-manifold chi-only content;
the old 1051 levels are not targets
anywhere in this phase).

Interval re-reads (1055 instrument as
copied: p1057_lib.py / p1057_exact.py,
diff-verified against phase1055's
originals — only ROOT, the spend file
and CAP_TOTAL differ; 25 Lobatto
nodes, eval_full, true floored
ratios; golden refinement of the phi
maximum on intervals 33 and 32):

| iv | phi located | argmax r | sigma located | phi sampled |
|----|---------------|----------|---------------|-------------|
| 29 | 2.1307e-10 | 4.6507975042 | 1.7594e-17 | 3.2759e-11 |
| 30 | 8.2684e-12 | 4.6656185899 | 2.1380e-20 | 9.6830e-13 |
| 31 | 3.9227e-11 | 4.6718685899 | 6.7467e-19 | 3.9227e-11 |
| 32 | 1.0000000786782 | 4.6905062766 | 2.9420e-18 | 2.7504e-12 |
| 33 | 1.0000001995952121 | 4.6906186154 | 1.4393e-18 | 8.4540e-13 |
| 34 | 2.0343e-12 | 4.7009739290 | 2.1000e-20 | 6.4329e-14 |

(Phi located = golden-refined on
intervals 32/33, node-located
elsewhere; sigma located = node
maximum; sampled = the lineage
offsets {0.318, 0.5, 0.691}, record
only.) At the registered comparison
point r = 4.69064073774038 (interval
33): phi ratio 1.0000001429086391,
|E_phi| = 0.7278778605782956 —
1055's 1051-state values to all
digits; the sigma re-pose between
1051's and 1054's states does not
move the phi swing at that point at
this precision. The swing pins phi at
~1.0 against knot 33 from both sides
(intervals 32 and 33); every other
interval's phi is <= 2.14e-10.

Knot/scale/dust clauses (point
reads): max knot EOM
8.268390662985281e-12; held ratios
exactly 1.001001001001001 at all four
knots (within the +-2e-3 band);
dust 1.9372e-07 / 1.9443e-07 /
1.9796e-07 against caps 2.4139e-06 /
2.4622e-06 / 2.7057e-06 — in caps.
Sampled layer under the posed
configuration (record only): scale_bad
FALSE, worst margin
-8549.610806167128, n_bad 16 (all
margin points), eom_bad 0.

GATE: phi_at_bar_LOCATED FALSE; every
other clause TRUE. The bank fails;
no banked state was written; stage B
did not run (its machinery was not
copied or touched — it stands in
phase1054/work/stageB/ for the
successor).

## Incidents

Parent correction instruction
(Amendment A1): acknowledged above,
followed in every particular.

I-1057-1 (control configuration,
owned): control (a)'s first run swept
under p1054_windows' import-time
configuration (SREQ_FAM) instead of
the state's own (SREQ_R) and differed
from the bank on n_bad by exactly 1,
every continuous field at diff 0.0 —
scale_bad's per-knot classification
is engine-configuration-dependent
(I-1055-1's lesson, anticipated in
the registration and missed in the
first run's code). The control was
re-run with the engine configured
exactly as p1054_final.py line 81
configures it; all fields then
reproduced at diff 0.0. The aborted
run's mirrored spend (555 screens)
stands in the append-only file.

I-1057-2 (driver slip, owned): stage
A's first run died after the levels
mirror (55 screens) on a broadcasting
error — the per-point floored_ratio
applied to the 25-node arrays. Fixed
by computing the node ratios with
sector_read_B2's own located formula
(|E| / max(sc, 1e-4 (1 + scale)) per
node, verbatim); the re-run's record
is the deciding one. The duplicated
'stageA_levels' mirror line in the
spend file is the crashed run's; both
lines are real counter charges and
stand.

## Spend

Append-only file total 4,325 / 20,000
screens (stage 0: 1,214; stage A:
3,111; stage B: 0). 0 audits, 0
refined. The cap guard (the copied
instrument's, reading this phase's
cumulative file) ran inside the eval
loops throughout and never fired.

## Deliverables

p1057_registration.md (with Amendment
A1), p1057_stage0.json,
p1057_levels.json (level provenance),
p1057_stageA.json (the exact re-reads
and the gate), p1057_verdict.md,
p1057_memo.md, p1057_spend.jsonl.
Work modules under phase1057/work/
(p1057_lib.py / p1057_exact.py — the
1055 instrument, copied and
diff-verified; p1057_stage0.py;
p1057_stageA.py). No banked state
(the gate failed); no LP record
(stage B did not run). No ledger
append (absolute).
