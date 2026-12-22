# Phase 1250 — Memo: the adoption audit of the combined object (BREP + 1249's four DISP cures)

**VERDICT: K2 FAIL.** BREP stands as the successor candidate; BREP2 does not
bank; 1249's write set remains a record candidate with the failure anatomised
below. The audit fails on two independent registered clauses — one inherited
from BREP itself and write-independent, one caused by the writes' own
interiors. Every other limb passes, several at diff 0.0.

Registration: `p1250_registration.md` (entry 2441), plan and charge table
banked before any read: `p1250_plan.json`. Spend **{9 audits / 14,643 screens
/ 4,708 refined}** vs caps {60 / 400,000 / 12,000} — inside on every axis,
guards hard throughout, no pickle.

## Entry controls — EC-OBJECT PASS at diff 0.0, both limbs

EC-STACK banked (python 3.12.3, numpy 2.5.5, scipy 1.18.1, sympy 1.14.0,
mpmath 1.3.0; deciding route dps 30). Spend-file ownership verified as this
phase's own before the first charge.

- **(a)** The combined assembly (BREP's 148 writes + the four cure sets'
  16 writes, verbatim from 1249's banked guard-write files) reproduces
  1249's deciding reads at the four radii: 8 radius-beta records, every
  per-dir scalar field and block string exact, worst_D3n / worst_dir /
  n_neg / typeI_radius exact — **0 diffs**, margins included.
- **(b)** At four sample radii outside the writes' reach (2.55,
  9.4906185899, 24.2171185899, 24.25480929495), both betas, 26 dirs, the
  combined and bare-BREP builders read identically on every scalar field
  and on That_f — **0 diffs**.

## The recount — seven rungs perfect; the window rung totals 6, identically on BREP

965's uniform form (exact_at_radius980 over the 1,627 extended radii):

| rung | combined | comparator |
|---|---|---|
| 0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0 | **0** | 0 (1158 banked) |
| 1.045 | **6** | 6 (in-phase BREP baseline) |

Per-radius row diffs vs the comparators: **zero at all 8 rungs** — all
fields (n_bad, min_margins_f64, flagged, mp_bad, crash_dependent), 1,627
radii per rung. The section-8 guard in 1158's form: 0 n_bad diffs at both
scopes (gate β = 0.1363, beta1 β = 1.0). Margin keys (charge iv): **zero
decreases anywhere** — no per-radius decrease at any rung, no global
class-(ii) key decreased; there are no row diffs at all, so there is
nothing inside the four neighbourhoods to restate.

The β = 1.045 total of 6 lives in exactly two rows, identical on both
objects: `lat:17.4656185899` (n_bad 2, mp_bad 2) and `lat:17.6156185899`
(n_bad 4, mp_bad 4), at r ≈ 17.47 / 17.62 — far outside the writes' reach,
a pre-existing feature of BREP at the window rung in this form. BREP's
banked 0/0 covers the seven rungs; its full-lattice 1.045 recount had never
been run before this audit (its 1.045 standing was the window acceptance
set, re-verified clean below). Those baseline rows are banked here
(`p1250_recount_brep1045.json`) as a new fact about BREP itself.

**Bar discipline:** K1 as registered requires totals 0 at every rung. The
1.045 total is 6. The bar was not amended after the number was seen, so
this clause fails as written — with the anatomy on the record that the
failure is BREP-inherited and write-independent (diff 0.0 against the
same-route baseline). Whether the window rung should be re-posed against
the BREP baseline rather than against 0 is the parent's call, not this
audit's.

## The acceptance set — window clean; the DISP interiors fail 72/72

**Window limb: PASS.** All 11 arm_b states at β = 1.045 reproduce 1158's
banked final-eval states exactly (n_neg, typeI_radius, feasible,
min_margin at diff 0.0) on the combined object.

**DISP-interior limb: FAIL — 72 of 72 points bad at deciding (mp)
strength** (9 offsets × 2 betas × 4 writes; a point is bad iff any dir is
non-Type-I, has D3n < 0, or has min_margin < 0):

