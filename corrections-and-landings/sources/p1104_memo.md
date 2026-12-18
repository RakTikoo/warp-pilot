# Phase 1104 — THE RUNG-12.7 ANATOMY

**Verdict: K1 (per-family form).** Every family of the T = 12.6976
failure has a named carrier at the registered bar: clusters D and E are
carried by **BDR** — the β̇ derivative-jet channel, the same channel
1086 killed and 1101 re-killed at the earlier addresses — and the
dir-17 Type-I family is carried by **DEV** at share exactly 1.0, the
same device genus as 1090's setter, now appearing in the Type-I
statistic. The joint form does not fire (two distinct carriers).
Registration: `p1104_registration.md`. Machine records:
`p1104_verdict.json`, `p1104_channels.json`, `p1104_decomp.json`,
`p1104_stage0.json`. All deciding numbers at f64 strength unless
marked otherwise.

## 0. Entry controls — all pass, diff 0.0 (reproduction class)

- **EC-1104-PATH**: 1101's path reproduces exactly (156 writes;
  minimum write width 0.050000000000000044; morph float-equal).
- **EC-1104-QS**: 1101's QS record holds (28 grid points, 16 fresh +
  12 inherited, 0 neighbour breaks).
- **EC-1104-PROBES-REC** (record-level): 1103's control reproduced
  (debt 5, exactly C's set, zero non-C kills); the T = 12.6976 probe
  record reproduced (debt 60; per-slice {0.3: 34, 0.5: 19, 0.6: 7};
  classification A 0 / B 0 / C 7 / other 53; PROMOTED flag False;
  max anchor |td_mm| = 1.8638835322487977e-14; β̇ ratio 1.25; C
  growth ratios {4: 10.462080779115983, 7: 6.643016621945329,
  14: 3.037548480523715, 20: 3.165249603372679,
  22: 3.044891593984685}).
- **EC-1104-T15.872** (live): the fresh full probe at T = 15.872
  reproduced 1103's record canon-equal on all four blocks (debt 5,
  non-C kills []).

Stage-0 spend exactly the registered expectation: **7 audits / 355
screens / 5 refined**.

## 1. Cluster D (u = 0.3, β = 1.04077, r = 24.300973929) — BDR

