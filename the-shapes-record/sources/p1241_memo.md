# Phase 1241 memo — deeper mp campaign at Phase 1231's six open radii

**Verdict: K1p POSITIVE.** Four of the six open radii are cured at mp
strength through Phase 1231's corrected assembly route (registered bar:
≥ 1), and the realised-audit debt re-read on the updated record is
unchanged from the banked debt — 4, all inside the residue family, debt
outside the residue family 0. Two caveats are part of the verdict, not
footnotes: every cure works substantially through the s0 lever (named
below), and 16.1009739290's cure is an mp-only point that the f64 audit
route cannot evaluate (incident I-1241-2). Scope per the registration: a
cure improves 1231's record at that radius only. The conservation
clause's joining-form disposition, the continuum refusal, and Gate-69
clause (3) are untouched. **982's member and BREP remain NOT FTL-legal.**

Deciding bars (registered): DEV ≤ 3.0e-05 and every EOM component ratio
≤ 1.0e-03, read at mp strength (dps 40 iterate / dps 50 deciding)
through 1231's corrected assembly route.

## Entry controls — all PASS (484 refined)

- **EC-STACK**: python 3.12.3, mpmath 1.3.0, numpy 2.5.5, scipy 1.18.1;
  dps 40 iterate / 50 deciding; context built at dps 40; route is
  `p1231_mpfit` (`radius_context` / `rows_mp` / `fit_radius`) imported
  verbatim. Charge table banked in the EC record before any charged
  evaluation (1 refined per `rows_mp` call drained from
  `p1231_mpfit.N_EVAL`; 4 refined per radius context; audit-route
  screens/refined drained from `p994_lib.CTR` deltas).
- **EC-BANKED**: for all six radii, replaying 1231 stage-3b's exact GN
  route (`fit_radius`, GN 60, dps-40 context) from the field-record z
  reproduced stage-3b's banked endpoint summaries at **diff 0.0** (both
  the iterate and dps-50 summaries, all six radii). The registration's
  diff-0.0 is satisfiable only in this same-path sense: the mp route
  does not reproduce the f64 field-record reads at 0.0 (at 2.6, mp
  dev_rel 3.28e-08 vs f64-banked 2.93e-16, a cancellation residue; E_σ
  agrees to ~1 ulp). That cross-path comparison leg is banked unbarred
  in the EC record.
- **EC-FIT**: 2.55's pre-fit z identified (candidate from
  `phase994/results/p994_stage1_partial.json`; fingerprint = `rows_mp`
  at dps 40 equals EC-MP-3's banked mp rows at diff 0.0); the fit replay
  reproduced the banked post-fit summary **and** z at diff 0.0 (bar was
  mp tolerance 1e-20).

## Campaign — 4 of 6 cured (2,826 refined, 128 screens)

Solver: clause-weighted LM continuation (FD Jacobian + Broyden),
multi-start per radius (banked z, clause-targeted, perturbed, and
best-plus starts), per-start records banked as they completed
(`p1241_starts.jsonl`, `p1241_radius_<key>.json`).

- **2.8406185899 — CURED** (banked-z start, 50 refined). dps-50:
  DEV 2.187e-05, E [1.2e-17, 8.2e-13, 1.318e-04]. Acceptance polish:
  DEV 9.994e-06, E_σ 4.853e-05.
- **3.1156185899 — CURED** (banked-z start, 67 refined). DEV 1.965e-05,
  E [6.2e-17, 4.5e-17, 4.009e-05]. Polish: DEV 7.212e-06,
  E_σ 1.477e-05. (Stage-3b had left this radius DEV-limited at
  6.00e-04 with E_σ closed in mp; both bars now met.)
- **15.4656185899 — CURED** (banked-z start, 130 refined).
  DEV 8.023e-06, E [2.5e-13, 1.329e-07, 1.756e-05]. Polish:
  DEV 1.122e-06, E_σ 2.736e-06. (The E_ψ 0.283 obstruction is closed.)
