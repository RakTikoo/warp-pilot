# Phase 1016 — THE JOIN-NATIVE COMPLETION — memo

Charged at ledger entry 2079 (phase 1009's priced remainder). Pose,
rows, bounds and acceptance inherited verbatim from 1009 (its SS0/SS1
with amendments A1–A10); warm start = 1009's banked 47-knot field
record; engine = 1009's final joint iterated-lstsq with the A10
Gauss-Newton companion; the carrying scale rides in the acceptance as
a headline clause (registration SS2(v)), not only in the diagnostics.
Physics imported through the same code path as 1009's banked reads
(p1016_lib → p1009_lib → p1002_lib → p994). Incidents are on the face
(§6). No ledger append was made.

## 1. Entry controls — PASS, exact

From the banked field record, through this phase's own lib: the
42-knot extended-form audit flags 0 knots, every field at diff 0.0
against 1009's stage-3 record; the off-knot family (OFF_ACC × 46
intervals = 230 samples) reads 45 bad with the bad set identical to
1009's, max margin diff 0.0, worst −237255.60036712268 at
r = 4.2996795116125; that point's mp margins reproduce 1009's at diff
0.0; the import chain is clean (that_mp962/that_mp980 never
imported); the carrying headline at the start is in band (ratios
1.00000005 / 1.00000200 / 0.99999998 at knots 6, 8, 33; margins
3.078 / 0.987 / 2.798). Baseline window verifies at the warm start
reproduce 1009's A9 account window by window.

## 2. The completion programme — all six windows stall

Every window of the priced programme was run with the final engine,
warm-started from the banked record. Nothing banked: no candidate in
any window improved the clause rank of its start while passing the
carrying gate, so the completion state is the entry state throughout
(SS2(v) was never stressed — no accepted completion traded the load
away, because no completion was accepted at all).

