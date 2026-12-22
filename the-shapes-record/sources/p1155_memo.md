# Phase 1155 — The Interval Repair Kill-Test

**VERDICT: H2 FAIL. The interval fringe (A) yielded
completely — all 19 fringe midpoints flip Type-I at
deciding strength, and the new writes' own in-support
probes are clean. The flank cure (B) did not yield:
the registered joint solve moved the T3 cluster's
break around without removing it, and the acceptance
set's first look inside the supports shows the flank
point was a sample of one — 36 of the 38 probes of
the STARTING set's own writes carry negative margins
at deciding strength. Clauses (i), (ii), (v) hold;
(iii) and (iv) fail at the probes and the flank.**

Charged at ledger entry 2247, in the priced kill-form
of phase 1154's memo §6. Registration:
`phase1155/results/p1155_registration.md` (filed
before any phase-1155 spend; §8a addendum filed after
the search, before any verification spend). Spend:
**{5 audits / 27,784 screens / 2,600 refined}**
against caps **{10 / 30,000 / 3,000}** — inside on
every axis; no guard stopped or was softened; no
pickle anywhere.

---

## 1. Entry controls — all pass at diff 0.0

EC-1155-OFFSETS: 1154's stage-2 offsets table
reproduced at {24.25480929495 (the flank point, SEC
min_margin −21.81632348507172), 24.2141185899,
24.2471185899} × 26 directions through this phase's
mp route on the 1154 write set — 0 mismatches on
every recorded field. EC-1155-ACCEPT:
1154's β = 1.045 acceptance table reproduced at
{24.2486185899, 24.2036185899} × 26 — 0 mismatches.
130 refined, as registered.

## 2. The search (f64 instrument; mp decides)

**(A) The 19 fringe midpoints — all solved.** Per
point: an offset-centred DE (registration §5a) found
a centre-feasible 11-key pert at every midpoint on
the first or second attempt; the §5b probe check
then found what it was designed to find — every
centre-only solution breaks its own two probes
(margins −8…−45, the flank anatomy at every new
write) — and the §5b 3-point repair DE
{centre, c−0.0001, c+0.0001} cured all three points
jointly at 18 of 19 midpoints, and at the 19th
(24.25630929495) on the registered retry. Final
search state: 19/19 midpoints search-feasible with
their probes.

