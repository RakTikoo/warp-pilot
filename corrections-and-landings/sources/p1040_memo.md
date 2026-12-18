# Phase 1040 — THE BATCHED TRF KILL-TEST — Memo

**VERDICT: Y2 KILL — of the 5x proposition as
registered, NOT of the engine.** The batched TRF
engine, running the chain's FULL remedy order,
cures **all four** sample firings — the first
instrument ever to do so on this sample — at
per-firing costs 5.3–6.6x below the scalar chain
on the same firings. But the pooled per-firing
cost (chain_new = 2,233) misses the repaired,
extremes-checked bar (<= 1,023.15) by 2.18x, so
the registered pass condition fails and the 5x
proposition dies at the measured speedup. The
anatomy below separates the engine's result from
the bar's construction; both are stated at exact
strength. Registration:
`work/p1040_registration.md`. Spend:
**9,540 / 15,000 screens** (hard cap respected;
the solve completed — no radius was cap-stopped),
0 audits, 0 refined
(`results/p1040_spend.jsonl`). 536 trajectory
lines banked (`results/p1040_trajectory.jsonl`).
NO ledger append.

## 1. Entry controls — all pass

- **EC-A** (the supply path): full_eval_batched
  at the banked raw jets reproduces the banked
  starting reads at diff **0.0** on all four
  radii (dev_rel and the E_over_sc vector).
- **EC-B** (the new v5 batched machinery, verified
  before any deciding use), at each radius's raw
  jets: sc_fix_batched vs the scalar sc_fix_of —
  scaled diff **0.0** on all four; the batched v5
  residual vs the scalar-assembled residual
  (make_reduced's assemble_w) — scaled diffs
  0.0 to 9.4e-14 (bar 1e-9); the analytic v5
  Jacobian vs central FD of the batched residual
  at the scalar's own stencil — worst scaled
  error **2.86e-08** (bar 1e-6; FD truncation
  scale, the same scale as 1036's jac17
  verification). The v5 stage's deciding use is
  validated.

## 2. Per-radius verdicts — all four cured

| radius | banked chain | TRF engine | x | cured at |
|---|---|---|---|---|
| 4.6156185899 | 358 | **67** | 5.3x | polish-1 |
| 12.5009739290 | 9,742 | **1,591** | 6.1x | polish-1 |
| 12.9509739290 | 10,318 | **1,555** | 6.6x | polish-1 |
| 4.3156185899 | 35,966 | **5,719** | 6.3x | polish-2 |

Every cured record's deciding reads cross-checked
through the SCALAR instrument: diffs 0.0, 0.0,
0.0, 4.7e-14 — all <= 1e-9. Against 1038's three
stalls, radius by radius: the cheap firing the
LM blind-converged on (exhausted at 3,991 with
the acceptance eo unmoved) is cured by polish-1
in 67 screens; the crawl radius (LM extrapolated
~4e5 screens) is cured by polish-1 outright; the
frozen-strong radius is cured by the full order
(S3). Three of four firings never leave polish-1:
with per-radius TRF steps and analytic
Jacobians, the polish form — at the solution's
own deciding scales — is far stronger than
either the scalar chain's FD iteration economics
or the lockstep LM suggested.

## 3. The sigma-collapse radius — the bridge works

r = 4.3156185899, stage by stage (real screen
deltas from the banked trajectory): polish-1
burns 3,600 and fails (dev 9.43e-03, eo 0.97);
v5-cont 1,028 (dev 1.97e-06, eo still over);
v5-zero 484 (dev 3.38e-10 — at floor — but eo
stuck at 0.546, the sigma-scale signature);
strong 28 and strong-2 28 — **TRF exits almost
immediately at both: the strong form is already
at its own sc_fix-normalised floor** (1038's
blind spot, reproduced in miniature, and cheap
precisely because the form cannot see the
residual it is blind to); then **polish-2 — the
closing polish on the current solution's own
deciding scales, the stage the killed prototype
omitted — cures the radius in 540** (dev
4.99e-09, eo 6.69e-11). The registered bridge
(registration S2: keep sc_fix verbatim, bridge
the blindness with the full remedy order) is
confirmed by the trajectory, not merely
asserted.

## 4. The projection — and exactly what the kill is

Registered estimator (repaired per I-1038-1 and
the standing extremes rule; registration S3):
C(chain) = sum_c n_c * fb_c * chain_c over the 8
completion classes, unmeasured classes at
measured class means, identically on both sides.
C_old = 3,580,532.20; expected firings F =
699.9028; bar chain_new <= 1,023.15. Extremes
check printed at registration and reproduced in
`p1040_projection.json`: a free chain passes
(C_new = 0), the current chain fails
(C_new = C_old).

Measured: chain_new = 2,233.0 → C_new =
1,562,882.98, ratio **0.4365** — a 2.29x cut in
the chain-addressable completion cost, against
the 5x the bar demands. **Y2.**

The bar's construction, stated plainly because
it decides what this kill means: chain_new is
the pooled mean over a sample deliberately drawn
from the chain's EXPENSIVE TAIL (1036's sample:
the four radii's own banked chain costs are 358,
9,742, 10,318, 35,966 — mean 14,096), while the
bar is one fifth of the GLOBAL pooled chain_old
(4,901.05 per firing over all 111 banked
firings). Like-for-like on the sampled firings,
the engine's cut is 14,096 → 2,233 = **6.31x** —
over 5x. Against the registered bar's global
denominator it is 2.29x on C. Both figures are
arithmetic on the same banked numbers; the
verdict binds on the registered bar, and under
it the 5x proposition is dead. What is NOT
killed: the engine (it cures everything the
chain cures, at 5.3–6.6x per firing on the
hardest firings in the record), and the batched
supply (exact, again). Nothing in this phase
shows an uncured firing or an intrinsic cost.

