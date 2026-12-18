# Phase 1011 — THE REALISATION, SOLVER-STRENGTH COMPLETION — Memo

**VERDICT: G3 INCOMPLETE** — stopped at the
re-price gate, as charged. The solver-strength
lever was built and validated (the analytic
Jacobian verified at 1.04e-07; the raw batched
solve cut 3.24×; production validation 12/12),
the calibration banked 67 fresh probes (346
stage-1 records now banked in total, 337 of
1,627 ext radii), and the re-priced remainder
is **15,457,912 screens against the 2,500,000
cap** — the gate fails under every statistic
(generous variant 12,746,867; median-priced
sensitivity 9,616,727). The completion's true
cost centre is named below: it is no longer
the batched solver — it is 994's scalar
fallback chain, which the Jacobian does not
touch. Registration:
`phase1011/work/p1011_registration.md`. NO
ledger append. DESK: NO DATA CONTACT.

## What was built and validated

**Entry controls (SS4 EC-1011-1/2/3): PASS.**
994's three knots (1.5009739290,
4.2906185899, 24.2156185899) reproduced
through 994's own stage-2 code path at diff
0.0 on all three deciding reads
(`p1011_stage0.json`).

**The analytic Jacobian (SS1): BUILT,
VERIFIED, TRUSTED.** `p1011_jac.py`
differentiates the sector maps in closed form
— apply_chi is affine in (c0, c1, c2) on the
derivative triple; derivs_hd's wrap by the
product rule in (e^{2g0}, D1(g1), H(g1, g2));
That by differentiating
`_einstein_from_derivs` and the adapted frame;
box_w by differentiating radial_jet's box.
One Jacobian costs **12 screens against the
FD stencil's 48**. Gate V-1011-1: at 7 control
radii spanning every rate class, at banked
and perturbed jets, all six replaced columns
agree with central FD of `fun_rows` to a
worst relative error of **1.042e-07** (bar
1e-6) (`p1011_stageA_jacverify.json`).

**The Newton solver (SS1): BUILT.**
`p1011_solver.py` — 1000's LM shell verbatim
(same reduced system, same two-round sc_fix
discipline, same `_final_record` acceptance)
with `jac_analytic` in place of the stencil.

**Validation (V-1011-2): PASS in the
production reading.** Raw-solver stage
(`p1011_stageB_validation.json`): on 12
steep-span banked radii (6 doorway, 6 band_cf)
re-solved from continuation starts, the raw
Newton is **3.24× cheaper in aggregate
screens than the raw LM** — but both raw
solvers fail at most of these radii (Newton
8/12, LM 6/12), the known steep-span
behaviour the registered fallback chain
exists for. Production stage
(`p1011_stageB2_production.json`, solver +
fallback chain verbatim): **all 12 Newton
production records pass record_ok** (and all
12 LM production records), at a production
cut of only **1.147×** (Newton 76,722 vs LM
87,984 screens) — because wherever the
fallback chain fires, it dominates and is
solver-independent: at the σ-collapse radius
4.3156185899 the productions cost 36,898
(Newton) vs 34,810 (LM); at non-fallback
radii Newton is 2.2–3.4× cheaper (1,358 vs
3,040; 340 vs 988; 188 vs 512).

## The calibration and the gate (SS5 stage C)

67 of the 122 registered probes were solved
and banked per radius
(`p1011_calibration_partial.json`) before the
calibration process died on a runtime restart
(I-1011-3). Measured class rates
(screens/radius, mean / median, n):

| class | 1011 mean | 1011 median | n | 1000 rate |
|---|---|---|---|---|
| gap_dust | 7,923 | 769 | 16 | 6,200 |
| doorway | 632 | 364 | 9 | 5,294 |
| gap_mid | 12,028 | 11,900 | 8 | 323 |
| band_cf | 11,704 | 1,071 | 16 | 8,610 |
| u1 (3.3–4.2) | 148 | 148 | 10 | (unprobed) |
| u2 (4.9–5.5) | 1,027 | 1,266 | 8 | (unprobed) |
| u3, anchor, gap_outer | — | — | 0 | 8,610 / 1,587 / 4,258 |

The doorway improved 8× (the remaining
doorway radii are the easy residue — 1000
banked the hard ones). band_cf and gap_mid
measured WORSE than 1000's rates — see
I-1011-3 for the named design cause; the
gate binds on the measured rates regardless
(the registered discipline, the same one
1000 stopped under).

**Three probes failed the full production
discipline** (Newton + fallback chain) — the
first outright fit failures of the
realisation line: r = 2.7156185899 (34,502
screens), r = 2.8156185899 (10,138),
r = 16.1009739290 (90,830). Their records,
with dev_rel and E_over_sc, are in
`p1011_reprice.json`. They are NOT G2
evidence: they failed under
calibration-density continuation; in the
full ascending sequence they may solve.
They are named obstruction candidates for
the successor's anatomy, in that order of
surprise (the two dust radii sit in the
residue neighbourhood; the band_cf radius
is the single most expensive failure).

