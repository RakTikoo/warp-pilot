# Phase 1249 memo — the left-edge DISP campaign

**Verdict: K1 PASS.** All four left-edge radii are cured by displaced-centre
(DISP) writes on BREP, and every per-radius guard is clean. The left-edge
address (1237's reopening condition, gap limb) closes at pointwise strength.
Nothing is adopted by this phase: the cured write set is a candidate for a
separate parent adoption decision with its own full audit. BREP and the 982
member remain NOT FTL-legal; the continuum refusal and every other standing
are untouched.

Registration: `p1249_registration.md` (entry 2438). Machinery:
`p1249_lib.py` — a transcription of `p1244_lib.py` with only plumbing changed
(phase paths, caps, charge/dump/load names, EDGE_RADII); the deciding read
(`point_mp_full`), the write builders and `displaced_writes` are verbatim.
Charge table banked in `p1249_plan.json` before any read (I-1226-1).

## Entry controls — EC-EDGE-4 PASS at diff 0.0

All four radii (verbatim from 1237) reproduced through 1237's route at both
betas {0.97, 1.045}: 0 diffs vs 1237's EC records on every scalar field, 0
sign diffs vs 1152's tables, worst-radius That/block strings identical to
`p1237_anatomy.json`. EC-STACK banked. All four radii non-Type-I at both
betas, worst direction 19 everywhere:

| radius | β=1.045 worst D3n (neg dirs) | β=0.97 worst D3n | M02 (β=1.045) | gap M00−M22 |
|---|---|---|---|---|
| 24.2036185899 | −5.365e-11 (21) | −3.691e-11 | −6.127e-06 | −7.383e-06 |
| 24.2066185899 | −10086.9 (26) | −8691.62 | +50.2234 | +1.6213 |
| 24.2096185899 | −7870.83 (26) | −6781.6 | −44.3589 | −0.1175 |
| 24.2126185899 | −3.4467e-08 (26) | −2.96811e-08 | +9.298e-05 | −7.115e-06 |

Note the anatomy spread: the worst radius carries M02 = +50.22 against a gap
of 1.62; 24.2096185899 carries the flux with the REVERSED sign (−44.36);
the two outer radii are dust-scale in both flux and gap but still non-Type-I
in all or most directions.

## Direction statements — banked before any write

`p1249_direction_statements.json` (with its amendment note; `p1249_plan.json`
carries the matching note). A first banked mechanical rule (orient by each
radius's M02 sign) was corrected BEFORE any write: it was inconsistent with
the plan's parenthetical and underdetermined, because the DISP gap
coefficient is a functional of the background metric functions/frame, not of
the derived block signs — and M02 itself passes through zero across the
complex. OPERATIVE RULE, applied uniformly with no mid-ladder flip:

**DISP− (centre r − 0.0001), k < 0, at all four radii; signed ladder
k = −16, −20, −24, −32.**

Basis: 1244's measured response at the worst radius (DISP− best of the four
attempts; gap coefficient displacement-insensitive to 0.2%); the cure
variable is |gap| vs the line 2|M02|, the signed gap traverses zero
linearly, and the +gap side measured better (−729.7 vs −999.8 at |k| = 16);
the |k| = 16 rung is the 1244 control at every radius. A wrong-way gap
response would have triggered the saturation/reversal stop and been reported
as anatomy. It never did.

## Ladder reads (deciding reads through 1244's route verbatim)

Gap and M02 at β=1.045, worst direction; D3n = worst-dir over all 26 dirs.

**24.2036185899** — cured at k=−16.
| k | gap | M02 | D3n β=1.045 (neg) | D3n β=0.97 (neg) |
|---|---|---|---|---|
| EC | −7.383e-06 | −6.127e-06 | −5.365e-11 (21) | −3.691e-11 (21) |
| −16 | +77.5332 | −0.0290013 | **+169.366 (0)** | **+169.381 (0)** |

**24.2066185899** (the worst radius) — cured at k=−24.
| k | gap | M02 | D3n β=1.045 (neg) | D3n β=0.97 (neg) |
|---|---|---|---|---|
| EC | +1.6213 | +50.2234 | −10086.9 (26) | −8691.62 (26) |
| −16 | +79.1373 | +50.0926 | −729.725 (16) | — |
| −20 | +98.517 | — | −36.5716 (4) | +101.896 (0) |
| −24 | +117.897 | +50.0272 | **+315.083 (0)** | **+376.468 (0)** |

The k=−16 control reproduces 1244's best DISP− read exactly (gap 79.1373,
worst D3n −729.725). The 20–24 crossing extrapolation from 1244 HELD: at
k=−24 the gap 117.897 clears the cure line 2|M02| ≈ 100.05 with M02
essentially untouched (50.03 vs 50.22 at EC) — the cure is carried by the
gap, exactly as the mechanism promised.

