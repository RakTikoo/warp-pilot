# Phase 1114 — THE β-GLOBAL F17 FATTENING — memo

Charge: ledger entry 2189. Caps 115 audits / 32,000 screens /
4,300 refined. Object: 1105's standing descent path
(`phase1105/results/p1105_path.json`, 156 writes, QS record
28/28). Registration: `p1114_registration.md` (filed before
any deciding read; copy in `work/`).

## VERDICT: F3 (construction branch)

The construction closed SHORT: batch 1's β-global fattening
landed in full, batch 2's broke the attaining radius across
its whole sweep and could not be repaired inside the
registered rounds, batch 3 landed its own pose but inherited
batch 2's damage inside its sweep set. Per the registered
flow the probes (stage 2) and the QS re-verification
(stage 3) did not run. **The fattened path is NOT banked;
1105's path stands as the standing descent path.** The
working path of the attempt (180 writes) is preserved at
`p1114_path_working.json`. F17 stands NOT cleared on any
banked path. The T = 10.15808 rung is not priced (an
F1-only item).

Spend: **20 audits / 5,912 screens / 136 refined** against
caps 115 / 32,000 / 4,300.

## Stage 0 — entry controls, ALL PASS (16 / 1,645 / 106)

- EC-1114-PATH: 1105's path and QS record reproduced
  (28 records, all debt 0, Tier_M_nonvac identical).
- EC-1114-T15.872 / EC-1114-T12.6976: 1105's banked probes
  reproduced canon-equal (T = 15.872 debt 5 = cluster C's
  banked set exactly; T = 12.6976 debt 23 = F17's 5 +
  C's 18 exactly).
- EC-1114-F17SET: the F17 set extracted from
  `p1105_probes.json` (5 triples, all direction 17,
  im > 0, qs_mm > 0).
- EC-1114-ECB: 1104's carrier re-verified at all 5 points —
  DEV share EXACTLY 1.0 in the tele / leave-one-out /
  alone forms; EMPTY mm == banked qs_mm (diff 0.0);
  FULL bad at all 5; LOO_DEV clean at all 5; the fresh
  FULL im quintet EXACTLY 1104's values (0.0637088944 /
  0.0890307616 / 0.1156531321 / 0.1118648404 /
  0.0825584554 — stronger than the registered comparison
  bar).
- EC-1114-CENSUS (charge item (d)): 18 write families
  enumerated on the registration's face. The 1092 family
  (indices 140–155, segment [1.075, 1.125], centres
  {24.1156, 24.1406, 24.1510, 24.1656}) reads amplitude
  EXACTLY 0.0 at β = 1.04077 and EXACTLY 1.0 at β = 1.25;
  batch 1's segment already carries 4 writes (indices
  136–139, centre 24.3156185899); batch-1 segment ramp
  at β = 1.0 is 0.04677384849358488. Touch sets
  re-derived from the census, identical to the
  registration's.
- EC-1114-FAIL1112 (charge item (c)): 1112's unbanked
  172-write working path re-audited at β = 1.0 through
  `audit_instant_true992`: debt EXACTLY 78,
  Tier_M_nonvac EXACTLY −0.031910982063499,
  reposed_ok False — 1112's failure reproduced as a
  control, not asserted.

## Stage 1a — the lift model (identical to 1112's)

IC-L1 / IC-L2 max diffs 0.0 / 0.0 at all 5 points.

| point | λ* | frozen qs_mm | M* |
|---|---|---|---|
| u0.3, r24.1406185899 | 0.96875 | 3.8891801671165675e-06 | 8.029275183724527e-06 |
| u0.3, r24.150973929 | 0.9375 | 3.851358777781895e-06 | 8.216232059268042e-06 |
| u0.3, r24.1656185899 | 0.9375 | 3.79803846923813e-06 | 8.10248206770801e-06 |
| u0.5, r23.850973929 | 0.9375 | 4.886817737055959e-06 | 1.0425211172386046e-05 |
| u0.6, r23.850973929 | 0.96875 | 4.831003613683859e-06 | 9.973684879863452e-06 |

## Stage 1b — the construction, batch by batch

Floors before (frozen dir-17 margin at the attaining
radii, 1105's path): batch 1's radii read 3.80e-06 …
3.89e-06 across the low sweep (β ≤ 1.07), rising through
the 1092 family's fat floors above β = 1.08 (0.0088 at
1.08, 1.445–1.451 at β ≥ 1.125), n_bad 0 everywhere;
r = 23.850973929 reads 4.73e-06 … 4.94e-06 across its
sweeps, n_bad 0 everywhere.