## 5. What remains — priced, not charged

- **Stage 1 at the measured speedup** (a parent
  re-pricing decision; this phase's bar said 5x
  or nothing): build + 337-radii validation
  ~10,000–20,000 screens plus re-running the
  ~111 banked firings at ~2,233 ≈ 248,000 —
  buying a chain-addressable completion cut of
  3,580,532 → 1,562,883 (saving 2,017,649) and a
  total completion (repaired pricing) of
  ~12.13M against the 14.07M baseline. The
  completion stays over any cap of the present
  order regardless: ~10.2M of it is raw
  (non-chain) production cost, which no chain
  instrument touches. The chain was never the
  whole wall — at the measured numbers it is
  now the smaller half of it.
- **On the instrument axis, nothing material
  remains untried.** The supply is exact; the
  step engine is the chain's own TRF; the full
  remedy order is in and its closing stage is
  load-bearing (S3). The residual cost is TRF
  iteration counts on the stiff forms (polish-1
  at the sigma-collapse radius spends 3,600
  reaching a failed basin) at per-iteration
  economics already at the acquitted 16 screens
  (vs the scalar chain's 52) — the mathematics'
  iteration count at the chain's own step
  quality, not implementation overhead.

## 6. Accounting and incidents

Spend reconciliation (exact): attributed
per-radius costs incl. build shares 8,932 +
EC-A initial eval 16 + EC-B 488 + scalar
cross-checks 104 = **9,540** (the 44-screen
cache build sits inside the per-radius build
shares). The cap guard read the cumulative
spend file inside every residual/Jacobian
evaluation and never tripped. 536 trajectory
lines banked — every Jacobian evaluation and
every stage transition, so the record is
complete at iteration granularity.

- **I-1040-1** (cosmetic, disclosed): the
  EC-B verification's Jacobian calls banked
  trajectory lines under the stage label
  'init' (the contexts' pre-solve stage). No
  deciding read is affected; the lines are
  identifiable by their seq range (before the
  first radius's 'start' line).

Files: `p1040_entry_control.json`,
`p1040_trajectory.jsonl`, `p1040_projection.json`,
`p1040_anatomy.json`, `p1040_verdict.json`,
`p1040_spend.jsonl`, `p1040_run.log`; code under
`work/` (p1040_lib, p1040_engine, p1040_run,
p1040_registration). NO ledger append.
DESK: NO DATA CONTACT.
