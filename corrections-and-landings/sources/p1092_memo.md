# Phase 1092 memo — THE FATTENING AT THE NEW ADDRESS

Charge: ledger entry 2164. Caps 55 audits / 9,000
screens / 1,100 refined. **Spend: 43 / 8,507 / 880.**
Verdict: **F1-INCOMPLETE (envelope-stopped)** — the
fattening landed and T = 19.84 CARRIES OUTRIGHT on the
fattened path; the QS record is 7 of 12 dirty points
complete, all clean, stopped by the registered guard
with the remainder priced below. The fattened path
(156 writes) is banked at
`phase1092/results/p1092_path.json` under the
registration's section-8 rule. **T\* ≤ 19.84** for the
fattened path.

## Entry controls (stage 0; all reproduction, diff 0.0)

EC-PATH, EC-A, EC-B all pass. EC-A: fresh probes
reproduce 1089's descent record exactly — T = 24.8
carries (debt 0), T = 19.84 fails with debt 8, slice
records and all 8 attributions equal diff 0.0 (QS
margins +3.598e-06…+3.862e-06). EC-B: all 112 masked
reads of 1090's channel record reproduce diff 0.0;
the DEV share recomputed from the fresh reads is
exactly 1.0 (telescoping, LOO and ALONE forms);
EMPTY-mask margins equal EC-A's qs_mm. Stage-0 spend
14 / 820 / 8, exactly the registered price.

## The lift model (stage 1a)

Instrument: `ScaledDevSurface` — ChannelSurface at
the FULL mask with the device-owned (DEV) terms
scaled by λ. IC-L1 (λ = 1 ≡ ChannelSurface FULL) and
IC-L2 (λ = 0 ≡ ChannelSurface FULL ∖ {DEV}) pass
float-exactly (max abs diff 0.0) at all 8 attaining
points; the λ = 0 / λ = 1 endpoint reads reproduce
EC-B's LOO_DEV / FULL reads diff 0.0. Bisection on
the auditor's deciding statistic at T = 19.84
(bracket ≤ 0.05, monotone at every point):

| point (u, radius) | λ\* | frozen mm | M\* = frozen/λ\* × 2.0 |
|---|---|---|---|
| 0.5, 24.1156185899 | 0.96875 | 3.862312563025248e-06 | 7.973806581729544e-06 |
| 0.5, 24.1406185899 | 0.9375 | 3.767758156303721e-06 | 8.037884066781271e-06 |
| 0.5, 24.150973929 | 0.90625 | 3.728643892232694e-06 | 8.228731348375601e-06 |
| 0.5, 24.1656185899 | 0.875 | 3.6734406080997197e-06 | 8.396435675656502e-06 |
| 0.6, 24.1156185899 | 0.96875 | 3.7910265335695155e-06 | 7.826635424143517e-06 |
| 0.6, 24.1406185899 | 0.90625 | 3.6944808122713608e-06 | 8.153336965012659e-06 |
| 0.6, 24.150973929 | 0.90625 | 3.654503051552691e-06 | 8.065110182736973e-06 |
| 0.6, 24.1656185899 | 0.875 | 3.5980369181938837e-06 | 8.224084384443163e-06 |

Read of the model: λ\* ≈ 0.875–0.969 — the attaining
points tolerate ~90% of the DEV defect; the T = 19.84
kill was a ~3–14% overshoot of the Type-I tolerance
at those points (consistent with the banked
im_over_scale 0.060–0.162). The required lift was
small: a floor of ≈ 7.8–8.4e-06, about 2.1–2.3× the
frozen margins. Targets were filed in
`p1092_liftmodel.json` before any write was posed,
as registered.

## The construction (stage 1b; 1034's genus)

ONE arm-B round sufficed. Round A: design instant
β_j = 1.125, segment [1.075, 1.125]; recount at β_j
debt 0, targets = the 4 attaining radii alone; the
cluster solve was accepted with assembled residual
exactly 0.0; **16 writes** committed (path 140 →
156). The genus maximises rather than aims, and it
overshot the modelled floor by ~175,000× — the same
behaviour as 1034's round (1.78e-05 → 1.1595 there):

- frozen dir-17 mm after: **1.44651…1.45065** at all
  8 attaining pairs (targets ≈ 8e-06);
- radius-wide non-vacuum minima after:
  **1.24467…1.26694** (both slice βs, all 4 radii);
