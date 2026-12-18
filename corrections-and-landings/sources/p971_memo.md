# Phase 971 — The Finalist Assessment of the Banked Variant

**Verdict: A1 — DEFENDED AT THE RUNGS STATED.**
The banked member (969's, build form
**p968-deviation-slaving-mr**) is **DEFENDED at
β = 0** under the governing extended form —
decided debt exactly 0, complete adjudication —
and **NOT DEFENDED at any rung ≥ 0.1363**: gate
(0.1363) debt 255, β = 1 debt 260 (968's banked
recounts, reproduced here), and every
intermediate rung carries an mp-decided lower
bound of 130. It is **NOT FTL-legal**. This is
the same defence profile as 943's member (945:
defended at β = 0 only), on a member whose
extended debt is 255/260 against 943's corrected
885/957.

Registration: `phase971/work/p971_registration.md`
(E-971-1..9, amendment A-971-1), filed before any
deciding read. Driver: `phase971/work/
p971_driver.py` + `p971_compfix.py`. Spend:
audits 37/120, screens 17,133/20,000, refined
1,976/2,000 — inside every cap. No ledger append.
DESK: NO DATA CONTACT.

## 1. Entry controls (E-971-2) — all pass

(i) state968()'s lists canon-equal to
`p969_member_carried.json`'s state lists;
(ii) tier_m_analytic at gate/β1 reproduces 968's
banked values at diff 0.0 (set = dense = tier_M
= 0.0, EC 'nec', both scopes); (iii) the full
f64 scans at both scopes reproduce
`p968_scan.json`'s per-radius counts at every
one of the 1,627 radii (0 mismatches);
(iv) spot adjudications at β1 (4.2906185899,
12.5906185899, 15.9406185899, 17.5906185899)
reproduce 968's decided counts exactly (26
each).

## 2. The acceleration-path sweep (E-971-3)

| β | decided debt | Tier M (analytic) | defended |
|---|---|---|---|
| 0.0 | **0** (complete) | 0.0 | **YES** |
| 0.1363 | 255 (968 recount, reproduced) | 0.0 | no |
| 0.25 | [130, 572] | 0.0 | no |
| 0.5 | [130, 572] | 0.0 | no |
| 0.75 | [130, 572] | 0.0 | no |
| 0.9 | [130, 572] | 0.0 | no |
| 1.0 | 260 (968 recount, reproduced) | 0.0 | no |

