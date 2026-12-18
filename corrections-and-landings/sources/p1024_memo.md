# Phase 1024 — THE WIDENED WINDOWS — memo

Charged at ledger entry 2089 (phase 1021's named
reopening). Pose, rows, bounds, engine and
acceptance inherited verbatim from 1009 (A1–A10)
through 1016 and 1021; the target is 1021's SS1
smoothed target, UNCHANGED. σ's EOM is judged
under Amendment 1 (entry 2081). Physics imported
through the same code path as 1009's, 1016's and
1021's banked reads (p1024_lib → p1009_lib →
p1002_lib → p994; the engine and the A9 read are
1021's, copied with only phase paths, the window
set, the budgets and the singles order changed).
Incidents are on the face (§7). No ledger append
was made.

## 1. Entry controls — PASS, exact

(a) 1021's stage-0 state, from 1009's banked
47-knot field record through this phase's own
lib: the 42-knot extended-form audit flags 0
knots, every field at diff 0.0 against 1009's
stage-3 record; the off-knot family (OFF_ACC ×
46 intervals = 230 samples) reads 45 bad with
the bad set identical, max margin diff 0.0,
worst −237255.60036712268 at r = 4.2996795116125;
that point's mp margins reproduce 1009's at diff
0.0; the carrying headline at the start is in
band (ratios 1.00000005 / 1.00000200 /
0.99999998 at knots 6 / 8 / 33; margins 3.078 /
0.987 / 2.798); the SS1 table check passes
(knot 7 = 6.291626878682982 exactly); the import
chain is clean (that_mp962 / that_mp980 never
imported). Cost: 3,028 screens + 1 refined.
(b) 1021's (5,6) A9 linear read, re-run through
this phase's p1024_lin.py at the warm start:
THE WHOLE RECORD REPRODUCES 1021's
field-for-field at diff 0.0 — σ floor
0.12499581439173113 (rms 0.054163765165098535,
rank 6 of 9), φ floor 1.7155855402961606e-08, ψ
floor 2.0679515313825692e-25, E0 maxabs
(57139.72985659548, 7.336347638381308e-10,
203.89200605591128), the applied step's verify
identical. The widened comparison therefore
runs through the same path at the same state,
and is not void. Cost: 2,155 screens.
1021's stage-0 fork-merit replays were NOT
re-run: they are not among this charge's named
controls, and 1021's I-1021-1/2 duplicated
replay (~26k screens) is not repeated
(registration SS4).

## 2. The deciding read — the widened σ floor

Window (5,6,7): free knots {5, 6, 7} (33 jet
columns), span knots {4, 5, 6, 7}, intervals
{4, 5, 6}, 13 window points (3 per interval +
4 span knots). Knot 4 is the frozen boundary of
the span; knot 8 lies outside the span of
intervals 4–6 and its jets enter no read of
this window (exactly as in 1021's (5,6) and
(6,7) reads) — stated on the face, per the
charge. Start verify (SS1 target): bad 8,
eom_bad 7, scale_bad, worst margin
−183518.16963158507 at 4.293207424675; ratios
{4: 0.0 (dust cap, satisfied), 5: 0.0,
6: 1.0000000512681733, 7: 0.009213752151946173}.