- **16.1009739290 — CURED at mp, with the I-1241-2 pathology**
  (best-plus-0.03 start, 77 refined; polish 14). DEV 1.777e-08,
  E [2.5e-11, 7.4e-08, 0.0]. But the cured z has s0 ≈ 4.34e4 (see the
  s0 anatomy below): `exp(2·s0)` overflows f64, so the point is not
  representable in the registered audit route. Follow-ups banked:
  s0-reset read (s0 back to the banked 0.5): DEV 2.844e-02,
  E_σ 1.754e-01 — not cured. Bounded re-fit with s0 frozen at the
  banked value, two starts (306 + 194 refined): best max row
  1.002e-02 (bounded-from-banked: DEV 1.002e-02, E_φ 9.78e-03,
  E_σ 1.002e-02) — not cured. At f64-representable points this
  radius's obstruction persists at campaign depth; the mp cure stands
  on record flagged `cured_z_f64_unrepresentable`.
- **2.6 — NOT cured** (5 starts, 575 refined). Best max row
  4.969e-02, identical to stage-3b's endpoint: the banked-z start
  reproduced it exactly (DEV 4.967e-02, E_φ 1.209e-02, E_σ 4.969e-02).
  Perturbed starts landed in bad basins (DEV up to 5.7e11 — the
  perturbation scales are too aggressive for this radius's sensitive
  components). Deeper anatomy: the E_σ-shaped obstruction at 2.6 is
  stationary under this solver family at its banked point.