**Batch 1 (β_j = 1.04077; radii 24.1406185899 /
24.150973929 / 24.1656185899) — LANDED.** Preliminary
solve exact (cluster residual 5.55e-17, width 0.006);
the predicted sweep over the 13 non-design pose instants
read ZERO failures — this round's searched perturbation
is ramp-tame, unlike 1112's. IC-J1 (the pose's load-
bearing identity): max |ΔA| = 2.220446049250313e-16
≤ 1e-9, PASS. Joint solve: 12 writes, per-β assembled
residuals ≤ 5.68e-14 at all 14 pose instants. Swept
acceptance: PASS at all 28 grid β (mm_dir17 ≥ M* and
n_bad = 0 at all three radii at every β; TD stat clean),
shortfall 0.0. **The β-global pose, as a form, works:
batch 1 is the proof of form.**

**Batch 2 (β_j = 1.125; radius 23.850973929) — BROKE.**
Preliminary solve exact at β_j (residual 0.0), but the
predicted sweep exposed a failure genus 1112 never had
to face: at the ramp instants β = 1.08 / 1.09 / 1.1 the
preliminary writes break OTHER directions at the radius
(n_bad 25 / 21 / 13; the dir-17 margins there were
already +0.0081 / +0.0821 and −9.56e-06). The correction
searches at those instants each returned a feasible
state (verify worst margins +1.138 / +0.861 / +0.447) —
but they are the lineage scan's MAXIMISING points, with
jet components to ±79, and they are mutually
inconsistent as demands on one write set: divided by
their ramp factors (0.028 / 0.146 / 0.5) they ask one Δ
for three different far-away states. The stacked joint
solve's per-β residuals were 78.99 / 54.35 / 65.88 at
the ramp instants and 10.62 at β_j and the fully-on
instants; the committed least-squares compromise broke
the radius at EVERY sweep β (acceptance shortfall
178.0; n_bad 9–21 at all 12 sweep β, including n_bad 9
at the design instant itself, where the dir-17 margin
reads +0.2569 — the failure is the all-directions
count, not the F17 margin).

**Batch 3 (β_j = 1.1706400000000001; radius
23.850973929) — POSE LANDED, ACCEPTANCE INHERITED
BATCH 2's DAMAGE.** Posed on the damaged path (recount
debt 13 at β_j), its preliminary solve was exact
(5.2e-18) and its joint pose exact (per-β residuals
≤ 1.4e-14; IC-J1 0.0). Its only predicted failure was
the inherited (1.125, 23.85) damage; the correction
search at that instant was INFEASIBLE (no feasible
state found at the damaged instant by the single-radius
scan), so the target there fell back to no-change. Its
swept acceptance fails at exactly that one point
(β = 1.125, n_bad 9, shortfall 9.0) — batch 3's segment
touches β = 1.125 at ramp 0.0066 and cannot carry a
repair there.

**The renewal — VOID as implemented (incident
I-1114-3), and unable to land the batch in any case.**
The renewal's β_j hold targets were implemented as the
current path's own jets at β_j rather than the round's
original searched targets (registration §4); for a
batch whose design instant is itself damaged that hold
is the damaged state, so with the three ramp-instant
correction searches infeasible on the damaged path the
stacked rhs was identically zero and the committed
correction is the zero write set (θ_max 0.0). The
registered renewal was therefore not run. It is not
re-run, because two independent reasons — one measured,
one exact — show it could not have landed batch 2:
(i) batch 2's acceptance also requires the ramp
instants 1.08 / 1.09 / 1.1, where the searches found
no feasible state at the attaining radius on the
damaged path (measured, recorded as
correction-infeasible); (ii) batch 2's segment ramp is
identically 1 on [1.125, 1.25] and the profile map A
is β-independent (IC-J1), so no write on that segment
can move the β = 1.125 jets at r = 23.850973929
without moving the β = 1.25 jets identically — the
design-instant repair is segment-flatness-blocked.
A repair must be posed on a segment that separates
1.125 from 1.25, or jointly with batch 3's writes.

Final acceptance: batch 1 PASS (shortfall 0.0);
batch 2 FAIL (4 failures, shortfall 69.0 — the ramp
instants and β = 1.125, all n_bad-type at fat dir-17
margins +0.00075 … +0.257); batch 3 FAIL (1 failure,
shortfall 9.0 — the inherited (1.125, 23.85) point).
Disposition: short. Working path: 180 writes
(156 + 12 + 4 + 4 + 4 zero-amplitude renewal writes),
dirty at all 28 grid β, NOT banked.

## Is the β-global pose itself the wall? NO.

