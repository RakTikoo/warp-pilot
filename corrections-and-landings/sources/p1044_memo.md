# Phase 1044 — THE INTERIOR LEVEL: MEMO

Charge: ledger entry 2113 (1043's J3), a
STAGE-0 KILL-TEST under the Intake-62
discipline, staged (stage B only on the gate's
pass). Registration: results/
p1044_registration.md (+ Amendments A1/A2).
Machinery: 1043's window form copied with phase
paths and the 30,000 cap (work/p1044_lib.py,
p1044_engine.py, p1044_windows.py); 1043's
AMENDED (A1) stage-A machinery verbatim with
the driver removed (work/p1044_joint.py —
I-1043-2's defective corrector is not present);
the level-start construction
(work/p1044_construct.py); 1041's margin-first
LP via 1043's adaptation (work/p1044_kill.py —
never run, gate failed).

## Stage 0 — entry controls (1,391 screens)

(a) The sourced window verify through this
phase's engine at 1042's re-posed targets:
field-for-field (bad 18, eom_bad 15, scale_bad
FALSE, worst margin -327,571.5181075166 at
r = 4.698385094224999, max EOM ratio
1.0000000000000002, ratios {29: 0, 30: 0,
31: 1.0, 32: 1.0, 33: 1.0003656505538405,
34: 1.0, 35: 0}). (b) The frontier endpoints
by true sweeps: the sourced start at extent
0.0, floor 0.9984370532763289; the banked
p1043_frontier_r4.npz state at extent
0.07749218414575552, floor 0.9968493745693189,
knot-31 ratio 0.9998241222446826, scale_bad
FALSE — all digit-exact. (c) The amended
round-1 primary pattern search from the
sourced start reproduces the exact-numerator
model floor 0.00802157849689973 exactly.
(d) Knot 31's gradient record at the sourced
point: max component error 0.0 against
(-0.512075917887452, -0.00025331936104322494,
0.0807817451938438, -0.002248859543030335,
-0.00033401872009027517); bound status z[5] LO,
z[6] interior, z[7] HI, z[8] LO, z[9]
interior; max repayable 0.0010490190767790163
vs 1043's recorded 0.0010490129497246297
(diff 6.1e-9, inside the registered 1e-6
tolerance — an FD-path rounding difference at
the 1e-9 scale, noted, not an incident).
ALL PASS.

## Stage A — the gate at interior levels

Per level: the start is constructed on knot
31's exact family (z[10] slaved, E_sigma = 0
identically) at the level, nearest the sourced
point in WIDTH-normalised coordinates; knots
32/34 at 1042's attained levels; the engine
configured with SREQ_REP_f ([31] := level).
The motion is 1043's amended form verbatim:
pattern search on the six sigma coordinates
against the exact numerators with round-frozen
denominators, the linear scale filter (tau =
1e-3 x level, x0.3 on corrector failure), the
bounded multi-component corrector on true
reads; deciding reads are true sweeps. All
three level starts read interval floor
0.9984370532763289 at extent 0 (only intervals
[30]/[31]'s numerators change with knot 31's
row, and not at the binding points) and worst
margin -327,571.5181075166, bad 18 — the LP
would have faced the same margin burden; the
gate died on the sigma rows before margins
were ever the question.

LEVEL 0.98 (level 3.047908020522645; 6,170
screens). Construction: ray + polish, 189
reads, distance 0.09466346303533338, scale
resid +5.05e-10, E_sigma floored ratio
1.87e-16 at the point. Repay capacity at the
start: 0.06457424648843241 (61.5x the corner's
0.001049); all five components interior;
gradient (-0.31421, 0.00660, 0.06911, -0.00228,
-0.00015) with room in every direction (the
start sits at w = (-0.5237, 0.7562, 2.5805,
-0.3998, 0.0500) — just off the corner, z[8]
still near its lower bound but no longer
blocked for a scale increase). Rounds (model floor / corrector
resid at 31 / true floor / extent): R1
0.00802158 / -2.65e-09 / 0.502293 / 0.4964; R2
0.452785 / -8.09e-10 / 0.501063 / 0.4977; R3
0.482664 / -3.73e-10 / 0.501005 / 0.4976; R4
0.492318 / -2.6e-11 / 0.500961 / 0.4976.
Corrector exact at all knots, all rounds
(32/34 resids <= 2.4e-9). The reference
advanced every round — the motion is genuinely
on the level set now — and the true floor
plateaus at 0.500961. Banked:
p1044_best_098.npz.

LEVEL 0.95 (level 2.9546047137719516; 6,597
screens). Construction: 248 reads, distance
0.292485049715286, resid +7.4e-11, E_sigma
ratio 5.59e-16. Repay 0.1770329635243435
(168.8x). Rounds: R1 0.00801824 / -1.24e-10 /
0.516642 / 0.5051; R2 0.355344 / -3.3e-12 /
0.504415 / 0.4980; R3 0.499952 / -1.67e-10 /
0.504460 / 0.4980 (no frontier entry — worse
than R2); R4 0.482034 / -1.62e-12 / 0.500204 /
0.4984. Plateau 0.500204. Banked:
p1044_best_095.npz.

