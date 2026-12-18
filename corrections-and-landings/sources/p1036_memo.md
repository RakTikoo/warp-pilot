# Phase 1036 — THE REALISATION INSTRUMENT — Memo

**VERDICT: B3 INCOMPLETE** — stage 0 neither
passes nor kills the idea. Every entry control
passes exactly; the profiling anatomy is
complete and decisive; the prototype ran with a
verified-correct analytic Jacobian but the
stage-0 budget — allocated by the registered
sequence (controls, then profiling, then raw
regenerations) — exhausted 1,640 screens into
the solve, before any sample radius crossed
record_ok. Pass-bar clauses (b) and (c) are
unmet; stage 1 is not entered. The B2 fail
condition is affirmatively not met (see §4).
Registration: `work/p1036_registration.md`.
Spend: **9,970 / 10,000 stage-0 screens** (hard
cap respected), 0 audits, 0 refined
(`results/p1036_spend.jsonl`). NO ledger append.

## 1. Entry controls — all pass, exactly

- **EC-A** (994's stage-2 deciding reads at
  1.5009739290, 4.2906185899, 24.2156185899,
  through 994's own stage-2 code path): diff
  **0.0** on dev, E_over_sc and CONS at all
  three knots. 189 screens — identical to
  1011's stage-0 cost for the same controls.
- **EC-B** (batched vs scalar evaluation
  identity at banked jets, 10 covered radii
  across 7 regions plus the σ-collapse radius
  4.3156185899, the profile radius
  12.500973929 and the residue radius
  2.5906185899): diffs **0.0** at 8 radii,
  ≤ 1.31e-16 at the other two — summation-order
  scale, far inside the 1e-9 bar. The batched
  assembly's deciding reads ARE the scalar
  instrument's reads. (Incident I-1036-3: the
  u1/u2 ranges contributed no pick — their
  covered records are vacuum-tier.)
- **EC-C** (one complete original production
  firing at 4.6156185899 through 1011's B2
  path): raw_ok False, raw **884**, prod
  **1,242**, prod_ok True — every banked value
  reproduced exactly. The original chain is
  intact and its accounting is deterministic.

## 2. Profiling — where the cost sits

From banked production records (no spend;
`p1036_stage0_profile.json`): over 1000's 189
calibration productions, the fallback chain
fired **98 times** and consumed **415,626 of
824,818 production screens (50.4%)**. Firing
costs given firing: median 2,031; 40 firings
≤ 1,000 (the polish alone fixes them); 35 in
1,000–5,000; **23 over 5,000**, up to 38,995 —
the expensive tail sets the class means that
price the completion (1011's re-price:
band_cf mean 11,704 against median 1,071).
Fallback share of class cost: band_cf 0.70,
doorway 0.59, gap_outer 0.39, anchor 0.32,
gap_dust 0.31.

The instrumented chain run at
r = 12.500973929 (banked chain cost 9,742;
the Newton raw record first regenerated at
exactly its banked 932 screens, ok False)
localises the cost inside the chain:
**polish-1 — the chain's first stage — alone
burned the entire 2,600-screen abort budget**
(2,601 screens; 1,301 that_of calls ≈ 650
residual evaluations ≈ 50+ TRF iterations)
without finishing its first outer round. The
per-iteration arithmetic is structural: each
TRF iteration of solve_polish / solve_strong
costs 13 residual evaluations — 1 residual +
12 for the central-FD Jacobian over the six
χ/σ columns — so **~92% of the stage's cost
is finite-difference Jacobian stencils**
(48 of every 52 screens). The v5 tiers are
cheaper per iteration (forward FD, 6 evals)
but the same genus. The expensive path is not
a rare branch: it is the chain's ordinary
iteration, priced by its stencil.

## 3. The prototype — what ran, what is proven

The prototype (registration stage 0b,
`work/p1036_proto.py`) is a lockstep batched
LM over the chain's own 17-row polish and
strong residual systems: residuals for the
whole batch in single `full_eval_batched`
calls, Jacobians analytic — the χ/σ columns
from 1011's verified direction machinery,
charged at 1011's registered 12 screens per
radius per Jacobian. Per-iteration economics:
**16–28 screens against the scalar chain's
52** (a structural 2–3.25× before any
iteration-count effect).

All four sample radii's Newton raw records
were regenerated at exactly their banked B2
costs (932 / 932 / 948 / 884, all ok False)
and are banked in `p1036_stage0_raws.json`.
The solve then ran 1,640 screens (~16–24
lockstep sweeps over the 4-radius batch)
before the stage-0 guard stopped it: **no
radius crossed record_ok**, and the driver's
abort path discarded the in-flight trajectory
(incident I-1036-1, owned — improvement vs
stall is not knowable from the record).

