# Phase 1156 — The In-Support Repair Campaign

**VERDICT: J3 FAIL. The family-wide repair worked —
the proven 3-point form cured 28 of the 36 broken
probes at deciding strength (14 of 17 centres adopted
outright, a 15th verified already clean) — and the
normalised joint cluster solve collapsed the flank
cluster's break by an order of magnitude without
reaching a feasible state. The remnant stands at 9
points (from 37), worst −74.08, which exceeds the
registered J2 bar (≤ 4 points, worst ≥ −5.0) on both
limbs. The recount guard is CLEAN: the final set's
member audit is identical-or-better everywhere. The
set does not bank as successor candidate (that is
J1's consequence); it is banked as the campaign
record, a strict improvement on the 1155 set at every
acceptance point — no point of the 125 worsened.**

Charged at ledger entry 2249, on the priced successor
of phase 1155's memo §5 (entry 2248). Registration:
`phase1156/results/p1156_registration.md` (filed
before any phase-1156 spend). Spend: **{18 audits /
45,349 screens / 3,391 refined}** against caps
**{30 / 60,000 / 6,000}** — inside on every axis; no
guard stopped or was softened; no pickle anywhere.

---

## 1. Entry controls — pass at diff 0.0

EC-1156-TABLES: 1155's verification tables reproduced
through this phase's mp route on the 1155 set at
{24.2485185899 (broken probe, worst −74.08337491445552),
24.25480929495 (the flank point, SEC −21.81632348507172),
24.2140185899 and 24.2142185899 (clean new-write probes,
+2.9493456113358834 / +2.885100621998056)} × 26
directions — 0 mismatches on every recorded field.
104 refined, as registered.

## 2. Family repair (registration §5)

The 3-point repair DE (1155 §5b's form verbatim:
assembled builders, objective summed over {centre,
c−0.0001, c+0.0001}, polish off, feasibility
early-stop) applied to the 17 non-T3 lattice centres.
Per centre (worst probe margin, f64 start → mp final):

  centre          start     final     outcome
  24.2156185899   −40.973   +5.9349   adopted p1
  24.2186185899   −32.260   +2.9192   adopted p1
  24.2216185899    −6.375   +9.0835   adopted p1
  24.2246185899   −53.439   +8.4941   adopted p1
  24.2276185899   −48.298   +1.8509   adopted p1
  24.2306185899   −37.315   −37.3147  FAILED (2 passes)
  24.2336185899   −48.612   +0.1767   adopted p1
  24.2366185899    +3.807   +3.8069   already feasible
  24.2396185899   −58.517   +0.2233   adopted p1
  24.2406185899   −23.133   +7.0657   adopted p1
  24.2426185899    −3.582   +5.7550   adopted p1
  24.245          −38.769   +6.1066   adopted p1
  24.2456185899   −17.235   +1.5740   adopted p1
  24.2486185899   −74.083   −74.0834  FAILED (2 passes)
  24.25           −14.801  +12.4868   adopted p1
  24.250973929    −48.453   +1.1102   adopted p1
  24.2516185899   −40.358   +1.2696   adopted p1

14 adopted on the first pass; the one clean centre
(24.2366185899) verified feasible by read at f64 and
at mp, its pert verbatim. Every adopted centre's
probes are margin-positive at mp (+0.18…+12.49).

THE TWO FAILURES, separated:
- **24.2306185899 is a hairline bracket.** Pass 1's
  trial: centre +0.0001, probes −0.479/−0.454.
  Pass 2's trial: centre −0.0002, probes +0.178/+0.113.
  The two trials bracket the feasible shell — each
  satisfies two of the three points and misses the
  third by ≤ 0.48 (pass 2's centre by 0.0002). The
  response is present and the shell is thin; the
  registered DE passes did not land inside it.
- **24.2486185899 saturates.** Both passes move the
  probes from −74 to ≈ −15 (pass 1: −15.25/−15.37;
  pass 2: −14.64/−14.68) with the centre at ≈ 0, and
  stall there inside the ±50 × PROBE_STEPS box. The
  break at the worst centre of the family is only
  ~80% reachable in the registered box and form.

## 3. The flank cluster (registration §6)

The objective was re-posed with per-leg normalisation
exactly as registered: S_nec = 17.473335774362184,
S_wec = 17.473415793705026, S_sec = 21.81632348507172,
S_dec = 39.13769981269235, computed from the banked mp
starting reads; at the starting state each leg's
worst normalised term is exactly −20.0 (against the
defective 1155 §5c form's ~9×10^5 scale skew). A
single joint DE over 33 keys, two passes:

- Pass 1 (seed 1156): objective 542.178 → 886.807.
  Final state: 5/9 points feasible; ALL 9 Type-I.
  Infeasible: 24.2546185899 (−0.0061), 24.255
  (−0.0659), the flank point (−3.9829 — from −21.82
  standing), 24.2551 (−0.0373).
- Pass 2 (seed 2156, fresh start from the standing
  state): 542.178 → 879.783. Infeasible: the flank
  point (−5.2278), 24.2547185899 (−0.3432),
  24.25470929495 (−1.2072); both centres feasible.

The normalised solve did what 1155's mis-scaled
Gauss–Seidel could not: it shrank the cluster's break
by an order of magnitude and concentrated it at the
flank point, instead of displacing a −20…−39 break
around the cluster. But no pass reached all-9-feasible
inside its 9,000-screen gate, and under the registered
adoption rule (stated before the solve ran) the
cluster outcome does not bank: the cluster stands at
its 1155 state in the final set. One design fact for
the successor, measured here: both passes started
from the standing state (x0); neither warm-started
from the other's endpoint, and pass 1's endpoint —
flank −3.98, centres hairline-negative — is the
natural seed.

## 4. Assembly sweep (f64, a screen not a gate)

The final set (152 writes; 14 family repairs applied;
cluster at its 1155 state; no flank write) was swept
over the 125-point acceptance set: 16 infeasible at
f64 — the 4 edge radii and 3 excused midpoints (the
edge class's own addresses), the flank point, and the
8 remnant probes, every remnant value reproducing its
banked standing value. No point the campaign touched
was infeasible in the sweep.

## 5. Final verification (mp, dps 30 — deciding)

Every point of A re-read on the final set (125 points,
3,250 refined charged across the interrupted runs;
see I-1156-4). Bar by bar:

- **(B1) PASS.** Type-I everywhere except the edge
  class's own addresses: lattice 21/25 (only EDGE_4),
  midpoints 21/24 (only the 3 excused), probes 76/76.
- **(B2) FAIL at exactly 9 points** — the remnant:
  24.2485185899 (−74.08337491445552), 24.2487185899
  (−74.04791034808783), 24.2545185899 (−39.04504657848868),
  24.2547185899 (−39.13769981269235), 24.2305185899
  (−37.31468913791144), 24.2307185899 (−37.27218986834097),
  the flank point 24.25480929495 (−21.81632348507172),
  24.2551 (−19.465422059510896), 24.2549
  (−19.41182631373656). All nine reproduce their 1155
  banked values at diff 0.0 — they are the standing
  states of the two unrepaired centres and the
  unadopted cluster, nothing else.
- **(B3) PASS.** The four edge radii are not worsened
  (n_neg 21/26/26/26 as in 1154; no defined margin
  decreased at any direction).
- **(B4) PASS.** 1155's (i)/(ii) standings held.
  Composition exactness, verified by direct
  comparison: the ONLY points whose mp reads differ
  from their 1155 banked reads are the 14 repaired
  centres and their 28 probes. Every other point of
  the 125 reproduces 1155 at diff 0.0.

In-support accounting: broken points 37 → 9 (28
probes cured; the flank and 8 probes stand). The J2
remnant bar (≤ 4 points, worst ≥ −5.0) is exceeded on
both limbs.

## 6. The banking guard (registration §8) — CLEAN

The final set in 965's uniform recount form, both
scopes, all seven rungs, against 1154's banked bare
rows (= 982's standing): totals 0 at every rung;
zero per-radius n_bad diffs at gate and beta1; the
class-(ii) global min-margin keys not decreased at
any rung; zero mp adjudications fired. The repairs
cost the member's audit defence nothing.

## 7. Verdict and what it decides

**J3 FAIL** (registration §9): (B2) fails, so not J1;
the remnant (9 points, worst −74.08) exceeds the J2
bar on both limbs, so not J2. The guard did not
trip — the failure limb is the remnant's size and
depth, both registered in advance.

What this decides, separated:
- **The repair form is now family-proven, not
  point-proven.** 1155 showed it clean at 38/38 new
  probes; here it cured 28 of 36 standing breaks at
  deciding strength, at 14 of 17 centres, at a
  measured cost of ~270–1,480 screens per centre.
  A write is only as clean as its acceptance set —
  and with its interior inside the acceptance, this
  family's writes can be made clean almost
  everywhere.
- **The residue is three named objects, not a
  family condition:** a hairline bracket at
  24.2306185899 (two trials straddle the shell), a
  saturating response at 24.2486185899 (the box
  reaches −15 of −74), and the flank cluster (a
  near-feasible joint state exists at f64 — pass 1's
  endpoint — but was not adopted under the
  registered rule and is not banked).
- **The member's audit defence is untouched** by
  everything the campaign did (§6).

THE PRICED SUCCESSOR (from this phase's measured
rates; not charged here): a remnant campaign in
kill-form — one warm-started cluster pass seeded
from pass 1's banked endpoint (~9,000 screens); a
bracket-refinement solve at 24.2306185899 seeded
from its two banked trials (~2,000 screens); a
widened-box or split-write scoping at 24.2486185899
(~3,000 screens); re-verification of the affected
points (~600 refined); the recount on any changed
set (11,389 screens + 7 audits) — approximately
{9 audits / 26,000 screens / 600 refined}. The
alternatives named on 1154's memo (interval-spanning
widths; a continuum certificate for the window)
stand as posed there, behind this cheaper front.

The repaired member does NOT bank as successor
candidate. The final write set is banked as this
campaign's record object (p1156_writes.json).

## 8. Incidents

- **I-1156-1 (machinery smoke test).** Before the
  main pass, repair_centre was exercised once at
  24.2156185899 inline (273 screens, charged, no
  record banked). The main pass re-searched the
  centre from the same seed and adopted the
  identical outcome (its start/final scores match
  the smoke run's). Disclosed here; no bar touched.
- **I-1156-2 (the second-pass gate).** The family
  module's 'second' mode carried a hard-coded
  26,000-screen projection gate written before the
  cluster ran; applied mechanically it would have
  skipped the registered second passes even though
  the registration's own §4 projection — recomputed
  with the cluster complete — affords them (projected
  total ≈ 46,500 of the 60,000 cap). The passes were
  run under the registration's test by
  p1156_family2.py, whose header states the
  discrepancy. The cap guard itself was never
  approached.
- **I-1156-3 (family process killed).** The family
  process received SIGTERM after the verify-centre
  dump and before the second pass and the family
  audit charge. No reads were lost (every centre was
  banked on completion; the spend file is
  continuous); the second pass and the audit were
  completed by the recovery driver of I-1156-2.
- **I-1156-4 (disk quota + a second SIGTERM during
  verification).** The first verification run died on
  EDQUOT ("Disk quota exceeded") creating its log —
  the workspace sits at its quota edge (249G in
  ~/workspace; the device itself had 35G free; the
  big closed phases' work arrays are already
  zstd-compressed under the standing disk rule, and
  the in-scope uncompressed remainder is small). The
  pressure proved transient (a 32 MB test write
  succeeded minutes later) and the run was resumed;
  a SIGTERM then interrupted the resumed run during
  the probes table (72/76 banked). A final resume
  banked the 4 missing probes (24.2549, 24.2551,
  24.25620929495, 24.25640929495). Consequences, all
  in the spend file: some points were charged in a
  run whose banking was interrupted and were charged
  again on resume (total refined 3,391 against the
  3,250 a single clean pass would have charged), and
  the resume re-charged the lattice/midpoints
  table-completion audits (audits 18 total against
  ~14 projected). No deciding read was lost or
  double-counted in any table: each table's banked
  rows are single reads, verified complete at
  25/24/76 before the bars were evaluated. Flagged
  for the parent: the quota edge is a standing risk
  to long runs; the offload lever is the real fix
  and is the parent's automation's call.
- **I-1156-5 (cluster gate granularity).** Each
  cluster pass spent 9,882 screens against its
  9,000-screen budget gate: the DE's budget callback
  fires per generation, and the last generation
  (99 candidates × 9 points = 891) overshoots. The
  phase cap guard — the hard guard of entry 2217 —
  was never approached (peak 45,349 of 60,000).
- **I-1156-6 (inherited RuntimeWarning).** The
  phase752 log warning appears throughout, as in
  every phase of this lineage; the diff-0.0 entry
  controls are the standing evidence it touches no
  deciding read.

## 9. Records

- Registration: `p1156_registration.md`
- Entry controls: `p1156_entry_controls.json`
  (pass at diff 0.0)
- Family repair: `p1156_family_repair.json`
  (14 adopted, 1 already feasible, 2 failed)
- Cluster: `p1156_cluster.json` (2 passes, not
  adopted; endpoints banked)
- Assembly sweep: `p1156_assembly_f64.json`
- Verification: `p1156_verification_lattice.json`,
  `p1156_verification_midpoints.json`,
  `p1156_verification_probes.json` (125 points)
- Recount: `p1156_recount.json` (guard pass)
- Final write set (record object):
  `p1156_writes.json` — 152 writes
- Verdict: `p1156_verdict.json` — **J3 FAIL**
  (remnant 9 points, worst −74.08, over the
  registered J2 bar; recount guard clean)
- Spend (append-only): `p1156_spend.jsonl` — final
  cumulative {18 audits / 45,349 screens / 3,391
  refined} vs caps {30 / 60,000 / 6,000}.
- The ledger was not touched by this phase.