- **At the four target radii themselves:** Type-I is restored (worst D3n
  = 1249's cured values +169.4 / +315.1 / +143.3 / +169.6, reproduced at
  diff 0.0), but **all 26 dirs violate the margins at O(100)** —
  min_margin −108.84 / −163.16 / −136.30 / −108.86 (β = 1.045). The DISP
  cure is a discriminant cure, not an EC cure.
- **Dust writes** (24.2036185899, 24.2126185899): all 18 points each are
  margin-only bad (worst margins ≈ −110.5), worst D3n +2.1e-07 — Type-I
  throughout the support, EC-violating throughout the support.
- **Flux writes** (24.2066185899, 24.2096185899): 12–14 of 18 points each
  remain **non-Type-I inside the support** (worst D3n −7,592.5 /
  −7,850.9); the rest are margin-only bad (worst ≈ −165.7 / −138.5).

**Attribution** (the same 72 points read on bare BREP, charged and banked
as `p1250_acceptance_brep.json`): BREP is bad at 60/72 points, in the
background's own character — non-Type-I throughout the flux supports
(18/18 each, worst D3n −10,086.9 at the centre), hairline at the dust
supports (24.2036: only 6/18 bad, D3n ~ −1e-10 with margins +2.4e-06).
The writes raise the bad count 60 → 72 and change its kind: from the
background's non-Type-I disease to O(100) margin violations of the writes'
own making. This is the carrier family's interior signature (1184/1186:
a carrier lifts D at its centre and violates m in its interior), in the
DISP form, caught by the acceptance-set rule (entry 2248) exactly as
charge (iii) posed it — 1249's guards covered the window and the recount,
not these interiors.

## On 1249's standing

1249's K1 is not impugned on its own registered bars: its cure criterion
was worst-dir D3n ≥ 0 at both betas plus its guards, and both are
re-verified here at diff 0.0. The margin failure at the cured radii was
present in 1249's banked records all along (EC-OBJECT-a reproduced the
margins exactly); it sat outside 1249's registered deciding quantities.
What this audit adds is the reading that decides adoption — and on that
reading the cure does not carry.

## Incidents

- **I-1250-1** — the acceptance driver's first launch crashed at DISP
  point 25 (ValueError: min() over an empty margin set — at a strongly
  non-Type-I point every dir's margin is None). Fixed (None-safe
  summary), relaunched resumable from the 24 banked points; the crashed
  point's 26 refined were re-charged on relaunch. The refined total
  reconciles exactly: 624 EC + 28 recount adjudications + 286 window +
  1,898 DISP (incl. the 26 re-charged) + 1,872 baseline = 4,708. No
  deciding read lost or altered.
- The inherited p752 RuntimeWarning appears in driver logs, as throughout
  the lineage; no deciding read affected (the diff-0.0 entry controls are
  the standing evidence).

## What remains

- BREP stands as the successor candidate, its banked standings untouched
  (seven-rung recount 0/0 and the window acceptance set both re-verified
  on the combined object at diff 0.0 — which also re-verifies them for
  BREP wherever the writes have no reach, i.e. everywhere the recount and
  window limbs read).
- The combined object is a record candidate. A successor adoption would
  need a write form whose support interior is EC-clean at mp, not only
  whose centre discriminant flips — the same wall the carrier family met
  at 1184–1186, now measured for the DISP form.
- The two β = 1.045 recount rows at r ≈ 17.47 / 17.62 are a BREP fact
  banked by this audit, outside the adoption question; they do not touch
  BREP's banked standings, which were never claimed at that scope.
- The continuum defence was not part of this audit and is not implied by
  any outcome. BREP, the combined object and 982's member remain **NOT
  FTL-legal**.

Records: `p1250_plan.json`, `p1250_entry_controls.json`,
`p1250_recount.json`, `p1250_recount_brep1045.json`,
`p1250_recount_compare.json`, `p1250_acceptance.json`,
`p1250_acceptance_brep.json`, `p1250_verdict.json`,
`p1250_spend.jsonl`.
