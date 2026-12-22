# Phase 1242 — Memo: the joined-profile clause re-read of 1241's updated record

**Verdict: K1 PASS.** The re-read completed over all 1,636 knots of the joined
profile; the updated record's clause maxima and over-bar counts are restated
exactly below, with the per-radius deltas at the substituted radii and their
neighbours banked in `p1242_reread.json`. Stated as measured, the updated
record's clause standing **improves** on the EOM clause, **holds** on the DEV
clause, and does not move the CONS counts.

This was a measurement only: no fits, no substitutions, no record changes. The
CONS disposition (1231's joining-form settlement, entry 2422), the continuum
refusal, and Gate-69 clause (3) are untouched. **982's member and BREP remain
NOT FTL-legal at every outcome of this phase.**

## Object and route

The updated record is 1231's field record (`p1231_field_record.json`) as
amended by 1241's three f64-representable substitutions — the banked cured z's
at 2.8406185899, 3.1156185899, 15.4656185899. Radius 16.1009739290 stayed at its
banked z (its mp cure is f64-unrepresentable and was excluded from substitution
by 1241, on the record); 2.6000000000 and 2.7156185899 stayed at their banked
z's (not cured).

The clause route is 1231 stage 4's route (`p1231_reads.clause_reads`, p994
stage-2 form). The 1231 wrapper mirrors progress and spend into 1231's own
files, so it could not be called; the per-knot loop body was replicated
verbatim in form with this phase's own charging (the Phase 1241 audit
pattern), and same-path reproduction was proven by the entry controls at
diff 0.0 before the re-read ran.

## Entry controls — all PASS

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0.
  The clause route is f64 throughout (no mp reads on that path); the audit
  route's mp reads pin mp.dps = 15 inside `p1241_audit.audit_one`, exactly as
  1241 ran them (I-1241-1). `p1231_mpfit` was never imported by this phase's
  driver.
- **EC-RECORD**: the updated record assembled here reproduces 1241's
  audit-route reads at all three substituted radii at **diff 0.0** — typeI,
  min_margin, all four margins, route, bad flag, residue family.
- **EC-BASELINE**: 1231's stage-4 clause reads at 12 unchanged knots on the
  ORIGINAL record reproduce at **max abs diff 0.0 over every field** through
  this phase's clause route. The sample spans the profile (0.8656185899 …
  30.0000000000) and includes the DEV-max knot 16.1009739290 and the debt
  radius 2.5500000000.

The charge table was banked before any charged evaluation
(`p1242_charge_table.json`, I-1226-1): p994_lib scalar assembly at 1 screen
per derivs/that/assemble call, drained per tranche from the lineage counters;
spectrum_mp_read at 1 refined per read (EC-RECORD only); 1 audit at
completion of the re-read.

## The re-read — updated maxima and counts vs 1231's stage 4

| clause | banked (1231 stage 4) | updated (1242) | delta |
|---|---|---|---|
| DEV max | 0.05627328336778729 | 0.05627328336778729 | 0.0 |
| DEV over bar (3.0e-05) | 1 | 1 | 0 |
| EOM max | 0.580226776782144 | 0.5700469519843342 | −0.010179824797809767 |
| EOM over bar (1.0e-03) | 6 | 3 | −3 |
| E_σ over bar | 6 | 3 | −3 |
| CONS max | 1.0 | 1.0 | 0.0 |
| CONS over bar (1.0e-03) | 1,575 | 1,575 | 0 (identical set) |

The DEV max still sits at 16.1009739290 — by the registration that radius
stayed at its banked z, so the DEV clause holds exactly. The updated EOM max,
0.5700469519843342, sits at 2.6000000000, an unchanged knot whose banked read
it equals exactly; it is simply the largest surviving banked read once the
three cured radii leave the over-bar set.

**The EOM clause's remaining over-bar knots are exactly three:**
2.6000000000 (0.5700469519843342), 2.7156185899 (0.5293115353633052), and
16.1009739290 (E_φ 0.006231714324437822). The first two are the radii 1241
could not cure; the third is the DEV-max knot, cured only in the
f64-unrepresentable form.

## Local reads at the substituted radii

- **2.8406185899**: DEV 3.218047422723842e-14 → 9.994153961234171e-06 (rose,
  under the bar); E_σ 0.580226776782144 → 4.9e-05 (under the bar — this was
  the banked record's EOM-max knot); cons 1.0 → 1.0.
- **3.1156185899**: DEV 4.1744341122854175e-13 → 7.212544285686724e-06 (under
  the bar); E_σ 0.5558118163273267 → 1.5e-05 (under the bar); cons 1.0 → 1.0.
- **15.4656185899**: DEV 1.7684551368288867e-06 → 1.1215939591336495e-06
  (improved); E [0.0010927203910098388, 0.39540635296680093,
  0.054743356777607124] → [~0, ~0, 3e-06] — all three components under the
  bar; cons 0.9994767883552681 → 0.9995599227145275 (still over the cons bar).

So the three cures hold at the joined profile, not only in 1241's isolated
per-radius fits: each substituted radius passes both deciding bars (DEV and
EOM) on the joined profile. Their DEV reads rose from ~1e-13 to ~1e-05 at two
radii — the s0 lever's cost visible in the joined read — but stayed under the
3.0e-05 bar.

## The blast radius — exactly 9 knots

Exactly 9 of 1,636 knots changed any read: the three substituted radii and
their six immediate knot neighbours. At every neighbour, DEV, E_over_sc and
T_scale are **bit-identical** to banked; only the cons instrument's
finite-difference stencil fields on the side facing the substituted knot
moved (the R side for the neighbour below, the L side for the neighbour
above), and the cons read itself moved at two neighbours (3.1406185899:
0.9999999997928852 → 1.0; 15.4509739290: 0.9995382467152328 →
0.9994160710738627), both staying over the cons bar. The cons over-bar set is
therefore identical — no knot entered, none left. This is reported for
comparability only; the cons disposition is 1231's (entry 2422) and is not
re-opened here.

## Spend

{1 audit / 87,374 screens / 2 refined} against caps {40 / 600,000 / 4,000} —
no cap approached. The cap guard read the phase's own cumulative spend file
inside the loop on every charge path (guard checked before every tranche
with the pending lineage counters and an 8,000-screen / 100-refined reserve);
guards were never softened. Entry controls cost 666 screens / 2 refined; the
1,636-knot re-read cost the rest, banked per 100-knot tranche in
`p1242_clauses_progress.json` as it ran (the progress file was removed on
completion, superseded by `p1242_clauses.json`). No incidents.

## What remains

- The joined-profile EOM clause still fails at exactly three knots
  (2.6000000000, 2.7156185899, 16.1009739290) and the DEV clause at one
  (16.1009739290). For 2.6 and 2.7156185899 a successor needs a different
  mechanism, not more starts of 1241's family (1241's anatomy); for
  16.1009739290 a representable cure would need s0 constrained by
  construction.
- The CONS counts are unmoved; closing the clause in form still needs the
  divergence-constrained construction named by 1231 — unregistered.
- The BREP variant of the realisation stays priced at 1231's stage 0,
  un-substituted — a parent call, not taken.

## Deliverables

`p1242_clauses.json` (the full 1,636-knot per-radius re-read + summary),
`p1242_reread.json` (summary deltas, local reads, cons set movement, changed
knots), `p1242_entry_controls.json`, `p1242_charge_table.json`,
`p1242_spend.jsonl`, this memo, and `p1242_verdict.json` — all in
`phase1242/results/`. Nothing was appended to NEW_PHYSICS_LEDGER.md; the
verdict enters through the parent.
