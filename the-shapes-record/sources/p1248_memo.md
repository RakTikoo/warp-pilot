# Phase 1248 — Memo: the joined-profile clause re-read of the record as updated by 1245

**Verdict: K1 PASS — the re-read is complete and 1245's cure HOLDS at the
joined profile.** The full 1,636-knot re-read is banked; the updated record's
clause standing is restated exactly below. Stated as measured: the DEV
clause's only over-bar knot is cured (over-bar 1 → 0), the EOM clause
improves (over-bar 3 → 2), and the CONS counts do not move (the entry-2422
disposition stands, not re-opened). **The realisation record's residual
obstructions are now exactly two radii: 2.6000000000 and 2.7156185899.**

This was a measurement only: no fits, no substitutions, no record changes.
The CONS disposition (1231's joining-form settlement, entry 2422), the
continuum refusal, and Gate-69 clause (3) are untouched. **982's member and
BREP remain NOT FTL-legal at every outcome of this phase.**

## Object and route

The updated record is 1231's field record (`p1231_field_record.json`) as
amended by 1241's three f64-representable substitutions (2.8406185899,
3.1156185899, 15.4656185899) **plus 1245's s0-windowed cure at
16.1009739290** (s0 = 8.0, the window's upper bound; the representable z
banked in `p1245_radius_16.1009739290.json`). Radii 2.6000000000 and
2.7156185899 stayed at their banked z's (not cured).

The clause route is 1231 stage 4's route (`p1231_reads.clause_reads`, p994
stage-2 form), in the exact form of Phase 1242's driver: the 1231 wrapper
mirrors progress and spend into 1231's own files, so the per-knot loop body
was replicated verbatim in form with this phase's own charging, and
same-path reproduction was proven by the entry controls at diff 0.0 before
the re-read ran.

## Entry controls — all PASS

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0.
  The clause route is f64 throughout (no mp reads on that path); the audit
  route's mp reads pin mp.dps = 15 inside `p1245_audit.audit_one`, exactly
  as 1245 ran them (I-1241-1).
- **Record assembly** (uncharged file comparison): the record copy assembled
  here carries all four banked cured z's exactly.
- **EC-RECORD**: the updated record copy reproduces 1245's banked audit read
  at 16.1009739290 at **diff 0.0** through 1245's route — typeI True,
  min_margin 1.003183796915905, all four margins, route f64-trueframe,
  bad False, residue_family False.
- **EC-BASELINE**: 1242's banked clause reads at 12 knots unchanged by the
  1245 substitution reproduce at **max abs diff 0.0 over every field**
  through this phase's clause route on the updated record. The sample spans
  the profile (0.8656185899 … 30.0000000000), excludes every substituted
  radius and its immediate neighbours, and includes 2.6000000000 (1242's
  EOM-max knot) and the debt radius 2.5500000000.

The charge table was banked before any charged evaluation
(`p1248_charge_table.json`, I-1226-1): p994_lib scalar assembly at 1 screen
per derivs/that/assemble call, drained per tranche from the lineage
counters; spectrum_mp_read at 1 refined per read (EC-RECORD only — in the
event the 16.1 audit read was not flagged, so no mp read ran); 1 audit at
completion of the re-read.

## The re-read — updated maxima and counts vs 1242

| clause | banked (1242) | updated (1248) | delta |
|---|---|---|---|
| DEV max | 0.05627328336778729 | 9.994153961234171e-06 | −0.056263289213826055 |
| DEV over bar (3.0e-05) | 1 | 0 | −1 |
| EOM max | 0.5700469519843342 | 0.5700469519843342 | 0.0 |
| EOM over bar (1.0e-03) | 3 | 2 | −1 |
| E_σ over bar | 3 | 2 | −1 |
| CONS max | 1.0 | 1.0 | 0.0 |
| CONS over bar (1.0e-03) | 1,575 | 1,575 | 0 (identical set) |