THE A9 READ (p1024_lin_5_6_7.json). E0 maxabs:
φ 373951.17504198436, ψ 2.0206590089652267e-09,
σ 2990.8670247405194 (the maxima are attained
in the interval-5/6 part of the span, as in
1021's (6,7) read). Per-sector floors of the
ABSOLUTE EOM residuals over the 13 points:

  φ   floor 1.3932998399468488e-07 (rank 9/13)
  ψ   floor 2.0679515313825692e-24 (rank 6/13)
  σ   floor 6.168037089972344 (rms
      2.2192470216871056, rank 9/13)

Against the frozen-neighbour banked values —
σ 6.170103018689261 at (6,7), σ
0.12499581439173113 at (5,6) — THE JOINT σ
FLOOR IS UNMOVED: 6.168037089972344 is a 0.033%
reduction on 6.170103018689261, against the
registered materiality bar of ≤ ~0.0125
(registration SS2). {σ-EOM at the bar} ∪
{scales at target} remains infeasible at
linear order over the widened span, with σ
carrying it. The combined lstsq step, applied
and re-read: φ → 2.46024062367194e-07, ψ →
1.9166595557817515e-10, σ → 83.87322117866658;
verify bad 12 / eom_bad 12 / scale_bad; worst
margin −1152.3586956572049 at 4.292266693305158;
ratios {5: 0.0014215861222038433,
6: 0.32020176820866036, 7: 0.013991554725278492}
— knot 6 unloaded to 0.320 of target, the same
ratio as the frozen reads (0.32018895244190715
at (6,7); 0.32658810068819205 at (5,6));
carrying gate failed. The load-trade survives
the widening intact.

## 3. The subset anatomy — what the widening did dissolve, and what it did not

The detail read (p1024_lin_5_6_7_detail.json)
rebuilt the widened Jacobian once (its full
floors reproduce §2's at diff 0.0 — an internal
same-path check) and re-read the floors on the
two frozen reads' ROW SUBSETS, same free set
{5, 6, 7}:

(a) THE (6,7) ROWS (intervals 5, 6 + knots
5, 6, 7 — 1021's (6,7) point set): σ floor
1.4097167877480388e-11, rank 9 of 9 —
CONSISTENT at linear order. Frozen, it was
6.170103018689261 (ratio 2.3e-12). φ on those
rows: 5.820766091346741e-11 against frozen
1.3933987474956666e-07. **1021's (6,7)
infeasibility was a frozen-neighbour artefact:
freeing knot 5 — whose jets enter interval 5 —
dissolves it completely.** The charge's
premise is confirmed for the local statement.
(b) THE (5,6) ROWS (intervals 4, 5 + knots
4, 5, 6): σ floor 0.12499581439173113, rank 6
of 9 — EXACTLY the frozen value, ratio 1.0.
Knot 7's jets enter none of those rows (the
Hermite profile on intervals 4–5 and the knot
points 4–6 are functions of knots 4, 5, 6
alone), so this widening could not move that
floor; its mirror-image cure is freeing knot
4 — window (4,5,6) — or a wider span.
(c) THE JOINT SYSTEM: the floor is carried by
ONE row's neighbourhood — the σ residual
profile at the joint optimum reads: interval
6 midpoint (r = 4.293207424675)
+6.168037089972344; interval 6 offsets
−3.601408648140932 (4.292266693305158) and
−3.5229502236138615 (4.294196271567793); knot
6 +0.532336248326947; knot 7 +0.5159115001630384;
interval 5 midpoint +0.16716210018568312; every
interval-4/5 row ≤ 0.167. The σ block's
singular values: 3.588e05, 6.557e04, 2.029e04,
654.5, 285.4, 90.33, 1.018, 1.004, 0.9788 —
then 6.514e-12, 3.109e-12, 1.341e-12, 2.16e-28:
rank 9 of 13, a FOUR-dimensional near-null
left space. The knot-5 motion that serves
interval 6 (through interval 5, per (a)) is
the same motion interval 4's rows forbid —
knot 5 is interval 4's right endpoint, and its
jets are shared by both. Serving both sides
at once is the infeasibility: **the deficiency
moved, under widening, from a within-window
rank deficiency to a span coupling transmitted
by the shared knot.** It is not a property of
the (5,6) or (6,7) window boundaries; it is a
property of the field system at the doorway,
localised wherever the span's shared knots
transmit it. A one-step widening relocates the
coupling (to knot 4 / interval 3, by the same
mechanism); the instruments that can face it
head-on are the (4,5,6,7) span or a global
solve (§8).

## 4. The nonlinear chain — window (5,6,7)

The full SS2 chain ran (joint iterated-lstsq,
then the GN companion tier 1 then tier 2
chained from the joint endpoint, then the
singles in gate-safe order 5, 7, 6 — the
I-1021-3 ordering, all three singles run).
Two runs: run 1 was killed by a runtime
restart mid-GN-t1 (I-1024-1); run 2 reproduced
run 1's joint trajectory and its GN-t1 it0
EXACTLY (merit-for-merit: joint t1 59683.3 →
stall; t2 71613.9 → 68610.0 → stall; GN t1 it0
merit 67024.7, best worst −6555.6700874305025)
and continued. The record below is run 2's
(p1024_windows.json), at 112,004 window
screens.

JOINT: tier 1 accepts one step (merit
59683.3) and stalls at it1; tier 2 descends
71613.9 → 68609.99852134587 and stalls at it2.
Best = the start. End: bad 12, eom_bad 12,
scale_bad, worst −478.90268466121137 at
4.294196271567793, ratios {5:
0.019412460080505616, 6: 0.3457413113751683,
7: 0.022602182298603914}.
GN TIER 1 (from the joint end): it0 accepts
(merit 67024.7), it1 accepts nothing — a
genuine stall. End = best: bad 11, eom_bad 10,
worst −6555.6700874305025, ratios {5:
0.06978998969079693, 6: 0.6099317570716946,
7: 0.15237468000528226}.
GN TIER 2: accepts steps to its iteration cap
(merit 66308.8 → 66088.5 and crawling), its
best never improving past the tier-1 best; end
bad 12, eom_bad 12, worst
−437.3675890190703, ratios {5:
0.05047261840786231, 6: 0.5183073868266852,
7: 0.06191493834744286}.
SINGLES: single-5 t1 (worst −1509.7099636417918,
knot 5 → 0.146708044013329, knot 6's ratio
UNMOVED at 0.5183073868266852 — the
own-jets-only scale law, visible in the data)
and t2 (worst back to −437.3675890190703);
single-7 t1 (worst −7091.263770103252, knot 7
→ 0.15239065369982188) and t2 (worst
−1331.0268595900543); single-6 t1 (worst
−1467.7002256849241, knot 6 → 0.9161187044186976
— the closest any candidate came to holding
the load, still outside the 2e-3 band, bad
11/11); single-6's tier 2 was budget-skipped
(I-1024-3).
CHOSEN CANDIDATE: THE START. Every improved
candidate fails the SS0 carrying gate (knot 6
outside |ratio − 1| ≤ 2e-3 in all of them);
no candidate is clean; the window outcome is
STALL and nothing banks. Continuation chains:
the joint's end merit improved 39.9% over the
chain's start tier-2 merit (68,609.99852134587
vs 114,070.81493706508), so continuations were
MERIT-ELIGIBLE, but the window's soft budget
(110,000) was exhausted by chain 0 (112,004)
and they were budget-stopped under the
registered discipline — the same treatment
1021's windows received (one chain +
budget_stop), disclosed here as there.