- **2.7156185899 — NOT cured** (5 starts, 717 refined). Best max row
  1.114e-01 (banked-z start: DEV 7.462e-02, E_φ 9.686e-02,
  E_σ 1.114e-01; stage-3b's endpoint was DEV 6.99e-02 / E_σ 0.118).
  The random-0.1 start reached DEV 1.126e-07 but E_φ 0.872 — at this
  radius the clauses trade directly against each other; no start
  brought DEV and the EOM ratios down together. (Also a stage-2
  exhausted radius; the exhaustion now has mp-depth anatomy.)

## The s0 anatomy (applies to all four cures)

The assembly's That is built from covariant frame components, so the
sigma sector's stress contribution scales **exactly** as
exp(−2·Δs0) under a shift of the knot's sigma value s0, while the
required tensor is computed at the member's own profile. s0 is
therefore a strong, exact lever on the DEV balance, and the weighted
LM travelled along it where 1231's GN had not:

- 2.8406185899: s0 ≈ 0 (banked 2.65e-10) → 5.03.
- 3.1156185899: s0 ≈ 0 (banked −1.03e-08) → 5.70.
- 15.4656185899: s0 0.470 → 0.294 (a fine balance move; T_sig scaled
  up ×1.42).
- 16.1009739290: s0 0.5 → ≈ 4.34e4 (the lever's extreme end; T_sig
  crushed to zero and E_σ's numerator with it).

Robustness checks (charged, banked as starts): resetting s0 to its
banked value in each representable cured z breaks the cure
(DEV 0.237 / 0.651 / 0.550 respectively). The cures are genuine points
of the registered row system — the same assembly route the ECs replayed
at diff 0.0 — but their mechanism is the sigma-sector rescaling, and
their **joined-profile clause standing is unmeasured by this phase**:
1231's stage-4 DEV/EOM/CONS clause reads were taken on the
pre-campaign record, and re-reading them was outside this charge. A
future clause re-read on the updated record is the natural successor
measurement.

## Realised-audit re-read (1 audit / 17,070 screens / 669 refined)

Route: 1231 stage 4's audit route (f64 screen + mp adjudication of
flagged radii), replicated with this phase's own charging.

- Route-reproduction sample on the unchanged record: **PASS** — 8 radii
  including all 4 banked debt radii reproduced at diff 0.0 (typeI and
  min_margin), after the I-1241-1 precision fix. Probe cross-check ok.
- Updated record: the three f64-representable cures substituted;
  16.1009739290 **excluded from substitution** (I-1241-2: its cured z
  cannot be evaluated by the f64 route at all) and re-read at its
  banked z. The exclusion is recorded in `p1241_audit.json`.
- Result: **debt 4, debt outside the residue family 0** — the debt
  list is identical to banked: 2.55 (−1.05e-10), 2.6 (−6.88e-12),
  2.655765 (−5.63e-11), 30.0 (−5.39e-12), all Type-I dust-scale, all
  inside the residue family. Debt unchanged → the K1p audit clause is
  satisfied. (2.6 remains a debt radius; it was not cured. None of the
  cured radii were debt radii.)

## Incidents

- **I-1241-1 (resolved).** The first audit launch's route-reproduction
  sample failed on one radius (2.6 min_margin off by
  8.077935669463161e-28): `p1231_mpfit`'s import-time mp.dps = 40
  leaked into `spectrum_mp_read`, whereas 1231's stage-4 process ran
  at the mpmath-default ambient mp.dps = 15. Fix: the audit driver
  pins mp.dps = 15 before every spectrum read. A charged calibration
  dps-scan at 2.6 confirmed the diagnosis exactly (dps 15 → diff 0.0;
  dps 40/50 → 8.08e-28), and the identical measured delta was charged
  a second time as the retro-charge for the original uncharged
  diagnostic (entry 2322 disclosure; calibration banked in
  `p1241_audit_calib.json`).
- **I-1241-2 (resolved with disposition).** The full audit crashed
  twice with a NaN eigenvalue error inside `margins_f64`. The progress
  file banks every 100 radii, so the crash radius was localised by
  bisection to loop index 920, **16.1009739290** — not the banked
  boundary radius. Cause: that radius's cured z has s0 ≈ 4.34e4, and
  `exp(2·s0)` overflows f64 inside `realised_that`, producing a
  non-finite That. Fresh-process bisects (imports, probe sequence,
  load990, p1000_lib) all read the banked z at that radius cleanly,
  which is what localised the cause to the substituted cured z. The
  diagnostic evaluations ran uncharged during isolation; they are
  retro-charged in the campaign stage (128 screens / 6 refined, counted
  at the I-1241-1 calibration rates: 12 realised_that × 10 screens,
  6 spectrum reads × 1 refined, 8 margins_f64 × 1 screen, generous).
  Disposition: the bounded re-fit and substitution exclusion above;
  the audit then resumed from banked progress (next_i = 900) and
  completed all 1,636 radii.

## Spend vs caps

Total **{1 audit / 17,198 screens / 3,979 refined}** vs caps
{40 / 400,000 / 8,000}. By stage: entry controls {0 / 0 / 484};
campaign {0 / 128 / 2,826} (includes both I-1241-2 retro-charge lines
and all follow-up starts); audit {1 / 17,070 / 669}. One append-only
spend file, `p1241_spend.jsonl`, guard reading the cumulative file
inside every charge loop; no cap approached.

## What remains

- 2.6 and 2.7156185899 remain open, now with mp-depth anatomy: at 2.6
  the E_σ-shaped point is stationary under this solver family; at
  2.7156185899 DEV and the EOM ratios trade against each other
  (DEV 1.1e-07 achievable only with E_φ 0.872). A successor would need
  a different mechanism, not more starts of this family.
- 16.1009739290 is cured only in the unbounded-s0 form. A
  representable cure, if one exists, needs the s0 lever constrained
  by construction rather than by the solver's path.
- The joined-profile clause standing (DEV/EOM/CONS) of the three
  substituted cures is unmeasured; 1231's stage-4 clause reads predate
  them.
- Unchanged remainders: the divergence-constrained construction for
  the CONS joining-form disposition remains 1231's named, unregistered
  successor; the BREP variant of the realisation completion remains
  priced at stage 0, un-substituted — a parent call.
- FTL standings unchanged: 982's member and BREP remain NOT FTL-legal;
  Gate-69 clause (3) and the continuum refusal stand exactly as
  banked.