The DEV max now sits at 2.8406185899 — 9.994153961234171e-06, the very read
1242 banked at that 1241-cured radius — comfortably under the 3.0e-05 bar:
**the DEV clause is at its bar at every one of the 1,636 knots.** The EOM
max, 0.5700469519843342 at 2.6000000000, is bit-identical to 1242's banked
read, as is the second surviving over-bar read at 2.7156185899
(0.5293115353633052). **The EOM clause's remaining over-bar knots are
exactly those two** — the two radii 1241 could not cure.

## The substituted radius at the joined profile

**16.1009739290**: DEV 0.05627328336778729 → **8.691706699639113e-09**;
E_over_sc [0.006231714324437822, 1.175727918889684e-12,
0.005042591902437696] → **[8.33264377607425e-14, 3.6992410889722564e-11,
6.507818314515343e-08]** — every component under the 1.0e-03 bar, E_φ
included. The joined-profile DEV read agrees with 1245's per-radius dps-50
deciding read (8.691706269877935e-09) to the routes' respective precisions.
T_scale is unchanged (2.827175892728426). The cons read at this knot moved
1.0 → 0.438233545175982 — still over the cons bar, so the knot stays in the
cons over-bar set; this is reported for comparability only and the cons
disposition is 1231's (entry 2422), not re-opened here.

So the s0-windowed cure holds at the joined profile, not only in 1245's
isolated fit: the radius passes both deciding bars (DEV and EOM) on the
joined profile as well.

## The blast radius — exactly 3 knots

Exactly 3 of 1,636 knots changed any read: the substituted radius
16.1009739290 and its two immediate neighbours, 16.0906185899 and
16.1156185899. At both neighbours, DEV, E_over_sc and T_scale are
**bit-identical** to 1242's banked reads; only the cons instrument's
finite-difference stencil fields moved (cons read 0.5945433870871598 →
0.7543185284373866 below; 0.2950508478160836 → 0.3271301404182839 above),
both staying over the cons bar. The cons over-bar set is therefore
identical to 1242's — no knot entered, none left.

## Spend and incidents

{1 audit / 87,354 screens / 0 refined} against caps {40 / 600,000 / 4,000} —
no cap approached. The cap guard read the phase's own cumulative spend file
inside the loop on every charge path (guard checked before every tranche
with the pending lineage counters and an 8,000-screen / 100-refined
reserve); guards were never softened. Entry controls cost 646 screens /
0 refined; the 1,636-knot re-read cost the rest, banked per 100-knot
tranche in `p1248_clauses_progress.json` as it ran (the progress file was
removed on completion, superseded by `p1248_clauses.json`).

- **I-1248-1**: a service restart killed the clauses driver at 900/1,636
  knots. The per-tranche banking (entry 2206) held — all nine completed
  tranches were on disk — and the stage resumed from the banked progress
  file at knot 900 and completed. No deciding read was affected: the
  resumed tranches re-derive from the same record through the same route,
  and the entry controls were already banked.
- The inherited p752 RuntimeWarning appears in the driver logs (banked by
  the 1186/1243 lineage); no deciding read is affected.

## What remains

- The joined-profile EOM clause still fails at exactly two knots —
  2.6000000000 (0.5700469519843342) and 2.7156185899 (0.5293115353633052) —
  the two radii 1241 could not cure (stationary under its solver family;
  the clauses trade directly). A successor needs a different mechanism,
  not more starts of that family. The DEV clause is closed on the joined
  profile.
- The CONS counts are unmoved (1,575 over bar, identical set); its
  disposition remains 1231's joining-form settlement (entry 2422). Closing
  the clause in form still needs the divergence-constrained construction
  named by 1231.
- The BREP variant of the realisation stays priced at 1231's stage 0,
  un-substituted — a parent call, not taken.

## Deliverables

`p1248_clauses.json` (the full 1,636-knot per-radius re-read + summary),
`p1248_reread.json` (summary deltas, over-bar sets, local reads, cons set
movement, changed knots), `p1248_entry_controls.json`,
`p1248_charge_table.json`, `p1248_spend.jsonl`, this memo, and
`p1248_verdict.json` — all in `phase1248/results/`. Nothing was appended to
NEW_PHYSICS_LEDGER.md; the verdict enters through the parent.