THE STALL ANATOMY, in one paragraph: with all
three knots free, every engine that improves
the window's EOM/margin clauses still pays by
unloading knot 6 (0.346 / 0.610 / 0.518 across
the chain ends) while serving knots 5 and 7
only to 0.02–0.15 of their envelope scales;
the linear read (§2–§3) names why: the joint
σ system has a hard floor at the span's
shared-knot coupling, and the EOM-floor
directions and the scale-holding directions
are the same directions with opposite signs.
Widening dissolved the local artefact and
exposed the coupling; it did not give the
engines a direction the frozen windows lacked.

## 5. Window (4,5,6) — NOT RUN, re-posed

The charge's condition: run (4,5,6) only if
(5,6,7)'s anatomy says width is the lever (the
floor fell materially) or (5,6,7) banks.
Neither holds on the deciding read: the joint
floor is unmoved (§2) and the window stalled
(§4). The subset anatomy (§3) says precisely
what a (4,5,6) run would find: its local
(5,6)-row deficiency would dissolve (freeing
knot 4 serves interval 4, by the §3(a)
mechanism mirrored), and its joint floor
would be carried by the coupling transmitted
through knot 4 into interval 3. Running it at
the old logic would re-pose the disease one
interval to the left; it is therefore NOT RUN,
and is reported RE-POSED, with the named
successor of §8. Independently, the budget
forbids it: a chain at this phase's measured
prices (~112k screens) cannot run inside the
remaining ~37k — it would be a guaranteed
cap-stop, not a test.
(4,5,6)'s start verify under SS1 is banked
here as its baseline (stage 2, computed fresh
on the entry state): bad 4, eom_bad 3,
scale_bad, worst −25136.38192779118 at
4.2843685899, ratios {3: 0.0, 4: 0.0, 5: 0.0,
6: 1.0000000512681733} — identical to (5,6)'s
start, its span's bad points being the same
interval-4/5 points.

