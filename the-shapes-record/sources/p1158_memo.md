# Phase 1158 — The Spanning-Write Kill-Test

**VERDICT: S1 PASS. The spanning write cures the
flank cluster outright. Replacing the T3 pair's two
overlapping narrow writes with ONE write spanning
their shared interval makes all 9 cluster points
feasible at mp — most with deep margins — and the
recount guard is CLEAN. The window's acceptance set
is fully clean at mp for the first time, and the
repaired member BANKS as the standing member's
successor candidate. The pose re-pose is posed as
successor (entry 2253's S1 clause).**

Charged at ledger entry 2253, on the anatomy of
phase 1157 (entry 2252). Registration:
`phase1158/results/p1158_registration.md` (filed
before any phase-1158 spend; §5's probe literals
were corrected to the computed values before spend —
see §7). Spend: **{8 audits / 21,926 screens / 754
refined}** against caps **{10 / 30,000 / 1,500}** —
inside on every axis; no guard stopped or softened;
no pickle anywhere.

---

## 1. Entry controls — pass at diff 0.0

EC-A: 1157's remnant table reproduced through this
phase's mp route on the 1157 final set at the 5
remnant points — every recorded field, 0 mismatches
(min margins −39.04504657848868 / −39.13769981269235
/ −19.41182631373656 / −19.465422059510896 /
−21.81632348507172). EC-B: the 886.8 endpoint state,
rebuilt on the 1157 base from 1156's banked cluster
record, reproduces passes[0]'s final scores at all 9
points and the summed objective 886.807039851467 —
diff 0.0. Cost {1 audit / 9 screens / 130 refined},
as registered.

## 2. Arm A — the polish stalls at the same optimum

The normalised sequential-linear polish, seeded at
the 886.8 endpoint: in each of two iterations the
forward-difference Jacobian (33 keys × 9 points) was
built and the LP solved at four trust radii
(R = 25, 12.5, 6.25, 3.125 steps). **Every LP step
degraded the true objective** — 761.404 / 742.586 /
852.477 / 874.895 against the seed's 886.807 — at
every radius, including the smallest. The LP's
predicted slacks (t from +0.019 to −0.128) do not
predict this surface's true response at the endpoint:
the linearisation mispredicts, the same refusal
shape measured at 1147/1149 for the segment LP,
here at a near-feasible point with shallow deficits.

The registered fallback (two consecutive
non-improving iterations) ran a reduced-key DE over
the 17 keys whose Jacobian column norms were
above the median, box ±25 steps, 4,203 screens: it
returned the seed itself (objective identical,
886.807039851467). The arm's output is therefore the
seed state. At mp (§5) the seed's cluster remnant is
4 points — {24.2546185899 −0.006126021724746476,
24.255 −0.06586528615665174, flank
−3.9828780391564576, probe 24.2551
−0.03728556471839753}, worst −3.98 — an S1p-class
state, not adopted (Arm B dominates it under the §6
preference).

CORRECTION TO REGISTRATION §1, on the face: §1
described the seed as meeting the S1p bar with
"remnant 2", counting only the original five remnant
points. The cluster-wide remnant on the seed is 4
points — the endpoint buys the four probes'
feasibility by spending the two centres' — as the
primary records (1156's cluster final_scores, this
phase's final evaluation) always showed. The S1p
bar (≤ 4 points, worst ≥ −5.0) is met either way;
the count is 4, not 2.

## 3. Arm B — the spanning write cures the cluster

The pair's 8 writes were removed and one write set
(4 profiles, 11 keys) placed at c* = 24.25480929495
with spec width W* = 0.00039070505 — support exactly
the pair's union [24.2544185899, 24.2552]. DE-1
(seeded from the endpoint's flank pert, box ±150
steps, 4,851 screens) ended at objective 1000.000
over the 11 acceptance points with **all 11 feasible
at f64**: centres +4.429 / +4.428, the pair's probes
+6.292 / +0.844 / +0.843 / +6.291, midpoints +1.038 /
+1.038, the spanning write's own half-support probes
+4.684 / +4.684 — and the flank point, the break's
home address, at min margin +2.2366671446669107e-05
with min_d3n 1.14e-26 (Type-I, hairline-positive;
the centres-deep convention's 2e-14 is the only
depth the state lacks, and it is not part of entry
2253's S1 bar). DE-2 did not run: the registration's
contingency was DE-1 ending infeasible (see I-1158-3).

Measured anatomy: **the pair's disease was the
overlap, not the interval.** Two narrow writes
0.00038 apart carry the bump×quadratic flank jet at
full strength into each other's interiors; one write
of ~2× the spec width over the same interval carries
~3.8× less flank curvature per unit centre jet, and
its own interior — read at its half-support probes
under entry 2248's rule — is clean by +4.68. The
spanning form does what the 1154 memo posed it to
do: it changes the flank structure itself.

## 4. Final evaluation at mp and the recount guard

Both arms' output states were re-read at mp on their
changed sets, with a guard ring (the adjacent mid
centres 24.2531185899, 24.25630929495) compared at
diff 0.0 against 1156's banked midpoints table —
0 mismatches for both arms (no arm reaches the
ring). Arm B's table confirms the f64 read at
deciding strength: all 9 cluster points feasible,
the flank at min margin +2.2366671446605732e-05 with
n_neg 0 in all 26 directions (the hairline f64 D3n
resolves non-negative at dps 30), both span probes
feasible. Under the §6 preference (S1 over S1p) the
spanning set was adopted and banked
(`p1158_writes.json`, 148 writes).

RECOUNT — CLEAN: the final set in 965's uniform
recount form, both scopes, all seven rungs, against
1154's banked bare rows (= 982's standing): totals 0
at every rung; zero per-radius n_bad diffs at both
scopes (gate 0, beta1 0); class-(ii) global
min-margin keys not decreased at any rung; zero mp
adjudications fired. The spanning replacement costs
the member's audit defence nothing.

With the cluster clean, the window's full acceptance
set (25 lattice + 24 midpoints + 76 probes, carried
at 1157's banked mp values outside the touched span
under the invariance rule, plus the spanning write's
2 probes) reads clean at mp at every point. **The
repaired member banks as the standing member's
successor candidate.**

## 5. Verdict and what it decides

**S1 PASS** (registration §8): an adopted state with
all 9 cluster points feasible at mp, the rest of the
acceptance set held, and the recount guard clean.
The remnant goes from 5 points (worst −39.14) to 0.

What this decides, separated:
- **The T3 remnant genus closes by cure, and its
  cause is named:** two overlapping narrow writes,
  not an infeasible demand. Every prior attack
  (normalised joint DE cold ×2, warm, SLP, reduced-
  key DE) searched INSIDE the two-write structure;
  the cure changed the structure. The endpoint that
  dominated three phases of search is a local
  optimum of every search form tried — and is
  irrelevant now: the spanning state dominates it on
  every cluster point by orders of magnitude.
- **The acceptance-set rule (entry 2248) is what
  made this phase's pass trustworthy:** the spanning
  write's own interior probes were inside its
  acceptance from the registration on, and they read
  +4.68 — the cure is not a new centre-solved,
  interior-broken object.
- **One hairline rides on the banked record's
  face:** the flank point's D3n is positive but
  dust-scale (f64 1.14e-26; mp n_neg 0 with min
  margin +2.24e-05). The flank is feasible, not
  deep. Any successor that perturbs the spanning
  write should re-read the flank first.
- The continuum certificate around the flank point
  (entry 2253's named successor instrument on S2) is
  NOT charged: S1's consequence governs — the pose
  re-pose on the repaired member is the posed
  successor.

## 6. Records

- Registration: `p1158_registration.md`
- Entry controls: `p1158_entry_controls.json`
  (EC-A + EC-B, pass at diff 0.0)
- Arm A: `p1158_arm_a.json` (SLP iterations, fallback
  DE; output = the seed state, S1p-class, not
  adopted)
- Arm B: `p1158_arm_b.json` (DE-1 adopted; DE-2 not
  run, §3/I-1158-3)
- Final evaluation: `p1158_final_eval.json` (mp
  tables for both arms, guard ring, preference)
- Recount: `p1158_recount.json` (guard pass)
- Final write set: `p1158_writes.json` — 148 writes
  (1157 set − the pair's 8 + the spanning set's 4)
- Verdict: `p1158_verdict.json` — **S1 PASS**
  (remnant 5 → 0; recount guard clean)
- Spend (append-only): `p1158_spend.jsonl` — final
  cumulative {8 audits / 21,926 screens / 754
  refined} vs caps {10 / 30,000 / 1,500}.
- The ledger was not touched by this phase.

## 7. Incidents

- **I-1158-1 (Arm A gate overshoot).** Arm A spent
  5,175 screens against its registered 5,000 arm
  gate: the fallback DE's Budget callback fires per
  generation (the I-1156-5 / I-1157-1 granularity).
  The phase cap guard — the hard guard of entry
  2217 — was never approached (peak cumulative
  21,926 of 30,000).
- **I-1158-2 (duplicate SLP iteration).** Because
  the best state never moved, iteration 2 of the
  polish rebuilt the identical Jacobian and repeated
  iteration 1's four attempts exactly (~660 screens)
  before the two-stale-iterations fallback trigger
  fired. A form observation, banked here: a polish
  whose state cannot move should trigger its
  fallback after ONE unimproved iteration.
- **I-1158-3 (DE-2 skip condition).** The Arm B
  driver's skip condition for DE-2 (DE-1 feasible
  AND centres-deep) was stricter than the
  registration's contingency (DE-1 infeasible).
  DE-1 ended feasible but not centres-deep, so the
  driver began DE-2; the coordinator halted the
  process at 106 DE-2 screens and finalised the arm
  record from DE-1 under the registration's terms.
  The 106 screens stand charged in the spend file.
  No deciding read was affected (DE-1's record was
  already banked; the final evaluation re-read the
  adopted state independently at mp).
- **I-1158-4 (recount transcription defect).** The
  first recount run crashed after rung β = 0.0 was
  banked: three `cumulative1157` references survived
  the sed transcription of 1157's driver (in print
  statements only). Fixed, and the resume-capable
  driver completed from the banked rows — no read
  was repeated or double-charged (rung 0.0's audit
  was charged exactly once, before the crash point;
  banked rows are skipped on resume).
- **I-1158-5 (inherited RuntimeWarning).** The
  phase752 log warning appears throughout, as in
  every phase of this lineage; the diff-0.0 entry
  controls are the standing evidence it touches no
  deciding read.
- **Registration §5 correction (pre-spend).** The
  spanning write's half-support probe literals as
  first drafted (24.254613967475 / 24.255004622425)
  were an arithmetic slip; the computed values
  (24.254613942425 / 24.255004647475) were written
  into the registration before any Arm B spend, and
  are the values the search and evaluation used.