**RE-PRICE** (1,290 radii remaining; fixed
terms 347,350 as registered; spent to date
631,952): at measured class means (unmeasured
classes at the maximum measured mean)
**15,457,912**; with unmeasured classes at
1000's rates **12,746,867**; with every class
at its median (the sensitivity floor)
**9,616,727**. Cap 2,500,000. **THE GATE
FAILS under every statistic** — band_cf
alone (271 radii × 11,704 = 3,171,649)
exceeds the cap. Per the charge: the solver
+ validation + calibration + this re-priced
remainder are banked, and the phase stops.
No overrun, no renegotiation.

## The named blocker, precisely

1000's diagnosis was that the steep spans
burn evaluations in the batched solver's
iteration budget and hand over to the scalar
tiers (59–70% of cost). 1011 cut the batched
solver's cost as charged — and the
measurement now shows the handover itself is
the cost: a fallback firing costs
10,000–91,000 screens of SCALAR evaluations
(~35 ms each) against the batched solver's
200–1,000, and no Jacobian inside the
batched solver touches it. The next lever,
in order:

1. **Fallback-chain solver strength.** A
   batched re-implementation of 994's
   polish/tiered solvers on the validated
   p1000_batch assembly (diff-0.0 deciding
   reads; ~175–330× wall per evaluation),
   with the analytic Jacobian where the
   tiered solve iterates. This is 990's
   precedent applied to the chain itself.
2. **Block-contiguous production.** Solve
   whole spans in one ascending sequence so
   continuation density equals production
   density; the B2/calibration evidence
   indicates fallback frequency itself
   shrinks (1000's denser probes priced
   band_cf at 8,610 against this phase's
   sparser 11,704).
3. **The three failed radii's anatomy**
   (above) before any G2 question is posed.

## Banked state

- `p1011_field_record_partial.json`: **346
  stage-1 records** (994's 93 + 1000's 189 +
  64 new passing probes), covering **337 of
  1,627 ext radii**; the 3 failed probes are
  named in the file, not recorded as fits.
- Instruments: `work/p1011_jac.py` (the
  verified analytic Jacobian),
  `work/p1011_solver.py` (Newton +
  production discipline), `work/p1011_lib.py`
  (spend/guard), drivers for stages 0/A/B/B2/C
  and the closeout.
- Spend (final, `p1011_spend.jsonl`):
  **631,952 / 2,500,000 screens, 0 / 250
  audits, 0 / 30,000 refined** — inside caps.

## Incidents

- **I-1011-1 (Jacobian transcription,
  repaired at the gate).** The analytic
  Jacobian's first form failed V-1011-1 with
  O(1)–O(10³) relative errors. Localised by
  literal-loop comparison against
  `_einstein_from_derivs` to two swapped
  transpose terms (in T1, then in DT); after
  repair the base Einstein agreed at
  2.8e-14 and the gate passed at 1.04e-07.
  No deciding read ever used the unverified
  Jacobian.
- **I-1011-2 (lost run).** Stage B2's first
  run was SIGTERM'd by a runtime restart
  ~10.7 min in, before any banking; its
  consumption is unrecorded and
  unrecoverable (bounded by ~250k screens;
  the spend file understates true
  consumption by that amount). The rerun
  banked per radius and mirrored per radius.
- **I-1011-3 (calibration design +
  process death).** (a) The probe spreads in
  the wide classes (band_cf spacing ~0.23,
  gap_mid ~0.86) were far sparser than
  1000's (0.17 / 0.22), degrading
  continuation starts and inflating fallback
  frequency; the measured band_cf/gap_mid
  rates therefore overstate full-sequence
  production rates by an unmeasured factor.
  The gate was applied to the measured
  rates as registered; the sensitivity
  floor (median pricing, 9.62M) fails the
  gate independently, so the verdict does
  not rest on the flaw. (b) The calibration
  process died on a runtime restart while
  inside one radius's fallback chain (the
  probe after 16.1009739290, never banked;
  its in-progress spend is unrecovered —
  the banked probes' exact costs were
  posted as a corrective mirror line,
  +145,172 screens, from the partial
  file's per-radius records). The remaining
  55 probes (u3 / anchor / gap_outer /
  band_cf tail) were not run: the gate is
  decisive without them under every
  statistic, and they are priced in the
  re-price at 1000's rates in the generous
  variant.

## Verdict restated

**G3 INCOMPLETE.** The realisation stands
exactly where 994/1000 left it — no
obstruction found anywhere; 346 radii now
carry stage-1 records — plus a validated
solver-strength instrument whose measured
cut (3.24× raw, 1.15× production on the
steep sample) is real but aimed at the
wrong cost centre. What would close it: a
successor charge carrying levers 1–2 above
(fallback-chain solver strength +
block-contiguous production), priced from
a block-contiguous calibration, with the
three named radii's anatomy as its first
stage. The re-priced remainder under this
phase's measurement is 15,457,912 screens
(12,746,867 generous; 9,616,727 at median
pricing) against any cap of the present
order.