## 6. Final acceptance (SS3) on the final state

The final state is the entry state (nothing
banked; no p1024_state.json exists — verified
in stage 2, the loaded state is the warm start
bit-for-bit). The acceptance (p1024_acceptance
.json):
(i) the widened window (5,6,7) clean — FAIL
    (bad 8, eom_bad 7, scale_bad; ratios
    {5: 0.0, 6: 1.0000000512681733,
    7: 0.009213752151946173});
(ii) the extended-form audit at the 42 radii
    — PASS (0 flagged, every field at diff 0.0
    vs 1009's record, stage 0);
(iii) the off-knot family — FAIL (45 of 230,
    the bad set identical to 1009's record,
    worst −237255.60036712268 at
    4.2996795116125, mp-decided at diff 0.0);
(iv) EOM clauses: knots PASS (stage 0 audit:
    maxima φ 7.6936273870723e-08, ψ
    2.966835761461807e-05, σ
    3.3429276380284105e-05); off-knot FAIL with
    (iii);
(v) minimum non-vacuum margin
    −237255.60036712268 against F = 1e-08 —
    not met (the un-joined warm start between
    knots, as banked by 1009);
(vi) the carrying headline — PASS (ratios
    1.00000005 / 1.00000200 / 0.99999998;
    margins 3.078 / 0.987 / 2.798);
(vii) the redesign record at the final state:
    the smoothed knots source ratios {5: 0.0,
    7: 0.009213752151946173, 31: 0.0,
    32: 0.02363271228600593,
    34: 0.023762313274094633} of their SS1
    targets — the warm start's answer to the
    envelope, unchanged by this phase.
Neighbour re-verifies on the final state
(stage 2): (5,6) bad 4 / worst
−25136.38192779118; (6,7) bad 8 / worst
−183518.16963158507; (7,8) bad 7 / worst
−183973.62616022385 — all identical to 1021's
final verifies, as they must be on the same
state through the same path.
ACCEPTANCE: NOT PASSED. No joined-field record
is delivered. What a banking would have banked
— a joined field over the widened span against
the SS1 target — does not exist; what remains
is §8.

## 7. Incidents

- I-1024-1. A runtime/service restart killed
  chain run 1 mid-GN-tier-1 (after its it0).
  Run 1's chain spend: 36,332 screens (the
  spend file's lines are continuous across
  both runs; cumulative at the kill 49,905).
  The joint's record survived in run 1's log;
  run 2 (the deterministic re-run) reproduced
  run 1's joint trajectory and GN-t1 it0
  EXACTLY, value-for-value at printed
  precision and digit-for-digit in the banked
  verifies, before continuing — the duplicated
  spend is the disclosed price, and the
  reproduction doubles as a determinism check
  on the chain.
