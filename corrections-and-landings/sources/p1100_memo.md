# Phase 1100 — The BDR re-placement at the new addresses

Charge: ledger entry 2173. Caps 72 audits / 21,256 screens / 3,312 refined.
**VERDICT: R3 — the re-placement kills the BDR setter exactly as constructed,
and breaks the QS record at β = 1.08. The pose descent does not advance:
T\* remains in (15.872, 19.84].**

Spend: **27 audits / 9,227 screens / 1,285 refined** against caps
72 / 21,256 / 3,312. One append-only spend file
(`results/p1100_spend.jsonl`, pointed at this phase only, verified at
registration), cap guard inside every loop before the sweep it guards.

## Entry controls (stage 0) — all pass, spend exactly the registered 7 / 574 / 32

- EC-1100-PATH: 1092's banked path replays (156 writes, max dev 0.0,
  min width 0.050000000000000044); the completed QS record holds on its
  face (28 points, all clean).
- EC-1100-T15.872: a fresh T = 15.872 probe on the un-replaced path
  reproduces 1097's record field-for-field, diff 0.0 (debt 32,
  per-slice {0.3: 13, 0.5: 19}, adjudications and attributions identical).
- EC-1100-CHANNELS: 1098's channel algebra replays — the IC-1 comparison
  against `p1098_channels.json` is diff 0.0 and the 192 fresh chain reads
  reproduce 1098's telescoping shares diff 0.0 (A BDR 0.9941317062106367,
  B 0.9987901758998918, joint A+B 0.9957114929162376).
- EC-1100-T19.84-REC (record-level): 1092's T = 19.84 entry carries, debt 0.

## Construction (stage 1) — posed, full battery pass

Groups identified exactly as registered: A = writes 36–39 (centre
24.2906185899), B = writes 72–79 (centres 24.3906185899 / 24.400973929).
Aim baselines equal the EC algebra record at all three attaining points.

- Group A: 36 candidates pass C1–C4; chosen u = 0, **w = 0.053**,
  segment **[1.04077, 1.09377]**, f_d = 0.5958990345475921. (w = 0.05,
  0.051, 0.052 failed only on C4, at ulp-scale assembly deviations
  7.105427357601002e-15 / 4.440892098500626e-16 / 7.105427357601002e-15.)
- Group B: 136 candidates pass; chosen u = 0, **w = 0.05**, segment
  **[1.125, 1.175]**, f_d = 0.4999999999999958 (the machinery's
  smootherstep at u = 0.5; assembly deviation still exactly 0.0).

Kill reads: **JB1_new == 0.0 exactly at both setter βs** (1.04077 and
1.125), all four profiles, all three attaining radii; the BDR terms are
0.0 at both slices. Verbatim hold outside the re-placed writes exact;
assembly deviation 0.0 exactly at both assembly βs (1.07, 1.15).
Dirty set measured by float-exact spec comparison: **21 points**;
identical set {1.0, 1.005, 1.01, 1.015, 1.016746824526945, 1.02, 1.07}.
Envelope test at registration prices: 63 / 19,129 / 2,666 ≤ caps.
Re-placed path banked at `results/p1100_path.json` (156 writes).

## QS re-verification (stage 2) — the record breaks at β = 1.08

Fresh audits (true frame, governing extended form; bar: debt 0,
reposed_ok, Tier_M_nonvac identical to the completed record):

- β = 1.025, 1.03, 1.035, 1.04, 1.04077, 1.045, 1.05, 1.06, 1.0625 —
  **nine audits, all pass**, Tier M identical at every point.