Margin statistic (1098's form). Both attaining points decompose with
residual **0.0**:

| point | defect D | BDR tele | BDR LOO | BDR ALONE | DEV tele |
|---|---|---|---|---|---|
| dir 9 | 0.08316284361128293 | 0.99940 | 0.99940 | — | 0.0006 |
| dir 17 | 0.08384459204774106 | 0.99937 | 0.99937 | — | 0.0006 |

Summed over the family (DΣ = 0.16700743565902398): BDR tele **0.9994**,
LOO **0.9994**; VJ / BDD / BDV all 0.0. No witness fires (every point's
D > 1e-6; Σ|incr| = 0.16705 vs 3·|DΣ| = 0.50102 — no cancellation).
Per-point carrier test passes 2/2 (need ≥ 2).

The algebra names the writes: **40–43** (σ, da, dm, dS profiles at
centre 24.300973929, segment [1.03, 1.08], df = 17.137 at β = 1.04077)
through JB1 = df·Σ CONTRIB[·][1]. These are the group-A writes of the
original 992 path — the cluster sits one lattice step above group A's
killed centre (24.2906185899), and its BDR contribution was never
killed: the 1100/1101 re-placements were aimed at the centre radius,
not at this step. The mechanism is the same one 1085 named: JB1·β̇ in
the mixed slot, the Einstein tensor's ΓΓ terms squaring a first
derivative.

**Killability (measured): killable.** Each of writes 40–43 contributes
at one setter β only (1.04077); a re-placement putting β = 1.04077 at
a segment endpoint (right side [1.04077, 1.09077]) is not excluded by
the 0.05 width floor or the [1.0, 1.25] range. Batch minimum
b0 = 1.04077 (1101-form placement); dirty set = 17 of 28 enlarged-grid
points above it. **Priced: 62 audits / 16,756 screens / 2,562 refined**
(28/1,456/12 probes + QS re-verification at 2/900/150 per dirty
point).

## 2. Cluster E (u = 0.5, β = 1.125, r = 24.450973929) — BDR

Margin statistic. Both attaining points decompose with residual
**0.0**:

| point | defect D | BDR tele | BDR LOO | DEV tele |
|---|---|---|---|---|
| dir 8 | 0.6427417581684284 | 0.99754 | 0.99754 | 0.0025 |
| dir 13 | 0.6572647211566911 | 0.99728 | 0.99728 | 0.0027 |

Summed (DΣ = 1.3000064793251194): BDR tele **0.9974**, LOO **0.9974**.
No witness fires. Per-point test passes 2/2.

Writes: **120–123** (four profiles at centre 24.450973929, segment
[1.10, 1.15], df = 37.50 at β = 1.125 — the group-B segment). Same
story as D at the second address: the re-placements killed JB1 at the
centre radius 24.3906185899/24.400973929; one lattice step up, the
same writes' JB1 was never zero.

**Killability: killable** (each write contributes at β = 1.125 only;
endpoint placement admissible on either side). Batch minimum
b0 = 1.125; dirty set = 8 of 28. **Priced: 44 audits / 8,656 screens /
1,212 refined.**

## 3. The dir-17 Type-I family — DEV at share exactly 1.0

Type-I statistic (1090's form; S = im_over_scale, Def(M) = S(M) −
S(EMPTY)). All five points decompose with residual **0.0**; at every
point the four write channels' increments are identically 0.0 and DEV
carries the whole defect:

| point (u, r) | defect D = im | DEV share (tele = LOO = ALONE) |
|---|---|---|
| (0.3, 24.1406185899) | 0.06370889443051454 | 1.0 |
| (0.3, 24.150973929) | 0.08903076157953185 | 1.0 |
| (0.3, 24.1656185899) | 0.1156531321351603 | 1.0 |
| (0.5, 23.850973929) | 0.11186484044990945 | 1.0 |
| (0.6, 23.850973929) | 0.08255845535134973 | 1.0 |

The algebra agrees: JB ≡ JBB ≡ 0 in all four profiles at all five
radii (no write contributes there at all — the contributing-write
census is empty). The live DEV terms are the schedule-side device
terms: ct = β̇·v_S = 7.551112041139706e-04 at the three u = 0.3 radii,
1.07016894007082e-03 at u = 0.5, 9.862676951692675e-04 at u = 0.6,
with ctt_head = β̈·v_S live at u = 0.3 (+2.2654786029725017e-04) and
u = 0.6 (−1.2945592016985738e-04), zero at u = 0.5. This is 1090's
genus exactly — the scale_S device channel — now breaking Type-I
instead of the margin: the frozen floor at these points is only
+3.80e-06…+4.89e-06 (the thinnest on the path), so a device term of
~1e-03 scale tips the Type-I leg while the margin leg still reads
positive.

**Killability: not write-killable** (DEV has no write factor).
Successor priced in 1092's fattening form, per attaining β_d batch
(1.04077: dirty 28; 1.125: dirty 12; 1.17064: dirty 9; union dirty 28
of 28): **115 audits / 29,983 screens / 4,236 refined** (controls +
lift model 14/876/8 shared; per batch one arm-B round ~1/1,065/4
measured, guard 1/5,600/60 to be re-priced at registration; probes
14/712/16; QS re-verification 2/900/150 per union-dirty point). A
**schedule re-timing genus is NAMED, unpriced** (1090's form): the
live term is a schedule-side device term (β̇·v_S / β̈·v_S), attackable
from the schedule factor instead of the floor.

## 4. The carrying control (T = 15.872) — IC-4 passes

At the same nine points the decomposition reproduces the control
exactly. F17: defect 0.0 in the Type-I statistic at all five points,
every channel increment 0.0 — zero defect per channel, not merely in
sum. D and E (margin statistic; no break exists at the control, so
this is a sub-threshold defect decomposition, reported not asserted
zero): DΣ = 0.10348595676529937 with BDR carrying 0.051430/0.051973 of
the two points' defects and DEV 4.04e-05/4.26e-05; EΣ =
0.8213610947198978 with BDR 0.403564/0.415085 and DEV
0.001279/0.001433. The channels that carry the failure at 12.6976
already carry the sub-threshold defect at 15.872, in the same
proportions — the rung failure is the same defect grown past the
floor, not a new mechanism.

IC-2 (bar 1e-12) passes at every point: FULL/EMPTY reproduce 1103's
banked statistics (max diff 0.0); the F17 FULL arm pins im with
typeI = typeI_free = False and mm = −inf. IC-3 passes: at every
u = 0.5 point, both schedules, toggling BDD alone moves neither
statistic (β̈ ≡ 0.0 exactly there — the 1098 correction's premise
re-verified on this path).

## 5. Sub-item — cluster C's growth mechanism: DECIDED (hairline strength)

Reported at HAIRLINE strength on its face: the magnitudes are
1e-14-class; the mp route decided C's kills (entries 2134/2145); no
verdict clause rests on this sub-item.

- **(i) Algebra — the β̈-device candidate is REFUTED at u = 0.5.**
  β̈ ≡ 0.0 exactly at u = 0.5 at both rungs, so ctt_head = β̈·v_S ≡ 0
  exactly where the growth is banked (read from the channel record's
  term tables: ctt_head = 0.0 at both rungs).
- **(ii) Carrier — DEV, at every point read.** All 14 C instances
  (9 at T = 12.6976, 5 banked dirs at T = 15.872) decompose with the
  four write channels' increments **exactly 0.0** and the DEV
  increment equal to the defect with residual 0.0 (bar 1e-15). The
  algebra agrees: JB ≡ JBB ≡ 0 at the anchor radius at every slice.
  DEV's only live term at u = 0.5 is ct = β̇·v_S (v_S = 1.0 at the
  anchor: ct = β̇ exactly).
- **(iii) Growth — leg-switching amplification.** ct at (β = 1.125,
  anchor) grows between the rungs by exactly the β̇ ratio:
  0.029533140120967742 → 0.03691642515120968, ratio **1.25 exactly**,
  while the banked |td_mm| grew ×3.04–×10.46 per direction. The
  excess is the min-margin function's leg-switching nonlinearity —
  1098's measured mechanism — corroborated by the attaining set's
  motion in 1103's record (dirs {1, 12} new at u = 0.5; slices
  u = 0.3 / 0.6 newly attaining).

