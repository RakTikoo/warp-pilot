# Phase 1066 — THE T* COMPLETION — MEMO

**Charge:** ledger entry 2136 (phase 1034's named
successor question).
**Verdict: T2 — T* > 100 ESTABLISHED** (detail in
`p1066_verdict.json`; entry controls
`p1066_stage0.json`; probe records
`p1066_probes.json`; registration
`work/p1066_registration.md`).

**One-line anatomy:** the deciding probe was placed
at the bar itself — T = 100 fails, on exactly the
one cluster the anatomy named (the u = 0.5 pure β̇
cluster at 1032's repair centre), and two bisection
probes close the bracket entirely above 100:
**T\* ∈ (151.71, 174.33]**, ratio 1.149. The ≤ 100
target 1034 left open is excluded. What prices the
pose's speed now is measured, not inferred: a
single repair's turn-on slope, healing through one
nested kill set from 26 kills at FAST to 0 at
T = 174.33.

## Scope receipts (on the face, as charged)

- **V-a′:** all TD reads are in the CENTRE-FIXED
  frame. No verdict here transfers to a translating
  pose.
- **996 receipt:** a TD carry is a LEGALITY
  statement, not persistence; 982's member's
  equilibrium question is inherited, not addressed.
- **Gate-69 inheritance:** the pose is built on
  982's member, whose continuum defence Gate-69
  REFUSED (entry 2041). Every instant inherits the
  comb. **Gate-70 is not engaged.** The TD leg's
  scope is Tier D (192 radii × 26 directions,
  7 slices) — SAMPLED strength, the strength of
  1018/1022/1032/1034's TD reads. No continuum or
  interval claim is made by any number in this
  phase; the T* bracket is a bracket over schedule
  reads.

## Entry controls (stage 0) — ALL PASS, diff 0.0

REPRODUCTION class, same code path as 1034 (the
phase-local machinery is 1034's copied verbatim
with only spend plumbing redirected — diffs on the
face of `work/p1066_lib.py` / `work/p1066_td.py`;
the deciding modules are the shared files,
byte-identical). Banked targets loaded
programmatically from 1034's JSON records (no hand
transcription). Spend: 14 audits / 700 screens /
38 refined.

- **EC-1066-PATH** (assembly verification, pure
  data): the loaded object equals
  `phase1034/results/p1034_path.json`'s record
  exactly — 140 writes, max deviation 0.0, minimum
  turn-on width 0.050000000000000044.
