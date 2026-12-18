# Phase 1032 — THE INTER-SAMPLE GRID — MEMO

**Charge:** ledger entry 2100 (phase 1022's priced successor).
**Verdict: R1 — THE REPAIRED PATH CARRIES TD AT MEDIUM**
(detail in `p1032_verdict.json`; enlarged-grid QS record
`p1032_qs_record.json`; stage-1 slice audits
`p1032_qs_holes.json`; repaired path `p1032_path.json`;
TD re-run record `p1032_audit.json`; T* record
`p1032_tstar.json`; registration
`work/p1032_registration.md`).

**One-line anatomy:** the hole was exactly where 1022's
attribution said it was and nowhere else; it took eight
repair writes in two batches (the second batch re-repairing
the neighbour the first one broke), and with the grid
enlarged to include every β the TD audit actually visits,
the path carries at MEDIUM. The price of the whole fix,
measured in T*, is that the binding constraint moved again:
not β″, not the hole — the dust-thin quasi-static margins
at the u = 0.3 address, which set T* ∈ (268, 310].

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED frame.
  No verdict here transfers to a translating pose.
- **996 receipt:** a TD carry is a LEGALITY statement,
  not persistence; 982's member's equilibrium question is
  inherited, not addressed.
- **Gate-69 inheritance:** the pose is built on 982's
  member, whose continuum defence Gate-69 REFUSED (entry
  2041). Every instant inherits the comb. **Gate-70 is
  not engaged** (its trigger needs a continuum-defended
  base). The TD leg's scope is Tier D (192 radii), as in
  1018/1022; the full-lattice all-instants TD audit is
  Gate-70's form, not this phase's.

## Entry controls (stage 0) — ALL PASS

- EC-1032-QS: 1022's final path at β ∈ {1.0, 1.15, 1.25}
  through the same code path (audit_instant_true992):
  debt 0 at each; Tier M nonvac EXACTLY 1022's banked
  values (+3.411783620131172e-14 / +3.2549636613520565e-14
  / +3.1667827864270554e-14).
- EC-1032-TD: 1022's MEDIUM kill record reproduced
  through the TD route at u = 0.6: post-adjudication
  debt exactly 10, every kill at r = 24.4656185899.

## Stage 1 — QS deciding audits at the slice β values

Full deciding audits (true frame, extended form, 1,627
radii) on 1022's final path at the four non-sample TD
slice β values:

| β | debt | Tier M nonvac | reading |
|---|---|---|---|
| 1.016746824526945 | 0 | +3.3925e-14 | carries |
| 1.04077 | 0 | +3.3657e-14 | carries |
| **1.1706400000000001** | **10** | **−0.0669514** | **HOLE** |
| 1.2332531754730547 | 0 | +3.1808e-14 | carries |

The hole's anatomy is 1022's attribution, confirmed at
full audit scope: ONE radius (lat:24.4656185899 — the
morph centre whose [1.15, 1.20] batch stands at amplitude
0.34 there), 10 of 26 directions, Type-I in all 10 (the
breaks are margin breaks, worst −0.06695, matching the
frozen-limit attribution range −0.0036…−0.067). No other
slice β is a hole. Exactly one hole joins the grid.

## Stage 2 — repair on the enlarged grid

The grid was re-registered before repair (registration
§2): the 24 samples ∪ the four slice β values = 28
points, max spacing 0.025 < W = 0.05, every TD slice β a
grid point (A-1022-1). Repair ran in 1022's arm-B form,
one sweep:

- **Batch 1** (design β = 1.17064, segment
  [1.12064, 1.17064], 4 writes at 24.4656185899): the
  at-speed search found a fat witness (worst margin
  +0.7175, min D3 110.5); the cluster solve assembled at
  residual 4.4e-16. The hole closed (recount debt 0;
  deciding audit Tier M nonvac +3.23584e-14).
- **The neighbour break, in arm B's own pattern:** with
  batch 1 at full amplitude, the neighbouring grid point
  β = 1.1875 read debt 10 at the same radius in its
  repair recount (β = 1.175, between them, read clean).
  **Batch 2** (design β = 1.1875, segment
  [1.1375, 1.1875], 4 writes, same centre; witness worst
  +2.575, min D3 213.9, residual 0) re-repaired it.
- **Final verification:** every one of the 28 grid
  points holds a fresh audit against the final path
  (dirty set tracked by the b0 rule; the sweep-end pass
  re-audited 1.125 / 1.15 / 1.17064 / 1.175 against the
  final path — the repaired hole still carries with
  batch 2 at amplitude ≈ 0.74 over it, and β = 1.15
  carries under both batches' partial exposures, 0.65 /
  0.10). Debt 0 at all 28 points, Tier M reposed
  everywhere; the thinnest instant remains the member's
  inherited attainer at β = 1.25
  (+3.1667827864270554e-14, unchanged).

**Final path: 136 morph writes** (128 of 1022 + 8
repairs), every turn-on width exactly 0.05. The QS cost
of closing the hole, stated exactly: two failing grid
points of 28 (the hole and one neighbour), one radius,
eight writes, one sweep.

## Stage 3 — the TD re-run (Tier D, MEDIUM then FAST)

**MEDIUM (T = 310): CARRIES — debt 0 post-adjudication
at all seven slices.** The u = 0.6 slice reads debt_f64
0 — not a single f64-bad event; its Tier M nonvac is
+3.2089e-14. The schedule-independent defect that made
1022's T* nonexistent is gone.

**FAST (T = 31): debt 54 post-adjudication** (54/54
adjudications stand, 0 overturned), in three clusters,
ALL TD-only (zero QS-bad attributions; the hole
iteration never fired):

- u = 0.2113, r = 24.2656185899: 12 kills, QS margins
  +0.0123 — 1022's inherited β″-address, unchanged;
  clean by T = 98.
- u = 0.3, r = 24.3156185899: 16 kills, QS margins
  dust-thin +1.78e-5…+2.57e-5 — 1022's second inherited
  address, unchanged; the bracket-binding leg (below).
- u = 0.5, r = 24.4656185899: **26 kills, NEW with the
  repair** — all 26 directions, non-Type-I in f64 and
  mp-confirmed non-Type-I, at the β̇-maximum slice
  (β̈ = 0 exactly there, so the class is pure β̇). QS
  margins are fat (+0.00174…+0.00358). Segment
  arithmetic identifies the carrier: at β = 1.125 the
  only batch centred at this radius with nonzero
  turn-on slope is repair batch 1 (segment parameter
  0.0872 — early turn-on, the v1 anatomy in its TD
  form). It heals by T = 174.33 (u = 0.5 debt 0 there).

FAST's total (54) exceeds 1022's (44) while its
composition is wholly different: the u = 0.6 cluster
(16, including the 10 QS-bad) is gone at both schedules;
what remains is TD-only and heals.

## Stage 4 — T* re-measured

Registered bisection on log T (full Tier D schedule
reads, adjudicated): T = 98.03 → debt 25 (u = 0.3: 11,
u = 0.5: 14); T = 174.33 → debt 8 (u = 0.3 only);
T = 232.47 → debt 6; T = 268.45 → debt 4; T = 310 →
debt 0 (the stage-3 MEDIUM read). **T* ∈ (268.45, 310]**
(bracket ratio 1.155 ≤ the registered 1.3).

Read against the record: 1018's original pose banked
T* ≈ 3.9e2; 1022's wide pose had NO T* (a negative QS
floor); the repaired wide pose's T* is at most 310 and
above 268. The β″ leg's improvement is real and borne
out at its own addresses (both of 1018's kill slices are
clean at T = 98, against healing estimates ~37/~98) —
but the measured T* is not set by that leg. It is set
by the u = 0.3 address, where the quasi-static margins
themselves are only ~2e-5 deep: a TD defect that is
already small in absolute terms (~2.5e-4 at T = 31)
needs T ≳ 268 to fall beneath them. **The binding
constraint on the pose's operating envelope is now the
depth of the QS margins at one address, not the
acceleration terms' size** — a QS-side quantity, priced
by the QS grid, and the natural target of any successor:
fattening the margins at r = 24.3156185899 (and, at FAST,
the repair centre's β̇ exposure) is a grid-point repair
problem of the same arm-B genus, not a new mechanism.

## Verdict

**R1.** The repaired path carries TD at MEDIUM; T* is
re-measured and stated (bracket (268.45, 310]); FAST
does not carry (debt 54, all TD-only) and the stretch
T* ≤ 31 is not met. The holes did NOT iterate: one hole
was found, it joined the grid, its repair broke one
neighbouring GRID point (repaired in the same sweep —
arm B's registered discipline, not a new inter-sample
hole), and the TD re-run's attribution is clean of
QS-bad events at every slice and every probed T.

## Incidents

- **I-1032-1 (accounting, disclosed):** stage 2's state
  was prepopulated with banked audits of the identical
  128-write path (1022's `final_samples`; stage 1's
  slice audits), all through the same code path.
  Freshness was thereafter governed by the b0 dirty
  rule exactly as in 1022; every point touched by a
  repair write was re-audited against the final path
  in-phase. No deciding read was reused across a path
  change.
- No cap overruns: the guard read the cumulative ledger
  inside every loop; final spend **95 audits /
  29,744 screens / 3,115 refined** against caps
  200 / 200,000 / 20,000. Against the priced programme
  (~30–40 / ~15,000 / ~2,000): screens ran ~2× the
  estimate because stage 2 re-audited the enlarged
  grid's full dirty set (the charge's own requirement),
  still 15% of the screen cap.

## Files

- `results/p1032_path.json` — the repaired path (136
  morph writes, floor 0.05).
- `results/p1032_qs_record.json` — stage 1's slice
  audits, the two repairs, the final 28-point table.
- `results/p1032_qs_holes.json` — stage 1's raw slice
  audit records with per-radius anatomy.
- `results/p1032_audit.json` — Tier D slices,
  adjudications, QS attributions (stage 3).
- `results/p1032_tstar.json` — the bisection record.
- `results/p1032_stage0.json` — the entry controls.
- `results/p1032_spend.jsonl` — the append-only spend
  ledger.
- `work/p1032_registration.md`, `work/p1032_lib.py`,
  `work/p1032_td.py`, `work/p1032_stage0.py` …
  `work/p1032_stage4.py` — registration and drivers.

*Standing reminder: this is a pose-form, centre-fixed-
frame, legality-only result on Tier D, on a member whose
continuum defence stands refused. It closes the
inter-sample hole 1022 priced and measures the repaired
pose's operating envelope; it is not a defence of
anything, and it engages no gate.*