**24.2096185899** — cured at k=−20.
| k | gap | M02 | D3n β=1.045 (neg) | D3n β=0.97 (neg) |
|---|---|---|---|---|
| EC | −0.1175 | −44.3589 | −7870.83 (26) | −6781.6 (26) |
| −16 | +77.4305 | −44.4823 | −301.622 (13) | — |
| −20 | +96.8182 | — | **+143.295 (0)** | **+220.685 (0)** |

The uniform k<0 direction was correct here despite the reversed M02 sign:
the gap swung from −0.118 to +77.4 at the control rung and past the cure
line 2|M02| ≈ 89.0 at k=−20.

**24.2126185899** — cured at k=−16.
| k | gap | M02 | D3n β=1.045 (neg) | D3n β=0.97 (neg) |
|---|---|---|---|---|
| EC | −7.115e-06 | +9.298e-05 | −3.4467e-08 (26) | −2.96811e-08 (26) |
| −16 | +77.5565 | −0.0289856 | **+169.578 (0)** | **+169.578 (0)** |

At the two dust radii the write's own flank block dominates the background
(M02 ≈ −0.029 at the cure, the write's signature, against a dust EC flux);
the cure there is the same mechanism at the same control amplitude.

No radius saturated or reversed; no radius needed |k| = 32. Gap rose
monotonically at every radius at every rung.

## Guards — 4/4 clean

Per radius, in 1244's form, on the cure write set (banked as
`p1249_guard_writes_<r>.json`):

- Acceptance: reproduces 1158's arm_b states exactly at all 11 acceptance
  radii — pass=True for all four; independently re-verified against
  `p1158_final_eval.json` at 0 field diffs.
- Recount (965's uniform form vs `p1158_recount.json`): totals 0 at all
  seven rungs {0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0} for all four guards;
  0 row diffs; 0 refined charged during the recounts (no mp adjudication
  fired).

No guard broke on any curing attempt, so no cure is voided.

## Verdict basis

K1 (registered): all four radii cured — worst-dir D3n ≥ 0 at both betas —
with every guard clean. **Met in full.** K1p and K2 conditions do not arise.
1237's reopening condition is discharged on its gap limb: the M02 limb was
decided negatively for the whole bump family by 1244; the gap limb now
cures all four radii at ladder depth ≤ 24, inside the registered ladder.

## Spend

{28 audits / 45,568 screens / 1,716 refined} vs caps {80 / 240,000 /
12,000}. Screens = 45,556 nominal + 12 re-charged across the two
interruptions of I-1249-1 (charged-minus-banked, measured from
`p1249_spend.jsonl`); audits 28 = 4 recounts × 7 exactly; refined 1,716
exact (EC 208 + ladder 364 + acceptance 1,144).

## Incidents

- I-1249-1: the recount drivers were killed twice — a runtime restart
  during recount 3 (24.2096185899) at rung β=0.25 with 1,275/1,627 rows
  banked, and the coordinator's own wrapper timeout during recount 4
  (24.2126185899) at rung β=1.0 with 925/1,627 rows banked. Both times the
  resumable driver relaunched from banked progress (the I-1244-1 pattern);
  12 screens re-charged in total; no deciding read lost or altered; every
  completed rung total was 0 before and after each relaunch.
- Inherited p752 RuntimeWarning (log of a negative argument at r < 2M,
  clamped) in driver logs only; no read affected.

## What remains

- Adoption of the four-write set into a successor member is a SEPARATE
  parent decision with its own full audit; this phase adopts nothing and
  the write set's behaviour away from the four radii and their guard sets
  is unmeasured beyond the guards run here.
- The continuum refusal (Gate-69 clause (3)) is untouched by this result;
  the left-edge cure is a pointwise result at the four radii at the two
  registered betas, not a continuum statement.
