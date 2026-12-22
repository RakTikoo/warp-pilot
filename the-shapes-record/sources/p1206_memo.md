# Phase 1206 — The 994-form valley realisation kill-test — K2 FAIL (realisation incomplete at its knots)

Object: valley V2 (24.2178685899) of BRED3-HDN-4. Registration:
p1206_registration.md (filed before spend). Entry controls:
p1206_entry_controls.json. Realisation record: p1206_realisation.json.
Stage-0 disposition: p1206_stage0.json. Verdict: p1206_verdict.json.

## Verdict in one paragraph

The kill-test asked whether solving for the field — the 994 form, target
geometry imposed at knots with the sigma equation imposed beside it —
escapes the band disease that convicted every placed carrier at this
valley. The answer this phase returns is narrower and harder: **in the
profile genus, the realisation cannot be built at its knots.** At the
placed seed the target stress tensor is reproduced to <= 2.3e-11 at every
constructed knot (the instrument is exact), but the placed sigma is
off-equation, and every remedy in the registered order stalls at the same
place: best DEV 0.29–0.32 against the bar 3.0e-05, best EOM-sigma ratio
0.06–0.21 against the bar 1.0e-03, at all three interior knots solved
(24.218, 24.21725, 24.21875 — the radii the deciding cells sample).
Forcing the sigma equation is paid for in target deviation at roughly
unit exchange, four orders from the corner. The remaining two knots were
not solved — the fourth's first attempt was lost when the stage-0 sub-cap
guard halted the driver (I-1206-3/4), the fifth never attempted — and no
deciding cell was read, because no realised profile exists to read. K1
and K1p are barred by the registration's own letter; the verdict is K2
on the knot-failure limb.

## Entry controls — ALL PASS

- EC-CELLS: the eight deciding cells on BRED3-HDN-4 reproduce the banked
  base at diff 0.0 on all four leg fields, certified False throughout
  (146 refined).
- EC-SPLIT: SPLIT-375's centre reads reproduce 1205's banked EC-A at
  diff 0.0 at both betas (6 refined).
- EC-INSTRUMENT: the zero-correction realised builder is jet- and
  point-identical to BASE (diff 0.0); the quintic Hermite basis
  reproduces a quintic's (v, d1, d2) to (4.4e-16, 1.2e-12, 4.1e-08);
  box_terms agrees with p994_lib.radial_jet at rel. diff 0.0.
