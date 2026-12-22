# Phase 1157 — The Remnant Kill-Form

**VERDICT: K2 FAIL. Two of the three remnant shapes
are CURED outright — the bracket centre and the
saturating centre both adopted at mp with deep probe
margins — and the recount guard is CLEAN. But the
flank cluster's warm start returned its own seed: the
joint DE, given a second full budget from pass 1's
near-feasible endpoint, found no improving candidate
at all. The remnant stands at 5 points (from 9),
worst −39.14, which fails the K1p bar (≤ 4 points,
worst ≥ −5.0) on both limbs. The final set does not
bank as successor candidate (that is K1's
consequence); it is banked as the phase record, a
strict improvement on 1156's set at the four cured
points and identical everywhere else.**

Charged at ledger entry 2251, on the priced successor
of phase 1156's memo §7 (entry 2250). Registration:
`phase1157/results/p1157_registration.md` (filed
before any phase-1157 spend). Spend: **{13 audits /
24,631 screens / 598 refined}** against caps
**{15 / 40,000 / 1,500}** — inside on every axis; no
guard stopped or softened; no pickle anywhere.

---

## 1. Entry controls — pass at diff 0.0

EC-1157: 1156's final verification reproduced through
this phase's route on the 1156 final set at the 9
remnant points plus two repaired-clean points
(24.2156185899, 24.2155185899) — all 26 directions,
every recorded field, 0 mismatches. 286 refined, as
registered. The remnant values reproduce exactly:
probes −74.08337491445552 / −74.04791034808783
(saturation), −37.31468913791144 / −37.27218986834097
(bracket), −39.04504657848868 / −39.13769981269235,
−19.41182631373656 / −19.465422059510896 and the flank
−21.81632348507172 (cluster).

## 2. Warm start — the seed is a local optimum

The seed control passed at diff 0.0: the 9-point f64
read of 1156 pass 1's banked endpoint, re-based on the
1156 final set, reproduces pass 1's final scores
exactly (objective 886.807039851467). The warm DE —
1156's normalised objective verbatim, box re-centred
on the seed at ±50 × PROBE_STEPS, budget gate 9,000 —
spent 9,882 screens (gate granularity, I-1157-1) and
returned **the seed itself** as its endpoint: final
objective 886.807039851467, the same four shallow
infeasibilities (flank −3.982878034743724; centres
24.2546185899 −0.006126021730921027, 24.255
−0.0658652860881225; probe 24.2551
−0.037285564718232245), all 9 points Type-I, 5/9
feasible. No candidate in the warm box beat the seed.

Measured anatomy: pass 1's endpoint is a local optimum
of the registered DE form at the registered box. The
warm start neither improves nor displaces — the same
instrument behaviour as the cold passes, now measured
from the best known point of the cluster. Under the
adoption rule (all-9-feasible on true reads) nothing
was adopted; the cluster stands at its 1156 state, and
its five points are the whole surviving remnant. The
near-feasible state remains in the record
(`p1156_cluster.json` passes[0], re-verified as a seed
here) but is not the set's state.

## 3. Bracket at 24.2306185899 — cured, off-segment

Both trials re-read at f64 on this phase's base
(trial A centre +6.979e-05; trial B centre
−0.000156656 — their banked values). The segment scan
(41 points, A + t(B − A)) found **no feasible t**:
centre feasibility needs t ≲ 0.31 while probe
feasibility needs t ≳ 0.73, and the scan's best point
(t = 0.75, objective −16725.512) is still infeasible
at the centre. The feasible shell does not intersect
the trial segment.

The registered fallback — a local DE in the box
[min(A,B) − 25 steps, max(A,B) + 25 steps] per key,
seeded at the scan's best point — found an
all-3-feasible state in **270 screens**. Mp acceptance
passed, and the §7 re-verification on the final set
confirms: centre min_margin +0.00010215831669571809,
probes +1.42161893234279 / +1.536737592716598, Type-I
at all three points. **Adopted.**

## 4. Saturation at 24.2486185899 — cured; it was the box