**Decision: C's growth is DEV-carried (β̇·v_S) with min-margin
leg-switching amplification; the β̈-device candidate is refuted at
u = 0.5.** C remains a hairline family (max |td_mm| 1.864e-14 at this
rung, PROMOTED flag not fired), but its carrier is now the same DEV
genus as the F17 family's — a fattening aimed at the F17 addresses
does not touch the anchor radius; if C is ever promoted, its attack
is a separate item.

## 6. Incidents

- **I-1104-1 (stage-0 script defect, caught pre-spend).** The first
  stage-0 run crashed in the record controls with
  `KeyError (0.5, 2.5906185899, 1)`: the C-point builder looked up
  T = 15.872 attributions for the new dirs {1, 12}, which have no
  T = 15.872 counterpart (they first attain at T = 12.6976). Fixed by
  restricting the lookup to the banked dirs {4, 7, 14, 20, 22}; the
  re-run passed in full. No deciding read and no spend preceded the
  crash (record controls are uncharged).
- No other incidents. The stage-1 read count (264) and spend landed
  exactly on the registered envelope; no cap approached.

## 7. Spend

**7 audits / 619 screens / 5 refined** against caps 21 / 1,000 / 50.
Stage 0: 7/355/5 (the two probes). Stage 1: 0/264/0 (264 masked
single-point reads at 1 screen each; the channel algebra is
uncharged). The verdict assembly is uncharged algebra over banked
records.

## 8. What this means for the descent

T* stays in (12.6976, 15.872], upper end modulo the C hairline. The
rung-12.6976 failure is fully anatomised: two BDR addresses (one
lattice step above each killed centre — the kills were exact but
point-aimed, and the same writes' JB1 lives one step away) and one
DEV family in the Type-I statistic at the path's thinnest floors. The
correctly-aimed successors are priced per family above: the two
re-placements (62/16,756/2,562 and 44/8,656/1,212) and the F17
fattening (115/29,983/4,236), with the schedule re-timing named as
the alternative genus for the DEV family. None is charged by this
phase.