- EC-ENGINE (the charged stop-control): phase1040's batched-TRF engine
  verification reproduced WITHOUT writing any 1040 file — full_eval_batched
  at 1036's banked raw jets returns the banked dev_rel and E_over_sc at
  diff 0.0 on all four hardest firings (12.500973929, 4.3156185899,
  12.950973929, 4.6156185899); the batched-vs-scalar, v5-residual and
  analytic-Jacobian bars all met at diff 0.0 / scaled err 0.0 (548
  screens transferred from the engine's own counters). The engine is
  verified as banked; it was not needed further, because the knot solves
  in the profile genus run through the lineage's pert route, not through
  the supply assembly (registration section 3 states this division).

## The knot anatomy

994's knot problem has two clauses: DEV (the realised stress matches the
target geometry's demand) and EOM-sigma (the realised sigma satisfies
its own field equation, box sigma = 0 in the total geometry — the clause
whose failure at O(1) convicted the narrow writes in 996's T2). In 994's
genus the two clauses were carried by different sectors: the supply
fields (phi, psi, chi) absorbed the DEV rows while sigma's equation was
met by sigma's own profile. In the profile genus used here — the only
genus in which a beta != 0 deciding read exists in this lineage — there
is one sector: the eleven profile jets per knot carry both clauses, and
the sigma equation's rows act on the same second jets the DEV rows pin.
The measured exchange is the anatomy: from a seed that is exact on DEV
and open on EOM, TRF (placed seed, incumbent with loosened regulariser,
neighbour seed — the full registered remedy order, fresh FD Jacobians)
buys EOM down to 0.06–0.21 only by spending DEV up to ~0.3. No attempt at
any solved knot approached the joint corner; the three knots' bests are
within 10% of each other, so this is the genus's exchange rate at this
valley, not a basin accident.

What this does and does not decide. It does NOT read the band disease on
an on-equation profile — no such profile was built, so 1205's question
("is the band a placed-carrier property?") remains open in the
supply genus. It DOES close the profile-genus form of the realisation
route at this valley under 994's bars: a Hermite-joined profile whose
knots are solved in the lineage's pert genus cannot be put on-equation
at the knots the cells sample. And it sharpens why: the obstruction is
the missing slack sector, which is a statement about the genus, not
about effort — the same reason 994 needed its supply fields.

## Incidents

- I-1206-1 (driver defect, this phase's own, EC stage): the first EC run
  crashed inside EC-B — the guard baseline mixed phase1040's banked file
  totals (9,540) with the live counter and tripped the guard spuriously
  during the first radius's sc_fix; EC-A had already passed in that run.
  Baseline fixed to the cumulative at EC-ENGINE start; the FULL suite
  was re-run and passes. Both runs' charges stand in the spend file
  (precedent I-1198-1 / I-1202-1). Cumulative after the EC suite:
  {0 / 660 / 312}.
- I-1206-2: inherited p752 RuntimeWarning (invalid value in log) in
  driver logs; standing, no deciding read affected.
- I-1206-3 (stage-0 sub-cap breach, +46 screens): the in-solve cap guard
  watched the Jacobian path; knot 24.2165's polish-1 attempt consumed
  2,130 screens whose final tranche ran on the unguarded residual path,
  and the charge-point guard refused the crossing charge (stage-0
  cumulative 25,046 > 25,000) and halted the driver — the hard-guard
  rule working as registered. The 2,130 consumed screens are charged in
  the closing halt-accounting line with the breach on its face (entry
  2322 kept: the evaluations ran, so they are charged). Phase caps were
  never approached ({0 / 25,046 / 312} vs {20 / 60,000 / 12,000}).
- I-1206-4 (record loss at the halt): per-knot attempt records were held
  in the driver's memory and dumped only at stage end; the halt lost
  them. Surviving: the stdout BEST lines for the three solved knots and
  every spend delta. Knot 24.2165's polish-1 outcome is unrecorded. The
  banking flaw is stated plainly: per-unit records must bank as they
  complete (the entry-2206 lesson, applied to TD probes; it applies
  here and was not followed in the driver design).
- I-1206-5 (pricing basis error, this phase's own): the charge priced
  the realisation at "~20k screens class" from 1205's memo; the measured
  cost is ~7.4k screens per knot all-in (fresh FD Jacobians at 46
  screens each, ~50 per attempt, three attempts per knot, five knots),
  i.e. ~37k + entry controls for the full stage 0 — the 25,000 sub-cap
  could not have held the registered design even with zero waste. The
  sub-cap did its job (it stopped the spend); the price that set it was
  wrong.

## Spend

{0 audits / 25,046 screens / 312 refined} vs caps {20 / 60,000 / 12,000};
stage-0 sub-cap {6 / 25,000 / 6,000} — screens exceeded by 46 at the halt
(I-1206-3), refined and audits well inside. VM-serial throughout, per
the registration (continuation chain over shared builder state).

## The anchor line's state, and what remains (logical and wild)

The anchor line at V2 now stands: placed carriers decided in every form
(1181/1184/1186/1187/1189/1191/1193/1194), the centre-constrained solve
feasible at point strength and refused at cell strength (1196/1197),
the hard-constrained form certified infeasible on the unsplit background
with the centre D leg named as binder (1204 J3), the split direction
closed at kill-test depth with the band failure classified (1205), and
now the profile-genus realisation closed at its knots (1206). BREP
stands; BRED3-HDN-4's recount/acceptance guard remains UNREAD, as it has
since 1186.

Priced, not run:

- LOGICAL — the DEV-constrained EOM trade curve at one knot: minimise
  the EOM-sigma ratio subject to DEV <= 3.0e-05 as a hard constraint
  (SLSQP/augmented form, ~4k screens at the measured FD rates). Decides
  whether the joint corner exists at all in this genus or the exchange
  is a true frontier — the one read that would convert this phase's
  stall pattern into a frontier statement.
- LOGICAL — the supply-genus realisation at beta = 0 first: transplant
  994's assemble form to the valley window at rest (the genus that
  carries the slack sectors), scoping ~5k screens + reads; the
  beta != 0 supply problem stays the registered remainder behind it.
  This is now the lead realisation route: it is the only genus in which
  the knot clauses have ever been jointly met in this programme.
- LOGICAL (carried) — attribution on the split background (~0.7k
  refined, 1205 memo).
- WILD (carried) — angular D support: D lift from angular structure
  rather than radial sharpness (~0.5k refined scoping, premise
  strengthened by 1194 Arm C).
- WILD (carried) — council G3 through the realisation route: a smooth
  auxiliary scalar as global D support, posed through the supply genus
  (~2–5k screens scoping, entry 2334).
