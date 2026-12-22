# PHASE 1105 — THE D+E RE-PLACEMENTS — MEMO

**Verdict: R1.** Charge: ledger entry 2178 (1104's
priced successors, charged together). Caps 100 audits /
24,000 screens / 3,600 refined. **Total spend: 49 audits /
12,983 screens / 1,824 refined** — inside caps on every
unit. The re-placed path is banked at
`phase1105/results/p1105_path.json` (156 writes).

## What was done, in order

**Stage 0 — entry controls (7 / 410 / 60, exactly the
registered expectation).** All five pass. EC-1105-PATH:
1101's banked end-pinned path loads record-equal (156
writes, max deviation 0.0, min width
0.050000000000000044) and its QS record holds (28 points,
all debt 0). EC-1105-PROBES1103 (record-level): 1103's
control block reproduced with all blocks equal, debt 5,
no non-C kills; T15.872 entry debt 5 all at (0.5,
2.5906185899) dirs {4, 7, 14, 20, 22}; T12.6976 entry
debt 60, per-slice 34/19/7, classification 0/0/7/53; the
registered family sets extracted programmatically count
D 26 / E 11 / F17 5 / C-at-T12.6976 18 / C-at-T15.872 5.
EC-1105-CHANNELS1104 (record-level): 1104's K1 verdict
with summed telescoping shares D BDR
0.9993810959222201, E BDR 0.9974108404806188, F17 DEV
exactly 1.0; censuses name writes 40–43 (segment [1.03,
1.08], df 17.137175956839197) and 120–123 (segment
[1.0999999999999999, 1.15], df 37.499999999999986); the
F17 points' censuses empty in every channel.
EC-1105-T12.6976 (live): the fresh probe on 1101's path
reproduces 1103's T12.6976 record canon-equal
field-for-field (probe entry, slices, adjudications,
attributions). EC-1105-T15.872-REC (record-level):
1104's live control passed, canon-equal to 1103's
record.

**Stage 1 — the construction (pure algebra, 0 spend).**
Groups identified from the record exactly as registered:
writes 40–43 (profiles sigma, da, dm, dS; centre
24.300973929; old segment [1.03, 1.08]) and writes
120–123 (same profiles; centre 24.450973929; old segment
[1.0999999999999999, 1.15]). Aim baselines on the old
path equal 1104's channels record, diff 0.0 (JB1 at
(1.04077, 24.300973929): sigma +35.83041546568411,
a −2.0316238073412065, m −0.918491588312047,
S −6.637091722965842; at (1.125, 24.450973929): sigma
+178.19694183045917, a −4.530635425340319,
m +3.599554771907394, S +46.727015131959966). The fixed
end-pinned placements pass C1–C5 per group:

- Group D: segment **[1.04077, 1.09077]**, pin
  β_d = 1.09077, f_d = 1.0 exactly, assembly deviation
  0.0 exactly, jets identical to J, width
  0.050000000000000044 (both readings), df(β_s) = 0.0
  (branch read), no-overshoot max excess **0.0** on the
  20,001-point mesh + breakpoints (sampled strength —
  a construction control).
- Group E: segment **[1.125, 1.175]**, pin β_d = 1.175,
  same exact readings (f_d 1.0, deviation 0.0, max
  excess 0.0).

Battery: verbatim hold (group writes differ only in
(b0, b1); all other writes float-identical); slice
identities at T = 12.6976 exact (u = 0.3 → β = 1.04077,
u = 0.5 → β = 1.125); C3 on the new path (df == 0.0 for
every write in both groups at its setter β); C6 pin
spec identity (spec_differs False at both pins);
**THE AIM: JB1_new == 0.0 EXACTLY at both attaining
points, all four profiles** (a, m, S, sigma all read
0.0), and every BDR term sc·JB1_new·β̇ == 0.0 at both
slices. Union dirty set measured by float-exact spec
comparison: **14 points** (1.035, 1.04, 1.04077, 1.045,
1.05, 1.06, 1.0625, 1.07, 1.08, 1.09, 1.1, 1.125, 1.15,
1.1706400000000001); 14 identical points inherit.
Envelope test on stage-0 actuals: projected
49 / 13,124 / 1,866 ≤ caps. Path banked before any
audit.