- I-1024-2. The stage-1 driver's closing
  re-verify formatting (inherited verbatim
  from 1021's pair-era driver) unpacks window
  keys as (a, b) and crashed on the 3-knot
  keys AFTER the attempt record was dumped and
  mirrored. The re-verifies themselves had
  completed; their spend (~5 verifies, est.
  ≤ 600 screens) went unmirrored when the
  process died. They were re-taken in stage 2
  (599 screens, mirrored) and match 1021's
  values exactly. Mirrored cumulative:
  162,836 screens; true total ≤ ~163,500 —
  inside caps either way.
- I-1024-3. The soft-budget check fired
  between single-6's tiers: its tier 1 ran
  (worst −1467.7002256849241, knot 6 →
  0.9161187044186976), its tier 2 did not.
  The mirror of I-1021-3 with the roles
  reversed: this phase's gate-safe ordering
  ran the singles that cannot unload knot 6
  first and complete; the skipped item is the
  load knot's own second tier, after the
  joint and GN engines had already moved knot
  6 freely through 15+ iterations to the same
  trade. The stall discipline's substance does
  not rest on it. Continuation chains were
  likewise budget-stopped (§4).

## 8. Spend and the priced successor

Spend (append-only file p1024_spend.jsonl,
mirrored after every stage and every engine
iteration; the SS6 in-loop guard never fired):
audits 0 / 200; screens 162,836 mirrored /
200,000 (≤ ~163,500 true, I-1024-2); refined
1 / 25,000. By stage: entry controls 5,183
(stage 0 (a) 3,028 + the (5,6) linear control
2,155); the deciding read 4,386; the detail
read 4,004; the chain 148,336 across both runs
(run 1 killed at 36,332, run 2's attempt
112,004); stage 2 acceptance 599.

THE NAMED SUCCESSOR — the widening that faces
the coupling head-on, in the charge's two
registered forms:
(1) WINDOW (4,5,6,7): free knots {4, 5, 6, 7}
    (44 columns), span knots {3, …, 7},
    intervals {3, 4, 5, 6}, 16 points. At this
    phase's measured prices: the A9 read
    ~6,000 screens; one chain ~150,000–190,000
    screens (44-column Jacobians at ~8,500
    screens per joint/GN iteration) — a
    full-cap phase on its own (200 audits /
    200,000 screens / 25,000 refined). Its
    deciding read is registered by this
    phase's anatomy: if the joint σ floor is
    again carried by the span's leftmost
    shared knot (knot 4, into interval 3), the
    coupling is a travelling boundary effect
    of ANY finite span and the doorway's field
    system is consistent only as a global
    problem; if the floor falls materially,
    width was the lever after all and the
    chain decides.
(2) THE GLOBAL SOLVE over the doorway span
    (knots 3–9 and cluster B jointly, or the
    full 47-knot system): the FD-Jacobian
    instrument cannot price it (517 columns ×
    46-point reads per iteration at the full
    width); it needs the analytic-Jacobian
    instrument of 1011's line or a
    collocation formulation — an instrument
    build first, priced as such, not a window
    run.
The un-run windows (7,8) and cluster B
((31,32), (32,33), (33,34)) remain re-posed
behind this successor at widened width (entry
2089), their SS1 start verifies on 1021's
record and (7,8)'s re-verify on this phase's
(§6). The certificate-for-fields instrument
remains the registered named gap (1009).

## 9. Verdict

**F2 — THE INFEASIBILITY IS NOT A WINDOW
ARTEFACT.** At the widened width, with the
frozen neighbours of both senior windows free,
the joint σ floor is unmoved (6.168037089972344
against 6.170103018689261; the materiality bar
was ~0.0125), the applied linear step
reproduces the load-trade at the same ratio
(knot 6 → 0.320), and the full nonlinear chain
stalls with the start chosen and every
improved candidate refused by the carrying
gate. The refinement the measurements add:
the two-knot windows' LOCAL infeasibility was
a window artefact and widening dissolves it
(the (6,7)-row floor: 6.170 → 1.4e-11) — what
survives is the coupling the windows were
hiding: a rank-9-of-13 σ system whose floor is
carried by interval 6's midpoint through the
shared knot 5 into interval 4. The deficiency
is a property of the field system at the
doorway. Window (4,5,6) was not run and is
re-posed behind the (4,5,6,7) widening or the
global solve (§8). No completed field record
is delivered; the banked state is unchanged
from 1009's record.
