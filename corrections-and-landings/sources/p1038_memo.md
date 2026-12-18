# Phase 1038 — THE KILL-TEST COMPLETION — Memo

**VERDICT: K2 KILL** — the prototype batched LM,
run to its full as-built iteration budgets from
1036's banked raw records, cures **one of four**
sample firings. Three radii exhaust every budget
(polish 2×50 + strong 80+40 = 220 Jacobian
sweeps each) uncured — kill evidence at those
radii, banked with complete per-sweep
trajectories. The kill lands on the prototype
ENGINE as built and registered in 1036 (lockstep
LM with step clipping over the polish+strong
subset of the chain's remedy order), **not** on
the batched evaluation + analytic-Jacobian
supply, which performs exactly as 1036 proved
(entry control diff 0.0; the one converged
firing crossed at 603 screens against the
scalar chain's 9,742 — 16.2×). No stage-1 work
is priced on a kill. Registration:
`work/p1038_registration.md`. Spend:
**12,958 / 15,000 screens** (hard cap respected;
the solve completed — the radii exhausted their
ITERATION budgets, not the phase cap),
0 audits, 0 refined
(`results/p1038_spend.jsonl`). NO ledger append.

## 1. Entry control — pass, exact

The banked raws were reloaded (zero regeneration
cost) and the prototype path evaluated at the
banked raw jets: dev_rel and the E_over_sc
vector reproduce the banked records at diff
**0.0** on all four radii — bit-exact, not merely
inside the 1e-9 bar (`p1038_entry_control.json`).
The comparison is valid. Cache build 44 screens;
the control's total cost was 60.

## 2. Per-radius verdicts

| radius | banked chain | prototype | sweeps | outcome |
|---|---|---|---|---|
| 12.5009739290 | 9,742 | **603** | 33 | CROSSED (polish rd 0) |
| 4.3156185899 | 35,966 | 4,207 | 220/220 | exhausted uncured |
| 12.9509739290 | 10,318 | 4,091 | 220/220 | exhausted uncured |
| 4.6156185899 | 358 | 3,991 | 220/220 | exhausted uncured |

The crossed radius: dev 0.16992 → 2.976e-06
(bar 3e-6), E_over_sc 1.61e-05 → 4.11e-08
(bar 1e-4), damping falling monotonically to
7.9e-07 (near-pure Gauss-Newton acceptance),
scalar cross-check diff **0.0**. Where the
engine converges, the instrument is everything
1036 measured it to be.

The three failures are three different stalls
(full anatomy in `p1038_anatomy.json`, read
from the 224 banked sweep states):

- **4.3156185899 (σ-collapse) — the frozen
  strong form.** Polish crawled (dev 6.38e6 →
  5.01e6), round 1 found a better basin late
  (dev → 7.33e5, cost 9.73 → 0.215) while the
  acceptance eo *rose* 0.337 → 0.4996 — the
  polish form's own-scale normalisation trades
  eo for dev. Strong then froze solid: dev and
  cost pinned to six figures across all 120
  strong sweeps, damping ballooning to 3.3e11,
  micro-acceptances (~1e-7 relative gain per
  sweep) resetting the stall counter so the
  radius never retired early. Finals: dev
  7.33e5 (2.4e11× over bar), eo 0.49999
  (5,000× over bar).
- **12.9509739290 — the crawl.** Monotone but
  hopeless progress: dev 0.173 → 0.116 over
  100 polish sweeps; in strong, dev crept to
  0.109 while eo *deteriorated* 0.019 →
  1.000000 (the binding E row saturating
  exactly at its scale) under damping
  1e3–1.8e4. Late rate ~0.05% per sweep;
  reaching the dev bar at that rate
  extrapolates to ~2e4 sweeps (~4e5 screens)
  — an extrapolation, labelled as such.
- **4.6156185899 — the blind convergence, and
  the most damning.** This is the cheap firing
  the scalar chain cures for 358 screens
  total. The prototype's polish made dev worse
  (4.1e-4 → 9.97e-4); the strong form then
  drove dev to 1.4e-8 (200× *under* its bar)
  and the form cost ΣF² to 8.79e-22 — the
  engine fully converged the residual it was
  given — while the acceptance eo never moved:
  5.549e-3 at strong start → 4.8436e-3 at
  exhaustion (0.07% drift over 98 sweeps, 48×
  over the 1e-4 bar), with damping ≤ 1e-3 and
  every step accepted. The steps do not couple
  to the binding row. Mechanism, arithmetic
  from banked reads: the strong form
  normalises its EOM rows by sc_fix fixed at
  the form's start; with ΣF² = 8.8e-22 every
  form row is ≤ 3e-11, while the acceptance
  read of the same row is |E|/S_true =
  4.84e-3 — the form's normalisation of that
  row is orders of magnitude more lenient
  than the acceptance scale, so the LM
  objective is blind to the deciding residual.
  The scalar chain escapes because its remedy
  order does not end at strong:
  `fallback_chain` runs solve_polish *again*
  after tiered, on the current solution's own
  scales — the closing polish the prototype
  omits.

## 3. What is killed, what is not

Killed: **the prototype engine as built and
registered** — lockstep LM with step clipping,
over the polish+strong subset of the remedy
order — as the fallback-chain replacement.
Three of four firings exhaust uncured,
including one the scalar chain cures for 358
screens while the prototype burned 3,991.

Not killed: the batched supply. Entry control
is bit-exact; the Jacobian verification
(2.77e-09, 1036) stands; the converged firing
crossed at 16.2× under the chain. The failure
sits in the step engine (diagonal-damped LM
micro-steps in stiff valleys, damping to
3.3e11) and in the remedy subset (the omitted
tiered v5 forms and closing polish-2), not in
the batched mathematics. Nothing in this phase
shows intrinsic cost either — 1036's B2
condition remains unmet in both directions.

## 4. The projection — and a defect in the bar

Computed as registered (a sensitivity here,
since exhausted radii enter chain_new at their
full spend — a lower bound for firings that
never completed): chain_new = 3,223 (pooled
mean), projection **13,545,314.59** against
the bar 2,965,191.95 — fails by 4.57×, and the
verdict does not need it.

**I-1038-1 (a defect in 1036's registered pass
bar, found by this phase's arithmetic, owned
here):** through the registered estimator, the
projection at chain_new = 0 — a hypothetical
*free* chain — is **11,144,985.34**, and at
chain_new = 600 it is 11,591,835.34. Clause
(c) was **structurally unpassable for any
stage-0 outcome**: the estimator's raw_c terms
for the unmeasured classes (gap_mid n=374,
u3 n=360, priced at the max-rate convention
12,028.25 with pooled chain_old 4,901.045 →
raw 8,965.10 per radius) total ~10.80M before
any chain cost is added, against a bar of
2.97M. The K2 verdict rests on the uncured
radii alone; but any successor kill-test must
re-register the estimator/bar pair (price the
unmeasured classes from measured structure, or
set the bar on the fallback-addressable share)
before its clause (c) means anything.

## 5. What the anatomy prices

Not charged here (a kill prices successors; it
does not register them):

- **(a) Batched TRF.** Keep the batched
  residual + analytic-Jacobian supply; replace
  the lockstep LM step engine with per-radius
  trust-region steps — the scipy-TRF semantics
  that cure all four firings in scalar form —
  fed by the batched evaluations. Per-iteration
  cost stays 16–28 screens per radius; the
  open question becomes the TRF iteration
  count, for an engine with the chain's own
  step quality.
- **(b) Full remedy order.** Add the tiered
  v5 forms and the closing polish-2 to the
  batched engine (the 4.6156 anatomy names
  the closing polish as load-bearing against
  the strong form's normalisation blindness);
  the v5 Jacobians need analytic forms via
  the same direction machinery.

Either successor is a new stage-0 kill-test
under the discipline, with the §4 bar defect
repaired at registration. Stage 1 (the
instrument build + 337-radii validation) does
not register on a kill.

## 6. Accounting and incidents

Spend reconciliation (exact): per-radius
attributed 12,892 (1036's charge()
convention: build share + eval 4 + jac 12)
+ entry-control initial eval 16 + scalar
cross-check 26 + strong-form overhead 24
(sub_cache / sc_fix_batched charges, which
the as-built engine does not attribute per
radius — 1036's convention) = **12,958**.
224 trajectory lines banked
(`p1038_trajectory.jsonl`); the I-1036-1
repair held — the record is complete at every
sweep, and finalisation never needed it
because the solve ran to budget exhaustion
rather than a cap abort.

- **I-1038-1**: the pass-bar defect of §4
  (1036's registered clause (c) unpassable
  under its own estimator). Disclosed;
  the verdict does not rest on it.

Files: `p1038_entry_control.json`,
`p1038_trajectory.jsonl`, `p1038_projection.json`,
`p1038_anatomy.json`, `p1038_verdict.json`,
`p1038_spend.jsonl`, `p1038_run.log`;
code under `work/` (p1038_lib, p1038_proto —
1036's prototype verbatim plus the banking
hook, diff-verified — p1038_run,
p1038_registration). NO ledger append.
DESK: NO DATA CONTACT.