- **β = 0 is exact:** the f64 scan is clean at
  every radius and all 17 flagged radii (the
  watch list) were mp-adjudicated — every one
  decided 0. Debt exactly 0; the rung is
  defended. (Tier M 0.0 is the vacuum-attained
  analytic minimum of 969's C3 record; the
  non-vacuum minimum at the sweep's scopes is
  969's +9.12e-20 / +2.32e-20 dust-scale record.)
- **Intermediate rungs** are in 945's form:
  under the E-971-6 budget rule the five
  highest-priority flagged radii were
  mp-adjudicated at each rung — at every rung,
  five zone radii (the doorway pair
  4.2906185899 / 4.3009739290 or 4.6906185899,
  12.5906185899, 15.9406185899, 16.0406185899)
  each decided **26/26 bad**, giving the decided
  lower bound 130 > 0: NOT DEFENDED at each
  rung, with the total in [130, 572] (17 carried
  flagged radii). The f64 zone pattern at the
  intermediate rungs is the standing one
  (doorway 77–78, band_left 78, band_right 52,
  cf_17p4 52 — the zones' debt is present from
  the first rung above rest, as 944's anatomy
  says it must be).
- Gate and β1 totals are 968's banked recounts
  (doorway 73/78, band_left 78/78, band_right
  52/52, cf 52/52), carried into the table under
  the §1 reproductions.

## 3. The β > 1 face (E-971-4)

- **The F11 anchor r_star = 4.5156185899 is
  clean at every rung** (f64 bad 0 from β = 1.0
  to 2.0; mp-decided 0 at β = 1 per the member's
  F11 record) — the member's past-light-speed
  threshold face is unchanged.
- **The cluster anchor R_NUC = 24.2156185899
  nucleates at β = 1.0625**, mp-decided 8/26,
  rising through 13 (1.125), 16 (1.25–1.3125) —
  decided counts identical to 945's front for
  943's member at the rungs both records decide.
  Beyond the E-971-6 front sub-budget (exhausted
  at β = 1.3125) the anchor is f64-read: 17–18
  (1.375–1.5), 21 (1.5625–2.0). The lead radius
  24.1656185899 stays f64-clean until 1.5625,
  then reads 1–6 f64-bad (unadjudicated).
- **No margin break at or below β = 1.875:** the
  full-set worst Type-I margin is ≥ 0 at every
  rung through 1.8125 (attained 0.0 at the vacuum
  radii); the first negative worst margin
  appears at β = 1.875 (−4.50e-09, SEC, at
  4.2656185899, dust scale), deepening to
  −1.52e-08 at β = 2.0. The f64 bad total grows
  monotonically 260 → 1,294 across the front.
  Past light speed the member's face is thus:
  margins hold (no break) to β ≈ 1.81, and the
  classification front is anchored at R_NUC from
  β = 1.0625 — the same two-part face as 943's
  member, with the F11 anchor clean throughout.

## 4. The composition question (E-971-5)

950's three carried writes (band_left as
registered; band_right with FIX-E; cf_17p4 with
FIX-E — specs on `p950_comp_member.json`'s face)
transplanted onto the banked variant as base
(the composed state = 950's composed state with
z[0] := 0.0 exactly, built through build950 +
the 968 carrier repair):

- **Control (a) is a REPRODUCTION:** the base
  route (build950 + repair, no writes) reproduces
  build968's jets at all 1,627 radii at diff 0.0
  in all 12 components — the transplant route is
  the member's own build route.
- **The interaction term is exactly 0.0** on the
  builder grid (950's E-950-8 form): the three
  writes compose additively on the new base, as
  on the old.
- **Gate scope: the composition is COMPLETE.**
  Total decided debt **73** — the doorway alone;
  band_left 0, band_right 0, cf_17p4 0, cluster
  0, band 0. All guards pass (no displacement,
  zone totals ≤ the member's, cluster/R_NUC 0,
  total ≤ 255).
- **β1 scope: every written-zone radius that
  could be decided, decided 0** — including the
  five radii whose jets genuinely differ from
  the member's (12.5406185899, 12.5906185899,
  12.6156185899, 15.9406185899, 16.0406185899,
  each mp-adjudicated **0** on the composed
  builder), and 12 further carried radii decided
  by jets-transfer (jets identical to the
  member's at diff 0.0; the member's banked mp
  decisions transfer — A-971-1). The total is in
  **[78, 104]**: doorway 78, band_right 0,
  cf_17p4 0, band_left in [0, 26].
- **The single outstanding radius** is
  **12.5656185899** (band_left, β1): its jets on
  the composed builder differ from the member's
  decided-0 jets by ≤ 8.9e-35 (one component at
  the write's snap edge), its f64 count is 0, and
  its 26 directions could not be mp-adjudicated
  within the refined cap (final spend 1,976 of
  2,000; one radius costs 26). **The writes
  therefore do not carry in the registered form
  — by exactly one radius's 26 directions.**
  The composed state is banked as a record
  (`p971_composed_state.json`), NOT named a
  member candidate; the stated successor is its
  carriage test, whose first read is that
  radius's adjudication (a 26-eval read that
  completes the β1 recount: expected total 78,
  the doorway alone, if it decides 0 as every
  indicator reads).
- **Floors on the composed state** (p946
  battery, 968's path): Tier Ms identical to the
  member's (gate +2.111252044607689e-07, β1
  +9.687538965487379e-08); the eig clause clears;
  floors924 **spends F8/F9/F10 in the FD form**
  (β1 dense refined 0.8303, dense worst
  −4.244213097076277 — the FD scan's stencil
  straddling the writes' narrow blend edges,
  the form 950's decided machinery exists to
  replace). In the governing uniform form the
  same addresses decide as the recount above
  reads them; the FD-form spend is recorded
  here, not hidden.

## 5. 950's owed reads, on the new base (E-971-7)

- **Plain 4.69 at β1: decided 26/26 bad** (exact
  instrument, all 26 directions; f64 agrees,
  26). The plain-lattice radius 4.69 — past
  s_lo in the host ramp's own shelf, where no
  doorway write's level reaches — is genuinely
  bad at β1 on the new base, closing the read
  950 left unread at its cap. (The mid radius
  4.6906185899 is a different address: decided
  26 in the member's β1 recount.)
- **The exact at 17.6406185899: decided 0 at
  gate and at β1** — exactly clean at both
  scopes (the read 950's guard (c) lacked).
- **The cf-edge plains 17.49 and 17.59: decided
  26/26 bad at gate and at β1** (four reads, all
  exact, f64 agreeing). The plain-lattice cf
  edges are genuinely bad at both scopes on the
  new base, while their mid neighbours
  (17.4906185899 / 17.5906185899) are the cf
  zone's standing 26-each recount debt.

## 6. Standing, restated

The banked variant is **defended at β = 0 only**
under the governing extended form; not defended
at 0.1363, 0.25, 0.5, 0.75, 0.9 or 1.0; **not
FTL-legal**; past light speed its margins hold
to β ≈ 1.81 with the classification front
anchored at R_NUC from 1.0625 and the F11 anchor
clean to β = 2.0. Its successor is named by §4:
the composed state's carriage test (first read:
12.5656185899 at β1, 26 evals), on a state whose
measured debt is gate 73 exactly and β1 in
[78, 104] — the doorway alone, if the last
radius decides as it reads.

## 7. Files

`p971_entry.json`, `p971_sweep0.json`,
`p971_sweepmid.json`, `p971_front.json`,
`p971_owed.json` (+ `p971_owed_adjudications.json`),
`p971_comp.json` (+ `p971_comp_adjudications.json`,
`p971_composed_state.json`), `p971_adjudications.json`,
`p971_spend_instr.json`, `p971_spend_946.json`,
this memo, `p971_verdict.json`; registration,
driver and compfix in `work/`. No ledger append.