- frozen n_bad = 0 at every attaining radius;
- the T = 19.84 FULL-mask TD statistic is clean at
  all 8 attaining points (acceptance clause (ii)).

Acceptance met on all three registered clauses
after round 0; round B was not needed. The dirty
set, measured by float-exact spec comparison
against 1086's path, is exactly the expected 12
points {1.08, 1.09, 1.1, 1.125, 1.15,
1.1706400000000001, 1.175, 1.1875, 1.2, 1.225,
1.2332531754730547, 1.25}. Stage-1 spend was far
under the registered envelope (cumulative after
stage 1: 15 / 1,885 / 12).

## The deciding probes (stage 2)

- **T = 19.84 on the fattened path: CARRIES
  OUTRIGHT, debt 0** — f64 debt 0 on all 7 slices
  (no point even flagged, so no adjudication was
  needed); per-slice Tier M nonvac
  3.45e-15…3.17e-14. Debt before: 8 (EC-A).
- **T = 24.8 carry control: carries, debt 0**
  (f64 debt 0 on all 7 slices).

## The QS record (stage 3)

Fresh `audit_instant_true992` at the dirty points
in the registered priority order; the 16 non-dirty
points inherit 1086's record by spec-identity.
**7 of 12 fresh audits ran, all debt 0, reposed_ok,
carries** — β = 1.125, 1.1706400000000001, 1.08,
1.09, 1.1, 1.15, 1.175 — and at every audited point
Tier_M_nonvac is identical to 1086's banked value
(the fattening moved the attaining cluster's floor,
not the grid-wide attainer). The guard (2 / 900 /
150 per audit, consulted before each audit) stopped
the stage before β = 1.1875: cumulative screens
8,507 + 900 > 9,000. **Remainder: 5 points
{1.1875, 1.2, 1.225, 1.2332531754730547, 1.25},
priced 10 audits / 4,230 screens / 620 refined** at
the measured per-point rate (2 / 846 / 124 — every
stage-3 audit cost exactly that). No neighbour
break anywhere audited.

## Incidents (on the face)

- **I-1092-1 (own code, no deciding read affected):**
  after round A's acceptance was banked, the
  dirty-set measurement crashed on the write dicts'
  string `profile` key (`float('sigma')`) in my
  `spec_differs`. Fixed (type-aware comparison);
  a second latent defect in the same driver — the
  resume path would have re-entered the round loop
  on the pre-round acceptance — was fixed in the
  same pass. Stage 1 then resumed from the banked
  records: no deciding read was repeated, lost, or
  altered; the acceptance reads and the round stand
  as first measured. The deciding instruments
  (992/998/1003/1018 lineage modules) were never
  touched.
- No other incidents. No entry control failed; the
  λ instrument's internal controls passed
  float-exactly; the spend guard was never
  approached outside stage 3's registered stop.

## What is priced next (successors)

1. **The QS completion** (upgrades this verdict to
   F1 as registered): the 5 remaining audits at
   10 / 4,230 / 620. Small; chargeable as a
   completion phase at its own registration.
2. **The continued descent** on the fattened path:
   next rung T = 15.872 (×0.8), then ×0.8 rungs;
   per rung a probe (7 audits / 350 screens /
   ≤ 8 refined) + attributions, plus a fattening
   renewal round (~1 audit / ~1,000–5,200 screens
   at this phase's measured round cost) if the
   DEV setter follows the path down — priced per
   rung at its own registration.
3. The schedule re-timing genus (attacking β̇ at
   the S-plateau crossing) is NOT needed for this
   address — the fattening genus carried it — and
   remains unpriced-but-named for any future
   address where the modelled floor is unreachable.

## Standing, stated plainly

The fattened path (156 writes) carries the pose at
T = 19.84 outright on the TD ladder's deciding
reads, with the frozen floor at the old kill
address raised from ~3.6–3.9e-06 to ~1.45. Its QS
record holds at every point audited (23 of 28 grid
points: 7 fresh + 16 inherited); the last 5 fresh
audits are priced and unfunded under this phase's
caps, which is the only sense in which the verdict
is incomplete. This is a steady-pose audit result
at one rung of the descent ladder — not an
FTL-legality claim; Gate-70 does not sit (the base
member's continuum defence is still refused, and
the pose's TD audit is the 1003 form as everywhere
in this line).