- **EC-1066-FAST:** T = 31 reproduces
  `p1034_audit.json` EXACTLY: debt_post_mp_total
  38; per-slice {u = 0.2113: 12, u = 0.5: 26, else
  0}; per-slice debt_f64 equal at all 7 slices with
  **u = 0.3 exactly 0** (the charge's named clause);
  per-slice Tier M nonvac float-equal at all 7
  slices.
- **EC-1066-T174:** T = 174.3258108090082 reproduces
  `p1034_tstar.json`'s probe summary EXACTLY:
  carries, debt 0, per-slice 0 at all 7 slices,
  debt_f64 0 at all 7 slices.

## Stage 1 — the probes, in measurement order

Bracket bookkeeping: lo = 31 (EC-1066-FAST, failing),
hi = 174.3258108090082 (EC-1066-T174, carrying).
Spend for the stage: 21 audits / 1,082 screens /
32 refined.

**Probe 1 — T = 100.0 (the deciding probe; the bar
value itself, inside the anatomical band
(98, 100]).** FAILS: post-adjudication debt 13
(debt_f64 13; 13/13 stand, 0 overturned, 0 mp
failures). Every kill is on the u = 0.5 slice;
every other slice reads 0. QS attribution of all
13 kills: all at r = 24.4656185899, all qs_bad
False (TD-only), QS margins
+0.0017418760262958959…+0.003575036621162417 —
inside the banked β̇ band +0.00174…+0.003575, and
point-for-point the FAST cluster's own points
(index 4485's QS margin +0.003575036621162417 is
FAST's band maximum). The failure at the bar is
the β̇ cluster, identified by radius, slice and QS
margin band — not by slice alone. **T\* > 100
follows from this probe alone**; the registered
contingency (a failure off-cluster) did not arise.

**Probe 2 — T = 132.03250009335133**
(= √(100 × 174.3258108090082), geometric bisection).
FAILS: debt 11 (11/11 stand), all on the u = 0.5
slice, all attributed to the same cluster
(r = 24.4656185899, qs_bad False). The kill set is
a strict subset of probe 1's: indices 4474 and
4495 have healed.

**Probe 3 — T = 151.7124669627184**
(= √(132.0325… × 174.3258108090082)). FAILS: debt
8 (8/8 stand), all on the u = 0.5 slice, same
cluster; the kill set is a strict subset of
probe 2's (indices 4472, 4483, 4496 healed).

## The bracket and the verdict

**T\* ∈ (151.7124669627184, 174.3258108090082]**,
ratio **1.1490539591044076 ≤ 1.3** (the registered
target), lying **entirely above 100**.

**T2 — T\* > 100 ESTABLISHED**, in the charge's
exact form: a probe in (98, 100] (T = 100.0 itself)
fails on the u = 0.5 cluster, and the bracket
closes above 100. This supersedes 1034's open
bracket (31, 174.33] on the ≤ 100 question: the
bracket no longer straddles 100. The pose's fastest
carrying schedule measured on this path remains
T = 174.33 (EC-1066-T174); the pose does not carry
at any T ≤ 151.71 probed.

The healing anatomy, complete on this path — one
cluster, one nested kill set, monotone in T:

| T | u = 0.5 β̇ kills | other slices |
|---|---|---|
| 31 (FAST) | 26 | u = 0.2113: 12 (β″) |
| 100.0 | 13 | 0 |
| 132.03250009335133 | 11 | 0 |
| 151.7124669627184 | 8 | 0 |
| 174.3258108090082 | 0 | 0 |

(The parent path's T = 98.03 read — 14 β̇ kills —
is anatomy only, not a bracket endpoint; nothing
in the verdict rests on it.) The β″ cluster, whose
banked healing is by T = 98, reads 0 at every
probe here, and the fattened u = 0.3 leg reads 0
everywhere: at every probed T the β̇ cluster is the
ONLY obstruction, and it is the obstruction at
every probed T. 1034's pattern — repairs moving
the binding constraint — here reaches its measured
end on this path: the last binding constraint is a
repair's own turn-on slope, and its price is now a
number, (151.71, 174.33].

## The posed successor (T2's registered consequence)

**The β̇-targeted redesign of 1032 repair batch 1's
segment**: re-place its segment so the turn-on
slope at β = 1.125 vanishes or shrinks — the
smootherstep slope vanishes at segment endpoints,
so place β = 1.125 at an endpoint, or on a widened
segment's flat point (the redesign form 1034's
registration section 4 registered for crossing
batches). Priced from banked scales: the redesign
rounds are on 1032's repair scale (1032's whole
repair + bisection phase: 95 audits / 29,744
screens / 3,115 refined); the mandatory
re-verification (enlarged 28-point grid QS
re-audit, FAST/MEDIUM TD re-run, T* bisection) is
on 1034's scale (200 audits / 88,649 screens /
10,583 refined, audit-dominated by its two
28-point grid passes at 186/200). Unmitigated
successor envelope: ≈ 200 audits / ≈ 90,000
screens / ≈ 11,000 refined. Mitigation, on 1034's
memo's own suggestion: bank the grid audits as the
successor's entry controls — this phase measures
the TD completion leg alone at 21 audits / 1,082
screens / 32 refined for three probes. What the
redesign must beat: a slope-free batch 1 removes
the β̇ coupling at its source (1032's banked
lesson), after which the pose's T* would be set by
the β″ cluster's healing scale (~98) or below —
the ≤ 100 question would reopen on new anatomy,
not on this cluster.

## Incidents and spend

- **Incidents: NONE.** No SIGTERM, no guard stop,
  no control failure, no amendment. The phase ran
  in two uninterrupted runs (stage 0, stage 1).
- **Spend: 35/80 audits, 1,782/60,000 screens,
  70/6,000 refined** — inside caps with the
  envelope largely unspent, as the registration's
  estimate (≈ 35 / ≈ 2,000 / ≤ 200) foresaw. One
  append-only spend file,
  `results/p1066_spend.jsonl`, in this phase's own
  directory (path verified at registration);
  `qs_synced` is 0 on every line — the QS route was
  not used, as registered. The guard was consulted
  before every probe and the charge-before-spend
  rule fired inside every slice loop; no charge
  ever approached a cap.

## Files

- `results/p1066_stage0.json` — the entry controls
  (all pass, diff 0.0), with the reproduced
  summaries banked.
- `results/p1066_probes.json` — the three probe
  records, all attributions, the final bracket, the
  verdict track.
- `results/p1066_spend.jsonl` — the append-only
  spend ledger (137 lines).
- `results/p1066_stage0.log`, `p1066_stage1.log` —
  the run logs.
- `work/p1066_registration.md`,
  `work/p1066_lib.py`, `work/p1066_td.py`,
  `work/p1066_stage0.py`, `work/p1066_stage1.py`.

*Standing reminder: this is a pose-form,
centre-fixed-frame, legality-only result on Tier D,
on a member whose continuum defence stands refused.
It completes the T* measurement 1034's envelope
left open and prices the one repair that prices
the pose's speed; it defends nothing, banks no new
member, and engages no gate.*
