# Phase 1112 memo — THE F17 FATTENING

Charge: ledger entry 2186. Caps 115 audits / 30,000
screens / 4,300 refined. **Spend: 32 / 4,573 / 461 —
inside every cap.** Verdict: **F3 (branch ii — the
fattening breaks the QS record).** The fattened path
is NOT banked; the standing descent path remains
1105's (`phase1105/results/p1105_path.json`). The
working-path record stands at
`phase1112/results/p1112_path_working.json`
(172 writes).

**One-sentence anatomy:** the fattening did exactly
what the lift model said at its design instants —
F17 is cleared at the T = 12.6976 rung and cluster C
is untouched — but the batch-1 writes were solved at
one instant (β_j = 1.04077) and their partial-ramp
and fully-on states at the same radii are
frozen-broken at every other β the ladder reads, so
the QS record fails on its first audit (β = 1.0,
debt 78). The genus as posed is pointwise-in-β; the
record is not.

## Entry controls (stage 0; all pass)

- **EC-1112-PATH**: 1105's path record-equal (156
  writes, max dev 0.0, min width
  0.050000000000000044); 1105's QS record holds
  28/28.
- **EC-1112-F17SET** (record-level): the F17 set
  extracted from `p1105_probes.json` — the 5
  registered triples, all typeI_mp False; C sets
  18 (T12.6976) / 5 (T15.872, dirs {4, 7, 14, 20,
  22}); control set_equal True; the five F17
  attribution qs_mm equal registration section 1
  diff 0.0 (+3.798e-06…+4.887e-06).
- **EC-1112-T15.872 / EC-1112-T12.6976** (live):
  fresh probes on 1105's path reproduce 1105's
  banked records canon-equal (probe entries,
  slices, adjudications, attributions; debts 5
  and 23).
- **EC-1112-ECB**: the 70 masked reads at the 5
  attaining points — DEV share **exactly 1.0** in
  all three forms (tele / LOO / ALONE, im
  statistic) at all 5 points (1104's carrier
  re-verified on the current path); EMPTY mm ==
  banked qs_mm diff 0.0; FULL bad at all 5;
  LOO_DEV clean at all 5. The comparison clause
  came out stronger than its bar: the fresh FULL
  im values equal 1104's decomp values (read on
  1101's path) **exactly** at all five points
  (0.06370889443051454 / 0.08903076157953185 /
  0.1156531321351603 / 0.11186484044990945 /
  0.08255845535134973) — 1105's re-placements do
  not touch the F17 points, as their empty
  censuses said.

Stage-0 spend 14 / 798 / 28.

## The lift model (stage 1a)

IC-L1/L2 pass float-exactly at all 5 points
(ScaledDevSurface endpoints reproduce EC-ECB's
FULL / LOO_DEV reads). λ-scan at T = 12.6976,
monotone at every point:

| point (u, radius) | λ\* | frozen mm | M\* |
|---|---|---|---|
| 0.3, 24.1406185899 | 0.96875 | 3.8891801671165675e-06 | 8.029275183724527e-06 |
| 0.3, 24.150973929 | 0.9375 | 3.851358777781895e-06 | 8.216232059268042e-06 |
| 0.3, 24.1656185899 | 0.9375 | 3.79803846923813e-06 | 8.10248206770801e-06 |
| 0.5, 23.850973929 | 0.9375 | 4.886817737055959e-06 | 1.0425211172386046e-05 |
| 0.6, 23.850973929 | 0.96875 | 4.831003613683859e-06 | 9.973684879863452e-06 |

The points tolerate ~94–97% of the DEV defect; the
modelled lift was small (~2.1× the frozen floors),
as at 1092's address. Targets filed before any
write was posed.

## The construction (stage 1b) — landed, at its
## design instants

- **Round 0 — batch 1** (β_j = 1.04077, segment
  [0.99077, 1.04077]): recount at β_j debt 0;
  targets = the three u = 0.3 radii; cluster solve
  accepted, assembled residual 5.55e-17; **+12
  writes**. Frozen dir-17 floors after:
  0.4862455412634292 / 0.48640219088196335 /
  0.5425116116931105 (from ~3.8e-06 — a ~1.3e5×
  overshoot of M\* ≈ 8.1e-06, the genus's
  maximising behaviour, as at 1034/1092).