LEVEL 0.90 (level 2.799099202520796). The
registered ray construction FAILED (1,197
screens): the ray from the sourced point along
the negative normalised gradient exits the box
at t = 1.28 (z[5] at its upper bound) with
ray-minimum scale 2.815224524429079 — above the
level; the straight ray is not a reaching path
at this depth (I-1044-1). Amendment A1
(registered before the amended run): ray +
projected-gradient descent. The descent
continued from the ray's end, crossed the
level (descent minimum 2.7921084806553145),
bisected the crossing, and the tangential
polish (11 steps) landed the start at distance
0.5846598583731936 (max-norm 0.5123), scale
resid -5.9e-11, E_sigma ratio 7.94e-16; 379
reads. Repay 0.6994126095220075 (666.7x);
gradient at the start (0.14317, 0.09383,
0.07552, -0.00217, 0.00453) — all components
interior, no blocked direction. Rounds (A2:
<= 3 rounds, guard 26,000; 6,917 screens): R1
model 0.189899 / +6.2e-12 / true 0.965831 /
extent 0.6561; R2 0.499502 / +1.7e-12 /
0.509813 / 0.4999; R3 0.499502 / +7.8e-11 /
0.500320 / 0.4967. Plateau 0.500320. Banked:
p1044_best_090.npz.

THE REPAY CURVE (the phase's first deliverable):
0.001049 (1.00x) -> 0.064574 (0.98x) ->
0.177033 (0.95x) -> 0.699413 (0.90x). The
corner anatomy's prediction — repay capacity
grows as the level drops — is confirmed at
every point, and the corrector's empirical
record matches it (1043: failure at every
round; 1044: exact at all 11 rounds). Knot
31's scale is not the obstruction at any
interior level.

## The diagnostic (2,660 screens; memo anatomy,
not a gate read)

At the banked 0.98 / 0.95 stall states:
(1) the per-point interval anatomy — the five
worst points at each stall all read ratio
0.4997-0.5010; against the start, their
numerators fell ~2-3 orders (top point
r = 4.684369: 8869.95 at the start; the stall
tops are r = 4.661093 / 4.658296 / 4.694196 /
4.686756 / 4.655635 with numerators 108.0 /
27.8 / 12.1 / 55.1 / -57.2 at 0.98 and -7.2 /
13.2 / -5.7 / -2.7 / -17.9 at 0.95) while their
live denominators fell in proportion (8883.84
-> 215.56 -> 14.40 at the respective top
points). (2) The unfiltered search — pattern
search from each stall state with the scale
filter removed and no corrector: model floor
0.49878119578629637, true 0.5002181851324224,
knot-31 scale ratio drifting only to 1.00253
(0.98); model 0.5002041249697915 = true
0.5002041248239516, scale drift ~1e-15 (0.95).
Releasing the scale row entirely buys nothing:
the ~0.500 plateau is a property of the six
sigma coordinates' reachable set from these
states, with denominators co-moving. The
binding points sit in intervals [30]-[33];
intervals [30] and [32] are bracketed by the
frozen knots 30 and 33 respectively — the
successor direction named in the verdict.

## Stage B — NOT RUN

The gate failed at all three levels; per the
staged charge the margin LP spent 0.
p1044_kill.py stands ready if a future start
ever passes this gate. 1037's margin trade
remains untested — stated plainly: the LP's
premise (a jointly sourced AND interval-clean
start) has now failed on four distinct
anatomies in this window (1041's degeneracy,
1042's interval joining, 1043's corner, 1044's
ratio plateau), each narrower than the last,
and the trade question is exactly as open as
it was, for want of the start.

## Incidents

- **I-1044-1 (the 0.90 ray):** the registered
  ray construction exits the jet box at
  t = 1.28 with ray-minimum scale
  2.815224524429079, above the 0.90 level
  2.799099202520796 — the straight ray cannot
  reach that level. The failed attempt's
  record stands in p1044_frontier.json /
  p1044_stageA.json (annotated as superseded).
  The repair was registered as Amendment A1
  before the amended run (projected-gradient
  descent continuation, same genus); Amendment
  A2 (the 0.90 round guard 20,000 -> 26,000,
  rounds capped at 3 on the plateau evidence)
  was registered with it. The gate definition,
  corrector, motion form and levels are
  unchanged by both amendments.
- **I-1044-2 (the merge crash):** the A1
  driver's final merge raised KeyError on
  'gate_pass' — the main driver writes that
  key into p1044_frontier.json only after its
  level loop, so the per-level dumps the A1
  driver loaded did not carry it. The crash
  came after every deciding read and bank of
  the 0.90 level (its record stood complete in
  p1044_frontier.json; p1044_best_090.npz was
  banked). The repair was bookkeeping only:
  the A1 record appended to p1044_stageA.json,
  the superseded ray-failure entry annotated
  in both files, gate_pass set FALSE in both.
  No deciding read was affected or repeated.

## Spend

Stage 0: 1,391. Level 0.98: 6,170. Level 0.95:
6,597. Level 0.90 ray attempt (failed
construction): 1,197. Diagnostic: 2,660. Level
0.90 A1 run: 6,917. Stage B: 0. Total on the
append-only file 24,932 / 30,000 screens,
0 audits, 0 refined — inside the hard cap;
mirrors at sweep granularity, the guard
reading the cumulative file before the sweep
it guards, throughout (stage-B reserve
unspent, as the discipline intends).

## Deliverables

p1044_registration.md (+ Amendments A1/A2) ·
p1044_stage0.json · p1044_frontier.json ·
p1044_stageA.json · p1044_diag.json ·
p1044_best_098.npz · p1044_best_095.npz ·
p1044_best_090.npz · p1044_spend.jsonl ·
p1044_verdict.md · this memo. No ledger
append made.
