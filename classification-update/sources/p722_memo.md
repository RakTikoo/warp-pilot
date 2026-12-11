# PHASE 722 — THE WINDOW-FIRST CAMPAIGN

GOALS: (1) a working FTL drive; (2) a functional
wormhole; (3) the best subluminal record — all
without exotic matter (the total stress satisfies
NEC/WEC/DEC/SEC pointwise).

DESK: NO DATA CONTACT.

## VERDICT

**F3 — DOES NOT CARRY AT THE LINEAGE GATE.**

This is the corrected re-run 716's J-716-4 called
for. The window dials were genuinely exercised —
in Stage W by construction (every dial sampled at
non-seed values in the first round) and in Stage F
by a window-first full-vector polish under
refined-form cross-checks — and the
derivative-matched family's slow member still
cannot be made defended. What the window freedom
bought is real and measured: narrowing the entry
blend (a: 8.0 → 8.5, s_lo: 9.0 → 8.875) cleared
the window's foot at r = 8.0 COMPLETELY (26 bad
directions → 0) and cut the seed's 114 bad points
to 88. The remaining 88 sit at the exit side —
the shelf's outer corner (r = 10.25, 13) and the
repayment radii (10.75, 11.25, 12.25; 25 each) —
and neither the window-only polish nor the
window-first full polish cleared a single one of
them. Under the registration's kill criteria no
β ≥ 1 read was taken: Arms E1 and E2 did not
fire. Per the charge and entry 1726's terms,
**THE SHOULDER CLOSES** — this verdict was
returned with the window dials genuinely
exercised (the movement evidence is banked in
SS2/SS3), so the closure stands without further
appeal.

Registration: `phase722/work/p722_registration.md`,
filed before any deciding read. All arithmetic
float64. No ledger append (the parent enters
verdicts).

## SS1 — ENTRY CONTROLS (ALL PASS)

- EC-722-1 PASS at diff 0.0 on every compared
  field, in all three parts: (i) the seed screen
  reproduces 716's banked record exactly (Tier M
  +1.983661020217134e-07, tier_M_asis
  +2.608630160420141e-07, set worst
  +2.608630160420141e-07, dense worst
  +1.983661020217134e-07; 114 bad points at each
  spacing at {8.0: 26, 10.25: 13, 10.75: 25,
  11.25: 25, 12.25: 25}; the seed's shape checks
  pass integrity with 716's figures); (ii) the
  seed's β = 1 win reproduces at diff 0.0 (Tier M
  −5.701033168801524e-04; B699 and Bch flank SEC
  minima +8.871708511980384e-05, argmin exactly
  9.0; dense worst −1.474785788651152e-03, DEC at
  r = 11.8056185899; R = −0.3652752971268514);
  (iii) the builder extension reproduces 716's
  per-β min |eig| at diff 0.0 (0.44417321762370066
  at β = 1).
- EC-722-2 PASS — THE STEERING INSTRUMENT: the
  715 seed quoted on both forms, the divergence
  banked and matching 716's record at diff 0.0:
  the SCREEN form prices the seed's dense worst
  at −7.0644336841986185e-06 (score
  −0.0002020859819034213) where the REFINED form
  reads +1.983661020217134e-07 — a gap of
  7.262799786220332e-06 in the dense worst alone.
  Every stage below steered on the refined form;
  the screen form was used only inside Stage F's
  Powell, under E-722-4's cross-check.

## SS2 — STAGE W: THE WINDOW-ONLY POLISH
(STUCK, 3 rounds, 29 refined evaluations)