**(B1) The T3 joint solve — failed in a measured
shape.** Block 1's flank DE returned a pert whose
SEC at the flank point was unmoved (f64 min_margin
−21.8157 against the banked −21.8163): the §5c
objective as registered was mis-scaled — its
other-leg margin term (20·min(0,·)/1e-7 ≈ −3.94e8 at
the flank point's −1.97 legs) swamped its SEC term
(20·min(0,·)/1.0 ≈ −436) by ~6 orders of magnitude,
so the DE optimised the wrong leg (incident
I-1155-2; the flaw is in the registered form, and is
reported, not patched over). The Gauss–Seidel
amendments of blocks 2–4 then cured the flank point
incidentally — the centres' writes reach it — while
breaking both centres (f64 min margins −27.47 at
24.2546185899, −27.42 at 24.255, against feasible on
the 1154 set) and 4 of the 6 cluster probes. After
the registered 3 rounds the cluster stood at 6/9
infeasible (1154 state: 7/9 — the flank point plus
all 6 probes, the centres feasible): the break was
moved around the cluster, never removed. Per the
§8a addendum's reading of §5d, the failed solve's
amendments and flank write were NOT banked into the
revised set; the cluster stands at its 1154 state.

**(B2) The generic in-support disease — the
phase's central measurement.** The §5d assembly
sweep read every in-support probe of the starting
set for the first time. On the 1154 write set, the
lattice writes' probes are margin-broken nearly
everywhere: the §4 verification (mp) confirms **36
of 38 lattice-centre probes carry negative defined
margins** (−3.49…−74.08; only 24.2366185899's pair
is clean), all of them Type-I. The flank point of
1154's stage 2 was never an anomaly of the tight
cluster — it was the one in-support point 1154
happened to read. Every width-0.0002 bump×quadratic
write of this family exports a large spurious
second jet across its support interior (the
P·B2/w² flank term of p972's write_eval_ext), and
no phase before this one had an acceptance point
inside a support.

## 3. Assembly

The revised set (p1155_writes.json, 152 writes) =
1154's 76 writes + the 19 midpoint writes (76), the
T3 cluster at its 1154 state (§8a). The §5d f64
sweep of the full acceptance set on the assembled
builder showed 44 infeasible points: the 4 edge
radii and 3 excused midpoints (the edge disease,
carried), the flank point, and 36 probes — every
one of them a starting-set point; no point the
search touched was infeasible in the sweep.

## 4. Verification (mp, dps 30 — deciding)

95 points re-read (19 flipped midpoints + 76
probes; 2,470 refined); the 25 lattice radii, the
flank point, the clean midpoint and the 3 excused
midpoints carried their 1154 mp reads under the
registration §6 invariance computation (no adopted
write centre within 0.0002 + 1e-9 of them; asserted
per point in the verify run — the affected set came
out exactly as registered). Clause by clause:

- **(i) HOLD.** Every non-edge lattice radius
  Type-I (0 negative-D3n directions), no regression
  — carried values, identical by invariance. (The
  edge radii are governed by (v), as registered.)
- **(ii) HOLD — 19/19.** Every fringe midpoint
  reads 0 negative-D3n directions at mp. Shallowest
  flip: 24.2351185899 at min D3n +1.12e-14 (hairline,
  decided positive at dps 30); deepest
  +1.13e-08. Midpoint margins all positive
  (+1.7e-05…+9.0e-05).
- **(iii) FAIL.** The flank point's SEC margin is
  −21.81632348507172 (carried 1154 read; the cure
  did not bank, §2-B1). And 36 in-support probes
  carry negative defined margins (worst −74.08 at
  24.2485185899, −74.05 at 24.2487185899, −58.52 at
  24.2395185899) — all 36 are probes of the STARTING
  set's lattice writes. The 38 probes of the new
  midpoint writes are ALL clean (worst margin
  +0.713): the repair form, where it was applied,
  holds at deciding strength. No probe is
  non-Type-I anywhere (76/76 Type-I).
- **(iv) FAIL.** Negative defined margins in the
  acceptance set: the flank point and the same 36
  probes; nothing else (lattice 0, other midpoints
  0).
- **(v) HOLD.** The four edge radii are not
  worsened — carried identical (n_neg and margins
  equal to their 1154 values on every field).

H1 requires all five; H1p requires (iii) and (iv).
Both fail on (iii)/(iv) → **H2**.

## 5. The anatomy, A/B separated (as charged)

**(A) The interval fringe YIELDED.** The member's
fringe was a bad region in r (1154 §4A); it is now
closed at the midpoint grain at β = 1.045: 19/19
midpoints Type-I at deciding strength with positive
margins, by writes centred on the interval points
with the interval points inside the acceptance set —
the memo's priced form, working as priced. The same
form also repaired each new write's own support
interior (38/38 probes clean at mp). Point-solved,
interval-broken is cured at this grain for the
points this form was aimed at.

**(B) The flank cure DID NOT YIELD, in two layers.**
(B1) At the one coupled cluster, the registered
joint form failed by mis-scaling and by
displacement: the flank DE optimised the wrong leg
(§2), and the sequential amendments traded the
break between the flank point, the centres and the
probes without a feasible cluster state in 3
rounds. A genuinely joint 33-key solve of the
cluster — or a re-scaled objective — is a different
instrument than the one priced, and is named as
successor material below. (B2) The deeper layer is
not the cluster at all: the starting set's writes
break their own support interiors at 36 of 38
probes, a disease the kill-test's scope — priced
from 1154's single measured in-support point —
could not see. The measured shape is **response
present but acceptance-blind**: wherever a write's
acceptance set included its support interior (the
19 new writes), the repair succeeded at deciding
strength; wherever it never had (the 19 lattice
writes), the break sat unmeasured since 1153. The
flank point is the worst single address of a
family-wide condition, not a separate disease.

**What this decides.** The window at β = 1.045 is
clean at lattice + midpoint grain on the revised
member (clauses (i), (ii), (v)); it is NOT clean at
interval strength in the charge's full sense,
because the acceptance set now includes the support
interiors and they fail (iii)/(iv) at 36 points of
the starting set plus the flank point. Per entry
2247's H2 clause the interval genus closes for
centre-and-offset writes at this window **in the
form priced**; the anatomy poses the successors:

- *Family-wide in-support repair* (the form proven
  here, applied to the starting set): 3-point repair
  DEs at the 17 non-T3 lattice centres, priced from
  this phase's measured rates at ≈ {2 audits /
  12,000–15,000 screens / 2,470 refined for the
  re-verification}, plus the T3 cluster as a
  genuinely joint 33-key solve with a re-scaled SEC
  objective (≈ 9,000 screens at 9 points per
  evaluation). This is a campaign, not a kill-test.
- *The alternatives named on 1154's memo* stand
  as posed there: interval-spanning widths (w ~
  0.0016) as their own kill-test — a family whose
  flank jet is spread over the whole interval
  rather than concentrated at ±w/2 probes — and a
  continuum certificate for the window as a
  different instrument, not a bigger table.

The repaired member does NOT bank as successor
candidate (that consequence belongs to the full
form's pass, entry 2247). The revised write set is
banked as this phase's record object.

## 6. Incidents

- **I-1155-1 (coordinator interventions on the
  search, twice; efficiency only).** (a) The §5b
  repair DE as first coded let scipy's polish stage
  run past its budget callback (measured leak ≈ 700
  screens per point — the callback is not invoked
  during polish). The run was halted, the repair
  re-coded (polish off, box widened to ±50 ×
  PROBE_STEPS, maxiter 10), and relaunched from the
  banked records; both points the leak had failed
  (24.2201185899, 24.2231185899) then solved. (b)
  The DEs otherwise ran to their budget gates
  without early stop (~1,426 screens per point);
  feasibility early-stop callbacks were added at all
  three DE sites, cutting the per-point cost to
  ~100–640 screens and bringing the search inside
  its projection. Neither patch changed any bar,
  objective form, or acceptance read; affected
  points were re-searched from scratch and banked
  with their provenance. A pre-pass machinery smoke
  test at 24.2471185899 (1,000 screens, unbanked)
  is inside the spend file's early 'de'/'probe_*'
  lines; the point was re-searched in the main pass
  with the identical feasible outcome.
- **I-1155-2 (the §5c flank objective's
  mis-scaling).** Measured in §2-B1: the registered
  objective's other-leg term outweighed its SEC
  term ~10⁶:1 at the flank point, and the flank DE
  returned a pert with SEC unmoved. A registration-
  form defect, reported as anatomy; the corrected
  objective is successor material (§5), not an
  in-flight patch — by the time the failure shape
  was measured, the registered rounds were spent
  and the remaining screens (≈ 2,400) did not cover
  a re-registered solve plus its rounds.
- **I-1155-3 (registration addendum §8a).** The
  assembly reading for a failed T3 solve was stated
  on the registration's face after the search and
  before any verification spend, and applied as
  stated.
- **I-1155-4 (inherited RuntimeWarning).** The
  phase752 log warning appears throughout, as in
  every phase of this lineage; the diff-0.0 entry
  controls are the standing evidence it touches no
  deciding read.

## 7. Records

- Registration (+ §8a addendum):
  `p1155_registration.md`
- Entry controls: `p1155_entry_controls.json`
  (both controls pass at diff 0.0)
- Search: `p1155_search.json` (19/19 midpoints
  feasible; T3 record with all rounds)
- Assembly sweep: `p1155_assembly_f64.json`
- Verification: `p1155_verification_lattice.json`,
  `p1155_verification_midpoints.json`,
  `p1155_verification_probes.json`
- Revised write set (record object):
  `p1155_writes.json` — 152 writes
- Verdict: `p1155_verdict.json` — **H2 FAIL**
  (clauses i ✓, ii ✓ 19/19, iii ✗, iv ✗, v ✓)
- Spend (append-only): `p1155_spend.jsonl` — final
  cumulative {5 audits / 27,784 screens / 2,600
  refined} vs caps {10 / 30,000 / 3,000}.
- The ledger was not touched by this phase.