**Stage 2 — QS re-verification (28 / 11,845 / 1,736).**
Fresh deciding audits at all 14 union dirty points:
every point debt 0, reposed_ok True, Tier_M_nonvac
IDENTICAL (diff 0.0) to 1101's record value — **the QS
record holds 28/28 (14 fresh + 14 inherited), zero
neighbour breaks.**

**Stage 3 — the deciding probes (14 / 728 / 28).**
Carry control first: **T = 15.872 kill set EQUALS
cluster C's banked set exactly** (debt 5, the five
(0.5, 2.5906185899) kills, dirs {4, 7, 14, 20, 22}) —
the probe is a valid deciding read. Rung probe:
**T = 12.6976 debt 60 → 23**, classified D **0** /
E **0** / F17 **5** / C **18** / other **0** — the
residual kill-triple set equals F17 ∪ C exactly (set
equality against stage 0's extracted sets). The five
F17 kills are the banked triples, all mp-confirmed
Type-I breaks (typeI_mp False); the 18 C kills are the
banked anchor-radius set, hairline (max |td_mm|
1.864e-14, the same bound as 1103's read). Stage 3(b)
did not run: no kill fell outside F17 ∪ C, per the
registration.

## The standing after 1105

The BDR shell at the T = 12.6976 rung is closed by
construction — the third and fourth exact JB1 kills in
the end-pinned genus (1101's two, then these two), with
the QS record intact throughout. **T\* ≤ 12.6976 modulo
the DEV residual**: the rung's entire remaining debt
(23) is DEV-carried — the dir-17 family's 5 Type-I
kills and cluster C's 18 hairline kills — which no
re-placement can touch (1104: DEV share exactly 1.0,
write channels identically zero). Cluster C remains
hairline and its PROMOTED flag does not fire (max
|td_mm| 1.864e-14 ≤ the 1e-12 bar).

## Successors (priced, for the parent's disposition)

- **The F17 fattening charges next, on this phase's
  re-placed path** (priced on 1104's memo: **115 audits
  / 29,983 screens / 4,236 refined** — three β_d
  batches, union dirty 28/28): it lifts the frozen
  dir-17 floors at the five F17 addresses
  (qs_mm +3.80e-06…+4.89e-06) so the DEV defect
  (β̇·v_S ≈ 7.55e-04…1.07e-03) is tolerated. Its
  registration must state its disposition of cluster
  C (same DEV genus, different address — a fattening
  aimed at the F17 radii does not touch the anchor
  radius 2.5906185899). The named alternative genus, a
  schedule re-timing, remains unpriced.
- **Cluster C's micro-successor** stays priced, not
  charged and not promoted: ~26 audits / 11,700
  screens / 1,950 refined + probes (a dust-scale DEV
  fattening at the anchor radius).
- The next descent rung (T = 10.15808) prices once the
  DEV residual at 12.6976 is decided; posing it before
  then would re-measure the same 23 DEV kills.

## Incidents

- **I-1105-1** (stage 0, pre-spend): the F17
  family-set extraction used a wrong key pattern for
  1104's verdict record (flat keys expected; the record
  nests them under decomposition['T12.6976'] with an
  'F17|' prefix). EC-1105-PROBES1103 caught it on its
  face (counts 26/11/**0**/18/5 against the registered
  26/11/5/18/5) before any spend; the extraction was
  fixed, the stage-0 record deleted and re-run, and
  all five controls passed with the live reproduction
  canon-equal. No deciding read affected.
- **I-1105-2** (stage 2): a completion notification
  for the stage-2 background process arrived while the
  process was in fact still running, reporting all 14
  audits complete at spend 35/12,518/1,798 when the
  ledger and the QS record showed exactly one fresh
  audit banked. The coordinator verified against the
  ledger and the record file, did not act on the
  reported values, and stage 3's own QS gate
  independently refused to run on the un-held record
  (no probe spend). The genuine run completed ~36
  minutes later at spend 35/12,255/1,796 — close to,
  but not equal to, the premature figures; every
  number in this memo is read from the banked records,
  not from process output.
- The stage-1 script's first draft was written
  against a misremembered API surface (H992/PROFILES
  names) and failed at import, pre-spend; it was
  rewritten as a faithful adaptation of
  p1101_stage1.py before any construction read. No
  deciding read affected.
