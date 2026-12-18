# Phase 1021 — THE SMOOTHED-TARGET FIELD PROGRAMME — memo

Charged at ledger entry 2087 (posed at entry
2082, its trigger met by 1019's D2). Pose, rows,
bounds and engine inherited verbatim from 1009
(A1–A10) through 1016; the one change of pose is
the doorway target (SS1). Physics imported
through the same code path as 1009's and 1016's
banked reads (p1021_lib → p1009_lib → p1002_lib →
p994). Incidents are on the face (§7). No ledger
append was made.

## 1. Entry controls — PASS, exact

(a) 1016's stage-0 state, from 1009's banked
47-knot field record through this phase's own
lib: the 42-knot extended-form audit flags 0
knots, every field at diff 0.0 against 1009's
stage-3 record; the off-knot family (OFF_ACC ×
46 intervals = 230 samples) reads 45 bad with
the bad set identical, max margin diff 0.0,
worst −237255.60036712268 at r = 4.2996795116125;
that point's mp margins reproduce 1009's at diff
0.0; the import chain is clean (that_mp962 /
that_mp980 never imported); the carrying
headline at the start is in band (ratios
1.00000005 / 1.00000200 / 0.99999998 at knots
6 / 8 / 33; margins 3.078 / 0.987 / 2.798).
(b) 1016's fork start records at window (6,7),
member target: tier-1 merit 98615210124540.36,
tier-2 merit 98615210128684.95 — the tier-2
value equals 1016's recorded joint end merit
(98615210128684.95; no step was ever accepted
under the spiked target, so end = start) at rel
diff 0.0.
(c) The fork's smoothed diagnostic, replayed:
with ONLY knot 7 smoothed (1016 SS3(d)'s exact
configuration), the joint engine's printed
trajectories reproduce phase1016's stage-3 log
value-for-value at printed precision — tier 1:
35019.7 → 30827.4 → 27172.8 → 26692.3 →
26175.8 → 25971.5; tier 2: 66347.5 → 64496.5 →
stall. (The log prints the merit after each
step attempt, so 35019.7 is the post-it0 value;
the true tier-1 start merit under the
diagnostic configuration, never printed by
1016, is 99926.24 — recorded in
p1021_stage0.json. See I-1021-1.)
(d) Knot 7's smoothed target under SS1's rule
equals 1016's banked value exactly:
sqrt(6.541074140495255 × 6.051692417840266) =
6.291626878682982.

## 2. The smoothed target (SS1), on the face

The member's doorway target has three load knots
(6: 6.541074140495255; 8: 6.051692417840266; 33:
5.08353986569174) and dust caps (~5.6e-07 …
1.9e-06) everywhere else. The smoothed target
replaces the target at exactly the free dust
knots of the programme windows {5, 7, 31, 32,
34} by the geometric-mean envelope T(r) (the
log-linear interpolant of the load knots,
constant outside [r_6, r_33]); those knots
become equality knots:

  knot   r              member scale_req   smoothed T(r_k)
  5      4.2781185899   5.60183890198663e-07   6.541074140495255
  7      4.29579625945  5.83739102676769e-07   6.291626878682982
  31     4.6656185899   1.26588880824936e-06   5.140719459002793
  32     4.6781185899   1.29615398496432e-06   5.1120497169117955
  34     4.69579625945  1.33986298500564e-06   5.08353986569174

All other knots keep the member target verbatim.
PROVENANCE: this is a REDESIGN target, not the
member's own SET — a field completing it sources
load-envelope-scale SET (~5.08–6.54) at knots
5 / 7 / 31 / 32 / 34 where 982's member sources
dust (~1e-6). No read below is a property of
982's member; the member enters only through
the warm start, the unchanged knots' targets,
and the SS0 carrying gate (which is posed
against the member target throughout).

## 3. Window (6,7) — full chain, genuine stall, nothing banked

Start verify (smoothed target): bad 8, eom_bad
7, scale_bad, worst margin −183518.16963158507
at 4.293207424675; scale ratios {5: 0.000,
6: 1.000, 7: 0.0092}. (One more bad point than
1016's spiked start: knot 5's new equality
clause.) The chain (66,141 screens): the joint
descends (tier 1 to merit 36175.8, tier 2 to
67287.6) and its endpoint improves the worst
margin to −369.58 — at knot 6's ratio 0.533 and
bad 9; the GN companion (t1 stall at it1; t2
best worst −1746.89 at knot 6 ratio 0.374);
single-6 (worst ~−387 at knot 6 traded further);
single-7 was budget-skipped (I-1021-3).
Continuation chains were merit-eligible but
budget-stopped. Chosen candidate: the start —
EVERY improved candidate fails the SS0 carrying
gate (knot 6's ratio outside |ratio − 1| ≤
2e-3), so nothing banks.

The obstruction, in three named parts:
(a) KNOT 5's FROZEN EQUALITY. A knot's sourced
scale is a function of its own jet vector alone
(the Hermite interpolant's jets at a knot are
the knot's jets). Knot 5 is a frozen endpoint
of this window, so its smoothed equality
(ratio pinned at 0.000) is unsatisfiable inside
(6,7) at any step the engines can take; only
window (5,6), which frees knot 5, can serve it.
Per-window cleanliness under the smoothed
target is therefore order-dependent in
principle; SS3's F1 test is on the assembled
state, where this part dissolves — but it caps
what (6,7) alone can ever show.
(b) THE LOAD-TRADE. Every step in every engine
that improves the window's EOM/margin clauses
does so by unloading knot 6 (ratios 0.533 /
0.701 / 0.374 / 0.32 across the candidates):
the interval samples' on-shell conditions are
met by spending the load knot's own jets, and
the carrying gate — the clause that exists to
refuse exactly this — rejects all of them.
(c) THE σ FLOOR IN THIS WINDOW. The A9-form
linear read (SS4(c); p1021_lin_6_7.json), free
jets = knots 6,7, neighbours 5 and 8 frozen:
φ floor 1.39e-07 absolute (from 373,951), ψ
floor ~1e-24, σ FLOOR 6.170 ABSOLUTE (from
2,990.87; rank 6 of 9 rows). The applied lstsq
step confirms the joint infeasibility at
linear order: φ → 2.5e-07 and ψ → ~0, but σ
only → 84.0 (the clipped step; the linear floor
is 6.170), knot 6 → 0.320 of target, knot 7 →
0.014 of its envelope target, worst margin
−1152.35, carrying gate failed. Given the
frozen neighbours, {EOM at the bar} ∪ {scales
at target} is infeasible at linear order in
this window, and σ is the sector that carries
the infeasibility.

## 4. Window (5,6) — full chain, genuine stall; THE SUB-QUESTION

Start verify: bad 4, eom_bad 3, scale_bad,
worst margin −25136.38192779118 at
4.2843685899; ratios {4: 0.000 (dust cap,
satisfied), 5: 0.000 (the envelope equality,
unserved), 6: 1.000}. The chain (49,293
screens): joint tier 1 accepts one step and
stalls (merit 35783.3, clauses unmoved — the
1016 anatomy at this window, reproduced under
the smoothed target); tier 2 descends to 43667
with its endpoint at worst −140.48 but bad 8 /
eom_bad 8 and knot 6 at 0.373; GN t1 stalls at
it1 (end worst −1685.69, knot 6 at 0.644); GN
t2 descends the merit to 39826.8 with its end
at worst −215.76, knot 6 at 0.738, knot 5 at
0.053; single-5 stalls (its t2 crawls the worst
margin −536.7 → −388.2 without moving any
clause); single-6 was budget-skipped
(I-1021-3). Chosen candidate: the start.
Nothing banks — again every improved candidate
fails the carrying gate.

THE (5,6) SUB-QUESTION, ANSWERED. 1016 left
the σ-EOM-vs-carrying tension at (5,6)
unresolved against the spiked target. Against
the smoothed target: (5,6) DOES NOT UNLOCK, and
the tension is resolved — it is not a target
effect. The A9-form linear read at the stall
(p1021_lin_5_6.json; free jets = knots 5,6,
neighbours 4 and 7 frozen) gives per-sector
floors for the ABSOLUTE EOM residuals:
φ 1.7155855402961606e-08 (from 57,139.73),
ψ ~2e-25, σ 0.12499581439173113 (from 203.89;
rank 6 of 9 rows). The σ floor REPRODUCES
1009's A9 measurement at this window (0.125
absolute) to four digits — as it must, since
the EOM rows carry no target: the σ system in
the fat-pair window is rank-deficient by one
combination with a hard floor, a property of
the window and its frozen neighbours, not of
what the window is asked to source. And the
applied lstsq step shows the floor and the
scales cannot be held together: at the
EOM-floor point, knot 6 sources 0.327 of the
member target and knot 5 sources 1.7e-4 of the
envelope target (worst margin −359.11, carrying
gate failed). The binding object at (5,6) is
therefore the JOINT infeasibility at linear
order of {σ-EOM at the ratio bar — a ratio of
~3e-4 against sc_σ ~ 4e2 IF the load scale
holds} ∪ {knot 5 at the envelope scale} ∪
{knot 6 at the member scale}, given the frozen
neighbours. Smoothing changed the ask at (5,6)
(knot 5 must now carry 6.541, not merely stay
under a dust cap) without touching the binding
geometry; every engine trajectory that
descends the joint merit pays for EOM with
scale, exactly as under the spiked target.
CONTRAST WITH (6,7) IN 1016, on the record:
there the smoothed swap DID unlock the
iteration, because there the obstruction was
the dust-cap hinge itself. The fork's two
windows have different diseases — (6,7)'s was
the target's spike; (5,6)'s is the window's
EOM-vs-scale geometry — and this phase's
measurements, not conjecture, separate them.
NAMED REOPENING for both windows' σ floors:
the floors are computed GIVEN FROZEN NEIGHBOURS
(knots 4 and 7 at (5,6); 5 and 8 at (6,7)). A
widened window that frees the neighbours
((5,6,7) or (4,5,6)) is the only registered
direction that can move a rank deficiency of
this form; it is priced in §8 as a successor,
not run here.

## 5. The un-run windows — start verifies on record

Windows (7,8), (31,32), (32,33), (33,34) were
NOT RUN: after stage 0 (45,529 screens,
§7/I-1021-2) the two senior windows consumed
66,141 + 49,293 screens, and a further full
chain (~50–66k at measured prices) could not
be started inside the remaining budget without
crowding out the SS4(c) reads and the
acceptance. The Gauss-Seidel sweep was not
run: nothing banked in any window, so there is
no improved state for a sweep to compose.
Their smoothed-target start verifies on the
entry state (stage-2 record) stand as the
baseline for the priced remainder:
(7,8): bad 7, eom_bad 7, scale_bad (knot 7 at
0.0092), worst −183973.62616022385.
(31,32): bad 5, eom_bad 4, scale_bad (knot 32
at 0.0236), worst −6140.903297447564.
(32,33): bad 8, eom_bad 7, scale_bad, worst
−15883.654535566307.
(33,34): bad 8, eom_bad 8, scale_bad, worst
−96329.33042951353.

## 6. Final acceptance (SS3) on the final state

The final state is the entry state (nothing
banked), so the acceptance reads are the
stage-0 reads re-taken in SS3's form
(p1021_acceptance.json):
(i) programme windows clean — FAIL (none of
the six verifies clean on the final state;
§3–§5).
(ii) audit at the 42 extended radii — PASS:
0 flagged; knot EOM maxima per sector
φ 7.6936273870723e-08, ψ 2.966835761461807e-05,
σ 3.3429276380284105e-05 (all ≤ 1e-3
unfloored).
(iii) off-knot family — FAIL: 45 of 230
samples f64-flagged, ALL 45 mp-decided-bad
(45 refined), worst −237255.60036712262 at
4.2996795116125 (SEC margin, mp). Off-knot
floored EOM maxima per sector: φ 1.0, ψ
2.8e-10, σ 0.8607 — the failures are the
interval-5…9 / 31…34 overshoot samples of
1009's record, unchanged.
(iv) EOM clauses: knots PASS (ii); off-knot
FAIL with (iii).
(v) minimum non-vacuum margin
−237255.60036712268 against F = 1e-08 — the
floor is not met (the state is the un-joined
warm start between knots, as banked by 1009).
(vi) carrying headline — PASS (ratios
1.00000005 / 1.00000200 / 0.99999998; margins
3.078 / 0.987 / 2.798).
(vii) the redesign record: at the final state
the smoothed knots source ratios {5: 0.0,
7: 0.0092, 31: 0.0, 32: 0.0236, 34: 0.0238} of
their SS1 targets — the warm start's answer to
the envelope, on the face: it sources ~nothing
there, and this phase moved none of it.
ACCEPTANCE: NOT PASSED. No joined-field record
is delivered.

## 7. Incidents

- I-1021-1. Stage-0 control (c) was first
  posed as a start-merit comparison against
  the stage-3 log's 35019.7. The log prints
  the merit AFTER each step attempt, so
  35019.7 is the post-it0 value; the control
  as posed compared it against the true start
  merit (99926.24) and failed. Corrected to
  the full trajectory replay (§1(c)), which
  matched exactly. A control-posing error of
  this phase's coordinator, not a machinery
  discrepancy: controls (a), (b) and (d)
  passed at diff 0.0 throughout.
- I-1021-2. The first stage-0 re-run (with the
  corrected control) was killed by the
  coordinator's own 280 s timeout during the
  replay; the replay was split off as stage0b
  and completed. All spend stayed on the
  append-only file: stage 0 totals 45,529
  screens, of which ~26,000 is the duplicated
  replay — the disclosed price of I-1021-1/2,
  and the reason the un-run windows of §5
  could not also be served.
- I-1021-3. The A1 soft budgets truncated the
  singles order in both run windows: the
  budget check fires between singles, the
  first single consumed the remainder, and
  single-7 at (6,7) / single-6 at (5,6) never
  ran. (At (6,7) the skipped single was the
  gate-safe one — it cannot touch knot 6's
  jets. Its absence is a gap in the (6,7)
  stall discipline, recorded as such; the
  window's F2-grade anatomy rests on §3(a)–(c),
  which do not depend on it.) Successors
  should order the gate-safe single first or
  exempt the singles from the soft budget.
- No cap overrun: the SS6 guard (the spend
  mirror enforcing the cumulative caps inside
  the iteration loop) never fired; the final
  spend is inside every cap (§8).

## 8. Spend and the priced remainder

Spend (append-only file p1021_spend.jsonl,
mirrored after every stage and every engine
iteration): audits 1 / 200; screens 170,389 /
200,000; refined 47 / 25,000. By stage: entry
controls 45,529 screens + 2 refined (§7);
window (6,7) 66,141; window (5,6) 49,293; the
two SS4(c) linear reads 4,310 (2,155 each);
re-verification mirrors ~1,558; the final
acceptance 3,558 screens + 45 refined + 1
audit.

Remainder, priced from this phase's measured
costs (a two-knot chain-0 attempt: 49–66k
screens; a linear read: ~2.2k):
- window (7,8), full chain: ~55,000 screens;
- cluster B, full chains: (31,32) ~45,000,
  (32,33) ~50,000, (33,34) ~55,000;
- the two skipped singles (I-1021-3) and
  continuation chains at (6,7) / (5,6):
  ~30,000;
- Gauss-Seidel sweeps (only if a window
  banks): ~15,000;
- final acceptance: ~4,000 screens + ~50
  refined + 1 audit.
Total to finish the programme as registered:
~250,000 screens under a fresh cap (200 audits
/ 260,000 screens / 25,000 refined), with the
senior windows' anatomies (§3–§4) already
banked — a successor need not re-derive them,
and if (7,8) or a cluster-B window banks, the
sweep and the (6,7) re-run (with knot 5 served)
become live in that order.
THE WIDENED-WINDOW REOPENING (successor, not
part of the remainder above): three-knot
windows freeing the frozen neighbours —
(5,6,7) first, then (4,5,6) — at 33-column
Jacobian prices, ~75,000–100,000 screens per
window. It is the only direction that
addresses the measured σ rank deficiency
(§4), and it decides whether the fat-pair
obstruction is a window-width artefact or a
property of the doorway pose itself.

## 9. Verdict

**F3 — INCOMPLETE**, with the F2 anatomy
measured in full for the two windows that
ran: the smoothed-target completion stalls
at (6,7) and at (5,6) under the full SS2
chain, with the obstructions named (the
frozen-knot equality and the load-trade at
(6,7); the target-independent σ floor and
the EOM-vs-scale joint infeasibility at
(5,6) — the (5,6) sub-question answered:
the tension is in the window's geometry,
not in the target). Windows (7,8) and
cluster B did not run and are priced in §8.
No completed field record is delivered; the
banked state is unchanged from 1009's
record.