- **(5,6)** (intervals 4–5; start bad 3, eom_bad 3, scale ok, worst
  −25136.38192779118 at 4.2843685899). The joint engine reproduces
  1009's trajectory digit for digit and runs it to its natural end:
  tier 1 accepts no step at any lambda; tier 2 descends the merit
  37623.9 → 31071.7 → 26346.3 → 21931.7 → 21489.6 → 21188.7 →
  21141.3 and stalls (no step accepted at iteration 6). Every clause
  count and the worst margin are unmoved at the stall. 1009's
  "still descending at the cap stop" is hereby resolved: the descent
  terminates at merit 21141.3. The (5,6) tension (σ-EOM vs the load
  knot's carrying scale) is UNRESOLVED by the joint iteration.
- **(6,7)** (intervals 5–6; start bad 7, eom_bad 7, scale_bad, worst
  −183518.16963158507). The window merit at the start is
  9.86152e+13 — a single row: knot 7's dust-cap hinge at ratio
  99307.191 (its inherited neighbour-averaged jets source 0.058
  against a cap of 1.2e-06). Neither the joint engine nor the GN
  companion accepts one step at any lambda in either tier. Single-6
  (tier 2) moves the worst margin to −1565.03 but at eom_bad 8 —
  rank-worse, not bankable. Single-7 accepts no step. STALL — the
  pre-registered fork fires here (§3).
- **(7,8)** (start bad 7, worst −183973.62616022385, knot 7's cap row
  again): stall under the base engines.
- **Cluster B** — (31,32) bad 4, worst −6140.903297447564, knot 32
  ratio 93207.753: stall. (32,33) bad 7, worst −15883.654535566307:
  stall. (33,34) bad 8, worst −96329.33042951353, knots 32/34 cap
  rows: stall. The second cluster is the same genus: an unsolved
  midpoint knot whose dust-cap row (ratio ~9e4) makes the window
  merit a one-row landscape in which the LM engines cannot move.

The Gauss-Seidel sweep was not run: it re-runs these same pairs over
a state nothing changed; it is priced in the remainder (§7) for the
day a window banks.

## 3. The fork at (6,7) — question (c) decided in part

The smoothed-target diagnostic (SS3(d), diagnostic only, never
banked) ran: knot 7's dust target replaced by the smoothed equality
target sqrt(6.541074140495255 × 6.051692417840266) = 6.291626878682982,
everything else — knots, rows, engine, start — identical. The change
is total. Tier 1 of the joint engine, which under the spiked target
accepts no step anywhere, descends at every step (merit 35019.7 →
25971.5 over six iterations); tier 2 descends to 64496.5; the GN
companion then drives the worst margin −183518.17 → −1216.18 (tier 1)
and on to −1454.88 with merit still descending (65948.7) when the
run was killed (§6). The window did NOT clean: bad count 7–8,
scale clause unmet throughout.

Reading, stated exactly: the controlled swap decides the first half
of question (c) — YES, the member's doorway target itself is the
obstruction to the join-native iteration at (6,7): the midpoint dust
caps (1.2e-06) sitting between the load spikes (6.54 / 6.05) put a
single row of size ~1e7 (merit ~1e14) over the window, and no
Levenberg-Marquardt step in either engine is acceptable in that
landscape. Smooth the midpoint target and the same engines move
freely and the worst margin improves 126×. The second half — whether
a smoothed doorway target COMPLETES — is undecided: the diagnostic
was still descending, not clean, when the cap stopped it (priced,
§7). At (5,6) the anatomy is the distinct 1009 tension, not the cap
row, and it stands unresolved (§2).

The remaining SS3 arms — relaxation (15,000 priced), multiple inits
(25,000), the refinement arm (25,000 lean / ~50,000 registered form)
— were NOT run: the screen cap was consumed and overrun in stage 3
(§6). Their non-run is the reason the verdict is F3 and not F2.

## 4. Re-acceptance of the final state

The final banked state is the entry state (nothing banked), so the
acceptance reads are stage 0's same-path reads, with the mp
adjudication of the 45 flagged samples taken from 1009's banked
stage-3 adjudication of this identical field record (cross-checked
at the worst point by stage 0's own mp read, diff 0.0). Clauses:
(i) knots clean — PASS (0 flagged of 42). (ii) off-knot at the floor
F = 1e-08 — FAIL: 45 of 230 samples bad, all 45 mp-decided-bad, worst
−237255.60036712262 at 4.2996795116125 (SEC margin, mp). (iv) EOM at
the knots ≤ 3.4e-5 — PASS (banked reads). (v) carrying headline —
PASS (ratios and margins as in §1). Acceptance: NOT PASSED, on
clause (ii) alone — the same single clause that was open at entry.

## 5. What this phase establishes

The join-native completion, run with 1009's final engine over every
priced window with the carrying scale as a headline constraint,
banks nothing: at the four windows touching an unsolved midpoint
knot the iteration cannot move at all (the dust-cap row), and at the
fat-pair window it descends to a stall with every clause unmoved.
The obstruction at the midpoint windows is measured to be the
doorway target's spike structure itself, by a controlled swap. The
joining wall (W18) therefore stands at the doorway in a sharper
form: the member's target asks for dust (scale ~1e-6) at radii
0.0052 from load spikes (scale ~6) — and it is that ask, not the
solver, that the iteration cannot serve. Whether relaxing the ask
(a smoothed doorway — a different member target, the question 1015
was charged from the field side) completes is the live successor
question, priced below.

## 6. Incidents

- **I-1016-1.** The first (5,6) attempt was killed by the
  coordinator at 50,121 cumulative metered screens: the joint engine
  had reproduced 1009's trajectory to its stall, and the GN companion
  was found re-tracing the same trajectory from the start point — a
  driver defect (the companion chained from the best-by-rank
  candidate, which was the start, instead of the trajectory
  endpoint). Fixed before all later windows (endpoint chaining); the
  killed run's measurements are banked in p1016_windows.json and its
  unmirrored tail is booked as a disclosed 4,500-screen estimate in
  the spend file. No state was banked by the killed run.
- **I-1016-2.** The screen cap was overrun. The cap guard existed
  (p1016_lib.cap_guard) but was wired only at stage ends, not into
  the per-iteration spend mirror, so stage 3's smoothed-target arm
  ran past 200,000 metered screens; the coordinator killed it at
  208,748 metered (212,048 booked including both disclosed tail
  estimates; overrun 12,048 booked, 6.0%). Consequences: the smoothed
  arm's structured record was not dumped (its trajectory is
  transcribed from the run log into p1016_fork.json), and the
  relaxation, inits and refinement arms were not run. Both are
  sequencing errors of this phase's coordinator, not properties of
  the physics.

## 7. Spend and the priced remainder

Spend (append-only file p1016_spend.jsonl, mirrored after every
stage): audits 1 / 200; screens 212,048 / 200,000 (overrun per
I-1016-2; 7,800 of the total is disclosed upper-leaning tail
estimates for the two killed runs); refined 1 / 25,000 (the 45 mp
adjudication reads stand in 1009's refined account, cross-checked
here). Stage costs, metered: entry controls + baselines 3,582;
window (5,6) ~46,500; window (6,7) 30,640; windows (7,8) + cluster B
71,602; stage 3 (smoothed arm) ~51,900.

Remainder, priced from measured per-iteration costs: the relaxation
arm at (6,7) ~15,000 screens; multiple inits (zero-taper + 1002
branch) ~25,000; the refinement arm ~25,000 (lean rung) to ~50,000
(registered two-interval form); continuation of the smoothed-target
run at (6,7) to a clean-or-stall verdict ~60,000; the Gauss-Seidel
sweep ~15,000 (only if a window banks). Total to finish this phase's
registered programme: ~140,000–165,000 screens under a fresh cap.
The successor question — a completion programme posed against a
smoothed doorway target from the start (all windows, sweeps,
acceptance) — is priced at ~150,000–250,000 screens and belongs to
the doorway-redesign line, not to this phase.

## 8. Verdict

**F3 — INCOMPLETE**, with the F2 anatomy measured: the join-native
completion is bounded at every priced window under the final engine
at this spend, and question (c) is decided in its first half (the
spiked doorway target is the obstruction to the iteration at (6,7),
by controlled swap) and open in its second (whether the smoothed
target completes). The full F2 discipline (relaxation arm, multiple
inits, refinement arm) did not run — cap, I-1016-2 — and is priced
in §7. No completed field record is delivered; the banked state is
unchanged from 1009's record.