- β = **1.08 — FAILS: debt 13**, all 13 breaks at `mid:24.2906185899`
  (the midpoint family at group A's own centre radius). reposed_ok true;
  Tier_M_nonvac 3.323933189519864e-14, identical to the completed record
  — zero Tier-M breaks anywhere. Per the registered stop rule the sweep
  halted at the first failure; the remaining 11 dirty points
  (1.09 … 1.25, including all of group B's region) were **not audited —
  group B's QS standing is unmeasured, not clean.**

## Anatomy of the break — an amplitude overshoot past the assembly point

The construction pins the pose at the assembly β_d (1.07 for A) by
rescaling the writes' amplitudes J_new = J_old / f_d. Group A's new
segment extends **past** β_d, to 1.09377: for β in (1.07, 1.09377] the
profile f(β) keeps rising from f_d = 0.5959 toward 1, so the writes
carry up to **1/f_d = 1.6781×** the amplitude of the pose they replaced
(at β = 1.08 the factor is **1.4866×**). The old writes were already at
full amplitude there; the re-placed instant at 1.08 is a genuinely
different, overdriven pose at the writes' own radius, and the midpoint
family at r = 24.2906185899 breaks 13 legs. 1086's placement avoided
this by geometry: its segment ended at its assembly β (f_d = 0.9801,
rescale ×1.02). Here C4 pinned β_d at the OLD segment's end while the
search's first passing width carried the new segment beyond it.

Group B carries the same structural defect, larger: segment
[1.125, 1.175], β_d = 1.15 at f_d = 0.5 — a ×2.0 overshoot above 1.15.
It is unmeasured (the sweep stopped at 1.08) and must be presumed at
risk, not presumed clean.

The BDR kill itself is exact and stands: JB1_new = 0.0 at both setter
βs, so the T = 15.872 setter's carrier is dead in this construction.
What failed is the QS admissibility of the path that carries the kill.

## Probes (stage 3) — not run, by the registered rule

Registration §5: the deciding probes run only on a held QS record. The
stage-3 driver read the broken record and declined (banked in
`results/p1100_probes.json`: probes_run false). T = 15.872 debt on the
re-placed path is therefore **unmeasured**; the before-read stands at
debt 32 (stage-0 reproduction). Cluster C (5 hairline DEV kills at
r = 2.5906185899) remains a **named residual** under disposition (ii),
untouched by this phase.

## Successor — priced, not charged

The fix is a registration change, not a search change: pin the assembly
at the **new segment's end** (β_d := segment end). Then f_d = 1 at the
pin, J_new = J_old identically, and no overshoot region exists anywhere
by construction; df(β_s) = 0 is still attained by the endpoint
placement. Group A's segment [1.04077, 1.09377] and group B's
[1.125, 1.175] both re-pose under this pin with the dirty set
re-measured on the new path (β = 1.07 and 1.15 become dirty; the set
stays ~21 points). Price, at this phase's measured per-unit figures:
same envelope form as 1100 — **~63 audits / ~19,200 screens / ~2,700
refined** all-in (stage-0 controls ~7/574/32, construction ~the stage-1
actuals, QS re-verification 21 × 2/900/150, probes 14/800/100,
conditional chain ≤ 0/56/0), inside caps of 1100's size. On a held QS
record the T = 15.872 probe then decides whether the descent advances;
cluster C's micro-successor (dust-scale DEV item at the anchor radius,
≈ 26 / 11,700 / 1,950 + probes) remains separately priced on 1097's and
this memo's face.

## Incidents

- **I-1100-1** — stage-0 share assembly crashed with a KeyError
  ('TELE_DEV') after all 192 chain reads were banked: the telescoping
  chain's last step is TELE_BDR → FULL; no TELE_DEV mask exists. Fixed
  with an explicit step table (in stage 0 and stage 3(b)'s identical
  block) and re-run restart-safe; no deciding read was repeated, lost,
  or altered. Own assembly code only.
- **I-1100-2** — stage-0 joint (A+B) summed-share scope selector
  admitted cluster C's 5 points (operator precedence), so the joint
  defect sum differed from 1098's banked AB sum by C's 2.15e-13. The
  control itself caught it — every read and every per-point/per-cluster
  share was already diff 0.0. Fixed (joint scope = clusters A and B
  only, as in 1098's assembly); stored shares cleared and recomputed
  from the same banked reads; no deciding read repeated, lost, or
  altered.
- **I-1100-3** — the first stage-2 driver process was terminated
  externally mid-sweep (no traceback; the log stops cleanly after the
  third banked audit). The stage is restart-safe: the 3 banked audits
  and their charged spend stood; the resumed driver skipped the banked
  points and continued at the fourth dirty point. No deciding read was
  repeated, lost, or altered.

Records: `results/p1100_stage0.json` (entry controls),
`results/p1100_construction.json` (construction + battery),
`results/p1100_path.json` (the re-placed path),
`results/p1100_qs_record.json` (QS record, failed at 1.08),
`results/p1100_probes.json` (probes not run, registered rule),
`results/p1100_verdict.json`. Registration:
`work/p1100_registration.md` (copy in results/).