WIDENED BOX (±150 × PROBE_STEPS around the standing
pert, seeded from 1156's pass-2 best trial): the DE
feasibility early-stop fired at **267 screens** with
the probes at +18.75/+18.46 (f64). Mp confirmation
passed and the re-verification on the final set
confirms: centre +4.155678011423678e-05, probes
+18.751603496214877 / +18.460411453166653, Type-I at
all three points. **Adopted.**

Measured anatomy: the "saturation" of 1156 was the
registered ±50-step box, not the centre's response.
Inside that box the probes stall at ≈ −15; at three
times the box width the centre is feasible with deep
probe margins almost immediately. The response was
never saturated — the search radius was.

SPLIT WRITE (two half-width writes at c ± 0.00005,
22 keys, jet-matched seed): after 2,664 screens the
probes stand at +4.606527108342732 / −8.07949176339638
(f64) — the split form moves the left probe positive
but not the right. Not feasible, not adopted, and moot
given the widened cure. As scoping, the split form is
measured weaker than the widened box at this centre.

## 5. Re-verification and the recount guard

The final set (152 writes; bracket and saturation
centres swapped to the adopted perts; cluster at its
1156 state; `p1157_writes.json`) was re-read at mp at
the 6 points any adopted change touches — all clean
(§3, §4). Every other acceptance point is carried at
its 1156 banked mp value under the invariance rule
(the changed supports reach no other acceptance point;
EC-1157 verified the route at diff 0.0). The full
acceptance set on the final set is therefore clean at
mp **except the cluster's five standing points**.

RECOUNT — CLEAN: the final set in 965's uniform
recount form, both scopes, all seven rungs, against
1154's banked bare rows (= 982's standing): totals 0
at every rung; zero per-radius n_bad diffs at both
scopes; class-(ii) global min-margin keys not
decreased at any rung; zero mp adjudications fired.
The two cures cost the member's audit defence nothing.

## 6. Verdict and what it decides

**K2 FAIL** (registration §8): the remnant (5 points,
worst −39.13769981269235) is not 0, so not K1; it
exceeds the K1p bar on both limbs (5 > 4 points;
−39.14 < −5.0), so not K1p. The guard did not trip —
the failure limb is the cluster alone.

What this decides, separated:
- **The bracket shape is closed by cure.** The shell
  is real but off-segment; a local solve seeded from
  the segment finds it at once. Straddle-and-refine
  works when the refinement is allowed off the segment.
- **The saturation shape is closed by cure, and its
  name is retired:** the measured object was a
  box-width artefact. At this window, a repair that
  stalls inside its box should be re-read as a box
  measurement before it is read as a response
  measurement.
- **The cluster shape survives every DE form thrown
  at it** — mis-scaled (1155), normalised cold ×2
  (1156), normalised warm (1157). Its near-feasible
  state (all-9 Type-I, worst −3.98 at the flank) is a
  local optimum of the joint DE form; the remaining
  infeasibility is concentrated at the flank point,
  whose SEC break the joint solve shrinks by an order
  of magnitude and then cannot remove. Per entry
  2251's K2 clause, the remnant genus closes for this
  write family at this window; the 1154-memo
  alternatives (interval-spanning widths as their own
  kill-test; a continuum certificate for the window as
  a different instrument) are the posed successors,
  from this anatomy: whatever attacks the flank point
  next must either span the T3 pair's shared interval
  with one write, or certify around it.

The repaired member does NOT bank as successor
candidate. The final write set is banked as this
phase's record object (`p1157_writes.json`).

## 7. Incidents

- **I-1157-1 (DE gate granularity).** Two stage gates
  were overshot by one DE generation each (warm 9,882
  vs 9,000; split 2,664 vs 2,500): the budget callback
  fires per generation, as in I-1156-5. The phase cap
  guard — the hard guard of entry 2217 — was never
  approached (peak 24,631 of 40,000 screens).
- **I-1157-2 (inherited RuntimeWarning).** The
  phase752 log warning appears throughout, as in every
  phase of this lineage; the diff-0.0 entry controls
  are the standing evidence it touches no deciding
  read.

## 8. Records

- Registration: `p1157_registration.md`
- Entry controls: `p1157_entry_controls.json`
  (pass at diff 0.0)
- Warm start: `p1157_warm.json` (seed control pass;
  not adopted — the DE returned the seed)
- Bracket: `p1157_bracket.json` (scan + local DE;
  adopted at mp)
- Saturation: `p1157_saturation.json` (widened box
  adopted at mp; split trial measured, not adopted)
- Re-verification: `p1157_reverification.json`
  (6 touched points, all clean at mp)
- Recount: `p1157_recount.json` (guard pass)
- Final write set (record object):
  `p1157_writes.json` — 152 writes
- Verdict: `p1157_verdict.json` — **K2 FAIL**
  (remnant 5 points, worst −39.14, all of the flank
  cluster; recount guard clean)
- Spend (append-only): `p1157_spend.jsonl` — final
  cumulative {13 audits / 24,631 screens / 598
  refined} vs caps {15 / 40,000 / 1,500}.
- The ledger was not touched by this phase.