- **Round 1 — batch 2** (β_j = 1.125, segment
  [1.075, 1.125]): recount debt 0; target
  {23.850973929}; solve residual exactly 0.0;
  **+4 writes**. Floors at r = 23.850973929:
  1.225264074130449 at β = 1.125 and
  1.2232859433463006 at β = 1.1706400000000001.
- **Batch 3 was not run**: after round 1 the
  acceptance held at all five points (batch 2's
  writes are fully on at β = 1.17064 and lifted
  the u = 0.6 point at the same radius), so the
  registered skip rule applied. Acceptance final:
  all five points pass (dir-17 mm ≥ M\*, TD
  statistic clean, frozen n_bad = 0 at every
  attaining pair). Margins-before reproduced the
  EC qs_mm diff 0.0 (internal control).
- Measured dirty set: **all 28 grid points** (as
  priced — batch 1's segment foot at 0.99077 makes
  every grid β ≥ 1.0 spec-different). Path
  156 → 172 writes. Disposition: `landed`.

Stage-1 spend 2 / 1,854 / 4 (cumulative 16 / 2,652
/ 32). Envelope test filed (`p1112_envelope.json`):
projection 88 / 29,651 / 3,599 — fits.

## The deciding probes (stage 2) — F17 cleared,
## the path broken elsewhere

- **Carry control T = 15.872: debt 167, kill set
  NOT equal to C's banked 5** (C's 5 present; 162
  further kills at the batch-1 radii). The
  control deviation is recorded; it bars F1 and,
  with the QS break below, is subsumed by F3.
- **Rung probe T = 12.6976: debt 184**, classified
  D 0 / E 0 / **F17 0** / **C 18** / **other 166**.
  **F17 is cleared**: at the design slices the
  only kills are C's (u = 0.3 → 5 at the anchor;
  u = 0.5 → 7; u = 0.6 → 6). **C's set as read
  equals the banked 18 exactly** (C_set_equal
  True) — the fattening did not move C, as
  registered. C's PROMOTED flag is not this
  phase's to read and was not acted on.
- **The 166 others are all at the three batch-1
  radii** (24.1406185899 / 24.150973929 /
  24.1656185899), spread over all 26 directions,
  td_mm −0.124…−0.0025, at slices u = 0.0
  (β = 1.0: 78), u = 0.2113 (β = 1.0167: 68),
  u = 0.7887 (β = 1.2333: 8), u = 1.0 (β = 1.25:
  12) — and **zero at the design slice u = 0.3**.
  The attributions decide their nature: at
  u = 0.0 all 78 are frozen breaks (qs_bad True);
  at u = 0.2113, 52 of 68 frozen breaks and 16
  TD-only on the same radii; at the top slices
  all 20 are frozen breaks (qs_mm
  −0.0107…−0.0174). The conditional channel
  attribution at the first four points confirms
  it: at (u = 0.0, r = 24.1406185899) the EMPTY
  (frozen) margin already reads −0.0318 with
  every channel increment exactly 0.0 — no
  motion channel carries these kills; they are
  in the frozen spec itself.

## The QS re-verification (stage 3) — the
## deciding read

Fresh audit at β = 1.0 (the first dirty point,
ascending order): **debt 78** (26 directions at
each of the three batch-1 radii: `mid:24.1406185899`,
`irr:24.150973929`, `lat:24.1656185899` all 26/26),
reposed_ok False, **Tier_M_nonvac −0.031910982063499**
vs 1105's record value 3.411783620131172e-14 —
neighbour break on the record's first point. Per
the registration the first break is the deciding
read against the construction as built; the
record FAILS (holds False) and stage 3 stopped
there. The remaining 27 audits were not run and
are not needed: the verdict branch is decided.

## Why it broke (the anatomy)

The cluster solve poses its target jets at ONE
instant, β_j. The writes it returns are
β-independent jets scaled by the segment ramp, so
the construction is only constrained where it was
solved:

1. **The ramp interior.** Batch 1's arm-B segment
   is [0.99077, 1.04077] — its foot is BELOW the
   path's base β = 1.0 (forced by the width floor:
   slope-0-at-β_j placement with width ≥ 0.05).
   At β = 1.0 the writes sit at ramp ≈ 0.047
   amplitude; at β = 1.0167 at ≈ 0.52. The solve's
   jets are large (they overshoot M\* by ~1e5×),
   and the margin function is nonlinear in the
   jets: the straight ramp from the clean base
   state to the solved state passes through
   broken territory almost immediately (all 26
   directions at −0.032 already at 4.7%
   amplitude). At 1092's address the same genus
   survived because its segment [1.075, 1.125]
   lay strictly inside the ladder, its foot at a
   β where the partial states happened to stay
   clean, and its QS record completed. Here the
   foot sits under the base point itself.
2. **The fully-on interaction.** At β = 1.2333 /
   1.25 the batch-1 writes are fully on together
   with the path's neighbouring writes at the
   same radii (1092's family, segment
   [1.075, 1.125] — OFF at β_j = 1.04077, so the
   design-instant recount never saw the
   combination). That combination is frozen-broken
   in 4–6 directions per radius (qs_mm
   −0.011…−0.017).

At the design slices themselves the construction
is exact — F17 zero, C untouched, acceptance green
at all five points. The failure is not in the lift
model (λ\* and M\* were met ~1e5× over) and not in
the DEV mechanism; it is the genus's single-instant
pose against a β-global record.

## Successor (priced, for the parent's disposition)

**The β-global fattening**: the same three batches,
with (a) the acceptance swept at EVERY grid β the
batch touches (frozen radius margins at the
attaining radii across the batch's whole ramp and
the fully-on zone, ~28 × 1-screen reads per round)
instead of at β_j alone, and (b) the cluster solve
posed jointly at the failing instants — targets at
β = 1.0 and β = 1.0167 (ramp foot and mid-ramp)
and at β = 1.25 (the fully-on interaction) in
addition to β_j, the same writes constrained at
every instant they are live. Priced at this
phase's envelope form: controls + lift model
~14 / 870 / 30; multi-instant construction
~6 / 5,600 / 60 (four-instant searches at three
radii + one radius, acceptance sweeps included);
probes 14 / 1,100 / 390; QS re-verification
56 / 23,688 / 3,472 — **~90 / 31,300 / 3,950**,
i.e. caps of the 115 / 32,000 / 4,300 class at a
fresh registration. A cheaper partial variant —
acceptance sweep only, re-solving with the
failing β's radii added as targets — is priced
inside the same envelope (~4 rounds) but does not
constrain the ramp interior by construction; the
joint pose is the honest form. The schedule
re-timing genus (attacking β̇ at the S-plateau
crossing) remains named and unpriced, as at 1104.

Cluster C stands exactly as before this phase:
18 kills at the rung, 5 at the control, set-equal
to banked, disposition (ii), micro-successor
priced-not-charged. The next descent rung
(T = 10.15808) does not price: the DEV residual at
12.6976 is decided — F17's attack failed on the
record, not on the rung — and posing the rung
before F17 is banked would re-measure the same
setter.

## Incidents

- None. No entry control failed; the lift model's
  internal controls passed float-exactly; no cap
  was approached (final spend 32 / 4,573 / 461
  against 115 / 30,000 / 4,300 — stage 3 stopped
  at its first audit by the registered rule, and
  stages ran in the registered order throughout).
  Batch 3's non-run is the registered skip rule
  (acceptance met at its points by batch 2's
  round), recorded on the construction record's
  face in substance (rounds list batches 0 and 1;
  acceptance_final all-pass).

## Deliverables

`p1112_registration.md` (this directory, copied
from work/), `p1112_stage0.json`,
`p1112_liftmodel.json`, `p1112_construction.json`,
`p1112_envelope.json`, `p1112_probes.json`,
`p1112_qs_record.json`, `p1112_verdict.json`,
`p1112_path_working.json` (the unbanked working
path), `p1112_spend.jsonl` + `p1112_spend_qs.json`
(the spend record), stage logs. No
`p1112_path.json` exists — the banking rule
(landed AND no QS break) was not met.