Host frozen at 668's y; the polish set exactly
(a, b, s_lo, s_hi, L*); compass search on the
refined deciding quote (E-722-1's scalarisation).

Round trail (incumbent after each round):

| round | incumbent (a, s_lo) | score | bad (both spacings) |
|---|---|---|---|
| seed | (8.0, 9.0) | −1.948232e-04 | 114 = {8.0: 26, 10.25: 13, 10.75: 25, 11.25: 25, 12.25: 25} |
| 1 | (8.25, 8.875) | −1.686231e-04 | 88 = {10.25: 13, 10.75: 25, 11.25: 25, 12.25: 25} |
| 2 | (8.5, 8.875) | −1.615488e-04 | 88, identical set |
| 3 | (8.5, 8.875) | −1.566700e-04 | 88, identical set |

MOVEMENT EVIDENCE (the charge's requirement):
round 1's evaluated dial ranges — a ∈ [7.75,
8.25], b ∈ [12.0, 12.5], s_lo ∈ [8.875, 9.125],
s_hi ∈ [10.125, 10.375], L* ∈ [0.955135,
0.965135] — every dial sampled at non-seed values
in the first round; rounds 2–3 ranges banked in
p722_stagew_rounds.jsonl. The winning direction
was the entry side: a → 8.5 with s_lo → 8.875
narrows the entry blend from 1.0 to 0.375, and
the foot's 26 bad directions cleared in round 1
and never returned. Rounds 2–3 improved the
score only through the dense Type-I fraction
(f_dense 0.8963 → 0.9136); the SET bad-radii set
never moved again, and the registered stuck
rule fired at round 3. The Stage W incumbent —
(a, b, s_lo, s_hi, L*) = (8.5, 12.25, 8.875,
10.25, 0.960135271206312), Tier M
+1.983661020217134e-07 (unchanged; the host's own
far-tail DEC at r = 27.1356185899), f_set
0.9294871794871795, all SET margins positive —
is the campaign's best point and Stage F's start
(J-722-3).

## SS3 — STAGE F: THE WINDOW-FIRST FULL POLISH
(STUCK, 3 rounds, 6,606 screens, 19 cross-checks)

The full R^35 vector, Powell under the screen
objective with the direction set ordered window
first, in 250-evaluation chunks, fresh Powell
per chunk from the refined-accepted start
(Stage W's incumbent), every chunk's banked best
cross-checked on the refined form (E-722-4).

- Rounds: 1,922 / 1,969 / 1,916 screen
  evaluations; window-moving evaluations 1,900 /
  1,949 / 1,896 (the charge's > 0 requirement met
  by three orders of magnitude; no zero-movement
  incident). Evaluated window ranges per round
  (identical across rounds, banked per round):
  a ∈ [6.882, 9.5], b ∈ [9.2769, 13.25], s_lo ∈
  [7.257, 9.875], s_hi ∈ [8.632, 11.25], L* ∈
  [−0.6579, 1.9601] — the window was swept
  broadly, alongside the full host vector.
- Cross-checks: 19 chunk bests quoted on the
  refined form; ALL 19 REJECTED — every
  screen-improving step worsened the refined
  Tier M beyond the 1e-9 band. The rejected
  refined Tier M values cluster at
  1.4090312552542412e-07 … 1.863449310511802e-07
  against the accepted +1.983661020217134e-07:
  Powell's screen optimum from this start is a
  consistently refined-worse point (the EC-722-2
  divergence acting at campaign scale). The
  refined-accepted vector therefore never moved
  from Stage W's incumbent, and all three rounds
  ended with the identical anatomy signature
  (Type-I fractions 0.9294871794871795 at both
  spacings; bad set {10.25: 13, 10.75: 25,
  11.25: 25, 12.25: 25} at both spacings). The
  stuck rule fired at round 3.
- Scope note (flagged): the cross-check
  discipline as registered judges a chunk by
  refined Tier M; the rejected candidates' full
  Type-I anatomies were not banked (only their
  refined Tier M and defended flag, in
  p722_stagef_crosschecks.jsonl). Whether any
  rejected candidate traded Tier M for fewer bad
  points is therefore unmeasured by this phase;
  the gate standard (E-722-3) is Tier M-led, and
  no rejected candidate was defended.

## SS4 — THE ANATOMY: THE EXIT JOINS DO NOT
CLEAR; THE ENTRY JOIN DOES

- **r = 8.0 (the window's foot, where flatness
  is entered):** CLEARED by window movement —
  the one join in the shoulder's whole record
  (707, 709, 711–716) that any polish has ever
  cleared. The mechanism is on the record: the
  entry blend narrowed (1.0 → 0.375) by moving
  BOTH its edges (a up, s_lo down). This is the
  window dials' measured worth, and it is the
  direct refutation of any reading of 716 in
  which the joins were uniformly immovable.
- **r = 10.25 (the shelf's outer corner, where
  flatness is left):** 13 bad directions at both
  spacings at the seed, at Stage W's incumbent,
  and at every Stage F round end. No sampled
  window value and no cross-checked full-vector
  step moved it.
- **r = 10.75, 11.25, 12.25 (the repayment
  radii):** 25 of 26 directions bad at each, at
  both spacings, unchanged from the seed through
  both stages — as in 716, the polish never moved
  a single one; unlike 716, this is now measured
  WITH the window dials exercised (blend spans,
  shelf edges and L* all swept, SS2/SS3).
- The shelf interior (9.0, 9.25, 9.75) carries no
  bad point at any point of either stage, as in
  715/716. Exact flatness carries the flank win
  (EC-722-1(ii)); the win's carrier is not the
  failure. The failure is the exit joins, and
  only the exit joins.

## SS5 — ARMS E1 AND E2: NOT FIRED

The registration's kill criteria (684's EC-S3
form, carried): the gate's failure stops the
execution before any β ≥ 1 read. The β = 1 edge,
the tilt read, the gate path at the edge, the
three named sites, the six-rung ladder, the
scaling read and the T1/T2/T3 classification
were not executed. The β = 1 facts on this
phase's record are the seed's, from EC-722-1(ii):
the flank win stands at the seed pose
(+8.871708511980384e-05 at r = 9.0, both bands),
with β = 1 Tier M −5.701033168801524e-04 (DEC at
r = 16.8) and the repayment span's dense DEC at
−1.474785788651152e-03 (r = 11.8056185899).

## SS6 — CLOSURE

Per the charge (entry 1726's terms): **THE
SHOULDER CLOSES** — and, unlike 716's closure,
this one is not subject to a J-716-4-style
reservation: the campaign form that samples the
window has now run, in both its registered
stages, and the window question J-716-4 left
open is ANSWERED (SS2/SS4): the window dials
clear the entry join and do not clear the exit
joins. Reopening conditions (the charge's,
carried verbatim): host re-selection — priced
and closed at screen scope by 717 — or a shelf
effect achieved without entering/leaving a
plateau. Neither is charged here. What survives
the closure on the record: 706/715's flank win
as a measured property of the exactly-flat
shelf; 712's clean gradient regime for the
single UP step; the entry-join clearance as a
measured property of the narrowed entry blend;
and this campaign's anatomy of the exit joins
under a genuinely-exercised window.

## SS7 — INCIDENTS AND ITEMS FOR PARENT
RATIFICATION

- E-722-1 … E-722-6 and J-722-1, J-722-2 stand
  as filed in work/p722_registration.md and were
  applied as registered (the refined-form
  objective and its scalarisation; the compass
  search; the both-forms gate standard; the
  chunked-Powell cross-check discipline with the
  1e-9 band; the 1,800-evaluation round proxy;
  the 12,000 Stage F screen cap).
- J-722-3 (Stage F's start, flagged): Stage F
  started from Stage W's incumbent window (host
  still the seed's y) — the campaign's best
  refined-quoted point — rather than from the
  seed. Grounds: the registration fixes the
  cross-check discipline from "the current
  refined-accepted start" without pinning the
  initial start to the seed, and discarding
  Stage W's measured gain (114 → 88) would have
  re-run the campaign from a strictly worse
  point. The seed's figures remain the entry
  block's reference throughout.
- I-722-1 (silent death, relaunched from banks):
  the first Stage F driver died mid-round-1 with
  no traceback (355 screen rows and 1 cross-check
  banked); relaunched the same way; no
  evaluations lost.
- I-722-2 (repeated process sweeps; the repair):
  the environment killed the Stage F driver, its
  supervisor and this phase's watcher processes
  repeatedly (roughly every 1.5–3.5 h, regardless
  of detachment). Repair, applied mid-phase and
  flagged: (i) a round's bases (start vector,
  screen count, bank offset) persist in the
  state file, so a death mid-round resumes the
  SAME round instead of restarting its count
  (without this, no 1,800-evaluation round could
  ever complete); (ii) a supervisor script
  (work/p722_stagef_supervise.sh) respawning the
  driver until its outcome file exists. All
  banked evaluations were preserved across every
  death; downtime is counted in the phase wall.
- I-722-3 (signature-comparison bug, repaired;
  the stuck rule's firing): the driver's stuck
  check compared round signatures with Python
  equality; signatures restored from the JSON
  state carry lists where live signatures carry
  tuples, so three genuinely identical round
  signatures compared unequal and the driver
  started a fourth round. Detected from the
  banked state (sig_hist held three identical
  signatures while round 4 was in progress);
  the driver was stopped (10 round-4 screen
  evaluations banked and preserved), the
  comparison was made canonical, a pre-round
  check was added so a restart cannot defer the
  rule by a round, and on relaunch the driver
  fired STUCK on the banked record and banked
  the gate failure. The repair implements the
  registered rule as written; no deciding read
  was affected (the accepted vector and its
  anatomy never changed).

## SS8 — BUDGET

Refined evaluations 50 of 4,000 (entry full_read
1; Stage W 29; Stage F cross-checks 19; the
first Stage F launch's seed quote 1). Screens
6,607 of 25,000 (EC-722-2's seed screen 1; Stage
F 6,606, including the 10 preserved round-4
evaluations of I-722-3). Full audits 1 of 200
(EC-722-1(ii)'s 706-form read). Phase wall
~37.6 h against the 96 h fence (first launch
2026-12-08T23:09:34Z; verdict assembled
2026-12-10T12:43:19Z — the wall is dominated by
the I-722-2 process sweeps and relaunches, not
by computation). VM only; float64. All reads
banked under phase722/results/; failed runs
preserved. No running phase was disturbed
(read-only contact with stored records of
668/706/707/711/712/713/714/715/716 only).

## THREE GOALS

1. Working FTL drive: NOT ADVANCED to a defended
   object. The derivative-matched shelf — the
   one form whose seed carried the β = 1 flank
   win with every margin positive — cannot be
   made defended at slow speed even with its
   window dials genuinely exercised: its exit
   joins fail Type-I completeness under both
   registered campaign stages. The shoulder
   closes under entry 1726's terms, this time
   without reservation (SS6). The FTL line's
   remaining named routes are the return-line
   compositions and the composed candidate,
   neither charged here.
2. Functional wormhole: NO BEARING. No throat
   data was read or touched.
3. Best subluminal record: UNTOUCHED. Neither
   stage's best is a defended object (both fail
   Type-I completeness at β = 0.1363); the
   defended standings stand (Gate-67's object;
   fastest verified moving configuration
   β = 0.166115625; the paused record
   0.194921875c).

Boundary: no theorem is bypassed, disproved, or
dodged. The measured results are that exact
flatness carries the shoulder's flank effect
(715, re-confirmed at EC-722-1(ii)), that the
flat span's interior is Type-I clean throughout,
that the window dials — exercised here for the
first time — clear the entry join completely
and do not clear the exit joins, and that the
screen objective's optima are refined-worse at
campaign scale (19 of 19 cross-checks rejected),
which is why no screen-steered step was ever
accepted onto the refined record.

DESK: NO DATA CONTACT.