Batch 1 and batch 3's poses both landed exactly
(joint residuals ≤ 5.7e-14) and batch 1's full swept
acceptance is green. The wall is the CORRECTION stage
for n_bad-type ramp failures, in two parts: (1) the
lineage's maximising searches return far, mutually
inconsistent targets for an exact stacked solve —
harmless at a single design instant (1112/1092, where
the overshoot is in the safe direction and the solve
is exact there), fatal when several ramp instants
must be satisfied at once; (2) once a radius is
damaged at an instant, the single-radius scan may
find no feasible state there at all (correction
searches infeasible at (1.125) in round 2 and at all
three ramp instants in the renewal) — the correction
machinery has no feasible point to aim at precisely
where the damage is.

## Cluster C — disposition honoured

Not a target; not read beyond the stage-0 controls,
which reproduced its banked sets on 1105's path
canon-equal (5 triples at T = 15.872; 18 triples at
T = 12.6976). PROMOTED not fired (no new anchor read
this phase; the last read, 1.864e-14 against the
1e-12 bar, stands).

## Incidents

- **I-1114-1 (envelope / guard wiring).** The as-filed
  envelope projection totalled 32,068 screens against
  the 32,000 cap (every stage priced at the top of its
  range simultaneously) and the round guard applied
  the reserve guard to the 5,600-screen worst-case
  round bound, stopping the first construction run
  with zero rounds posed (spend at the stop
  16 / 1,790 / 106). Repaired under registration §5's
  re-pricing rule: the envelope was re-issued with
  both arithmetics shown (re-priced projection
  31,468, fits) and the reserve guard now binds the
  measured per-round rate (1,900; 1112's stage-1b
  actuals), every search remaining reserve-polled
  individually. The first run's margins_before spend
  stayed in the append-only ledger and was charged
  again on the re-run. Recorded on
  `p1114_envelope.json` and in the construction
  record.
- **I-1114-2 (service restart).** A service restart
  SIGTERM-killed the stage-1 process mid-round-1,
  after batch 2's preliminary solve and predicted
  sweep. Banked state intact (round 0 complete, all
  preliminary searches banked, spend 18 / 3,969 / 119
  at the kill); the stage resumed under its
  restart-safe form and reproduced the predicted
  sweep deterministically (3 pose failures).
- **I-1114-3 (the renewal's β_j hold).** See above:
  the renewal's hold targets were the current jets,
  not the round's original searched targets; the
  renewal is recorded VOID on the construction
  record's face, with the two reasons it could not
  have landed the batch.

## Successor (priced, not charged)

**The stacked FEASIBILITY pose.** Replace the
correction stage's exact target-matching with an
inequality form over the same stacked system: per
pose instant, the attaining radii's margins (all
directions, Type-I included) enter as inequality
constraints (margin ≥ M* on direction 17, margin ≥ 0
and im ≤ 0 on the rest) and the solve minimises
total violation (a least-violation QP over the
stacked A, whose β-independence is now measured,
IC-J1 ≤ 2.2e-16); searched states are used only as
β_j anchors and as feasibility witnesses, never as
exact targets at ramp instants. Batch 2 is re-posed
first (its preliminary solve was exact and its
β_j state was feasible before the compromise);
batch 3 follows on the repaired path; batch 1's
landed writes are held. A repair batch on a segment
separating 1.125 from 1.25 (e.g. [1.05, 1.20]) is
posed in the same run for the design-instant damage
if the feasibility pose leaves it. Priced at
~70 audits / 22,000 screens / 3,200 refined by this
phase's measured rates (the whole construction here
cost 4 audits / 4,267 screens / 30 refined; the
successor's price is dominated by the feasibility
solver's iterations and the full swept re-reads).
The alternative genus — preventing ramp damage by
posing the preliminary solve itself against the
ramp instants (a ramp-tame preliminary for batch 2
was not found by the β_j-only solve) — is subsumed:
the feasibility pose IS the preliminary solve posed
against every instant at once.

## Files

- `p1114_registration.md` — the registration with
  each batch's touch set (also `work/`).
- `p1114_stage0.json` / `p1114_stage0.log` — entry
  controls.
- `p1114_liftmodel.json` — the lift model.
- `p1114_envelope.json` — the envelope test, as filed
  and as re-issued (I-1114-1).
- `p1114_construction.json` — the construction record
  (rounds, searches, acceptances, incidents
  I-1114-1/2/3, the void renewal).
- `p1114_path_working.json` — the unbanked 180-write
  working path.
- `p1114_probes.json` — stage 2's skip record.
- `p1114_verdict.json` — the verdict record (F3,
  construction branch).
- `p1114_spend.jsonl` + `p1114_spend_qs.json` — the
  append-only spend record and its QS mirror.
- No `p1114_path.json`: the fattened path did not
  bank. No QS record: stage 3 was refused by the
  registered flow.