One discriminating diagnostic was run inside
the cap (115 screens): **jac17 verifies**.
Against central FD of the same 17-row
residual at 12.500973929 (raw jets, polish
round-1 scales), the analytic Jacobian's
worst relative error over the sector rows is
**2.77e-09** — FD truncation scale; per-column
3e-12…2.8e-09; the reg block exact
(`p1036_stage0_jacdiag.json`). The prototype's
non-convergence in its window is not a
Jacobian defect. What remains open is purely
the iteration count the LM needs on this
stiff form from failed starts — the scalar
polish's own TRF needed >50 iterations for
its first round at the profile radius, so a
~20-sweep window was never going to settle
it either way.

The projection (pass-bar clause (c)) could
not be computed — it prices chain_new from
completed prototype firings, of which there
are none. Its basis was verified
independently: the registered baseline
reconstruction reproduces 1011's
fit_measured = **14,478,609.75 at diff 0.0**,
and chain_old by class is banked (pooled mean
4,901 over 111 firings; band_cf 8,399, n=30;
gap_dust 3,085, n=20; anchor 2,062, n=8;
gap_outer 1,906, n=28; gap_mid/u1/u2/u3 have
no banked firings under 1011's region split
and take the pooled mean per the
registration). The bar stood at 2,965,191.95.

## 4. Why B3 and not B2

The charge's stage-0 fail condition is: *the
cost is intrinsic to the mathematics, not the
implementation — e.g. a genuinely sequential
solve with no batch structure.* The
measurement says the opposite. The chain's
cost is ~92% FD-stencil evaluations inside
iterations whose residual systems are
per-radius independent (batchable by
construction — EC-B) and whose Jacobians
exist in closed form and verify (jac17,
2.77e-09). Nothing sequential or intrinsic
was found anywhere in the chain. The
kill-test's question — *can the batched
replacement price the completion ≥5× down* —
is therefore still open, and it is open for
an accounting reason (the registered sequence
spent 8,215 of the 10,000 before the solve
began: 1,852 controls, 3,566 profiling,
2,797 raw regenerations), not a physical one.
That is an incomplete, with the remainder
priced — not a kill.

## 5. The priced remainder

Banked assets that make the re-run cheap:
the four raw records (sunk 3,716 screens —
a re-run regenerates nothing), the verified
jac17 and prototype driver, the passed
controls, the estimator basis.

**Kill-test completion (stage 0b re-run):**
the same four-radius sample from the banked
raws, per-sweep trajectory banking (the
I-1036-1 fix, zero screens of code), the
iteration budgets as built (polish 2×50
sweeps; strong 80+40). Measured lockstep burn
~100–145 screens per sweep for the batch.
Expected case — exact-Jacobian GN iteration
counts in the range 1011's Newton showed on
the reduced system (12–60 per form):
**~5,000–12,000 screens**, returning a
per-radius verdict (crossed at cost X, or
exhausted at the registered iteration cap —
a measured non-crossing, which would then be
real kill evidence for that radius's form).
Worst case (every radius exhausting every
budget): ~24,000–32,000. A re-charge at a
15,000-screen stage-0b cap settles the
kill-test in the expected case.

**If the re-run passes:** stage 1 prices
separately — deciding-read validation over
the 337 covered radii ~10,000–20,000 screens,
plus re-running the covered set's ~98–111
banked firings through the instrument at
prototype prices. The completion campaign
registers on the stage-1 cost table, as
charged.

## 6. Incidents

- **I-1036-1** (driver flaw, owned): the
  prototype abort path discarded the
  in-flight trajectory (Z, reads, iteration
  counts). No deciding read was affected —
  no radius crossed and nothing was banked
  as a fit — but the solve's progress is
  unknowable from the record. Successors
  bank per sweep.
- **I-1036-2**: the first prototype run
  crashed on a shape error (cache W is
  (K,3); jac17 initially read W[0] as a
  scalar). Fixed before any deciding use;
  the crashed run's 44 cache-build screens
  sit inside the stage0-proto-solve spend
  line; the spend file is exact throughout.
- **I-1036-3**: EC-B's region picks required
  non-vacuum banked records; u1/u2
  contributed none (vacuum-tier covered
  records). The identity claim rests on the
  10 radii actually read.

Files: `p1036_stage0_ec.json`,
`p1036_stage0_profile.json`,
`p1036_stage0_proto.json`,
`p1036_stage0_raws.json`,
`p1036_stage0_jacdiag.json`,
`p1036_verdict.json`, `p1036_spend.jsonl`;
code under `work/` (p1036_lib, p1036_proto,
stage-0 drivers). NO ledger append.
DESK: NO DATA CONTACT.
