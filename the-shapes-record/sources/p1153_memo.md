# Phase 1153 — The Fringe Attack Kill-Test

**VERDICT: G1 PASS. Member writes in the standing HD write
form restore Type-I at all 19 fringe radii at β = 1.045,
decided by true mp reads over the full window, guard held.
The fringe is write-reachable.**

Charged at ledger entry 2243 as the merged front's fringe
attack kill-test (phase 1152, entry 2242: the bare member's
needle-window Type-I fringe at β = 1.045 is real at deciding
strength — 19 fringe radii non-Type-I with D3n deficits
−2.8e-15…−6.5e-14 and every margin positive; β = 1.0 never
read; the onset unlocated). Registration:
`phase1153/results/p1153_registration.md` (written before any
phase-1153 spend; write family named on its face: standing HD
spec writes, one per profile per fringe radius, width
0.0002). Spend: **{0 audits / 9,825 screens / 1,612 refined}**
against caps **{30 / 20,000 / 3,000 refined}** — inside on
every axis; no guard stopped or was softened; no pickle
anywhere. VM-serial, stated on the registration's face (the
pool tree lacks this lineage's phase directories — the
1142/1150/1151/1152 finding).

---

## 1. Entry controls — pass at diff 0.0

1152's β = 1.045 and β = 0.97 tables reproduced through
1152's own route (the phase's dps-30 transcription, bare
member) at the registered sample — radii 24.2156185899
(worst fringe), 24.2456185899 (fringe, 2 negative dirs),
24.2066185899 (left-edge), 24.2576185899 (clean) — **0
mismatches on every recorded field of all 208 point reads**
(p1153_entry_controls.json).

## 2. Stage 0a — the operating point is fringe-free; the onset is at β ≈ 1.017–1.022

**(i) The β = 1.0 window table** (p1153_table_beta_1.0.json,
650 refined): **fringe count 0/19.** All 19 fringe radii read
Type-I at the member's defended operating point; the only
non-Type-I radii at β = 1.0 are the four left-edge radii
(21–26 negative directions, the β-persistent edge disease).
The fringe does not cover the operating point.

**(ii) The onset bisection** at r\* = 24.2156185899
(p1153_bisection.json; 4 midpoint reads, 104 refined):
Type-I at β = 1.0168749999999998, non-Type-I (2 negative
directions) at β = 1.0215625 — **onset bracket
[1.016875, 1.0215625], width 0.0047 ≤ 0.005**. The fringe is
a β ≳ 1.017 phenomenon at r\*: it lives entirely above the
member's defended operating point, in the β range the pose
— not the member's own defence — visits.

## 3. Stage 0b — the write test: 19/19 flipped, by the DE instrument

**The search anatomy (instrument record, honestly stated).**
The registered LP path flipped **no** radius on true reads.
At the trial radius (24.2156185899) the round-0 LP solution
was feasible on the linearised surface (scaled box
t = 0.0047) yet the true read moved min-D3n only from
−6.46e-14 to −5.22e-14 against a predicted ≥ +2e-14, and the
round-1 LP re-linearised at that point was infeasible even
D3-only. The D3n response at the deficit's address is
**higher-order in the pert**: finite-difference Jacobians at
the registered probe steps (1e-7…1e-4) measure a weak,
non-monotone linear leakage, while at d2-key amplitudes
~1e-4…5e-3 the true response is orders of magnitude larger
(flipped states reach min-D3n +1e-6…+8e-4 at several radii).
This is the expected character of a discriminant at a
near-double root — D3 vanishes quadratically in the
eigenvalue splitting — and it is why the linear instrument
misleads here in both directions (under-response at probe
scale, infeasibility at the re-linearised point). The
registered failure shape S4 (the step surface refuses
linearised motion) holds **for the LP instrument**; it does
not govern the verdict, because the phase's second
registered instrument — the bounded DE fallback on true f64
reads — flipped **every** radius.

**The flips.** All 19 fringe radii were solved by the DE
fallback (per-radius records in p1153_search.json): true f64
reads at the solved perts show 0 negative-D3 directions and
min margins +6.0e-06…+7.5e-05 at every fringe radius — the
margins **improve** over the bare member (+1.38e-07…
+1.24e-06) at the same time as D3n flips; the flips are not
bought with margin (failure shape S2 excluded by the reads).

**Acceptance (the deciding reads).** The 76 writes
(4 profiles × 19 radii, banked in p1153_writes.json) were
appended to the banked member spec and the full window read
at β = 1.045 by the mp route (650 refined;
p1153_acceptance_beta_1.045.json):

- **19/19 fringe radii Type-I** — 0 negative-D3n directions
  at every fringe radius. Minimum D3n per radius ranges
  +6.7e-16…+1.5e-09; three radii flip by hairline D3n
  (+6.7e-16 at 24.2486185899, +1.4e-14 at 24.2456185899,
  +2.3e-14 at 24.2186185899) — positive at the deciding
  precision (the D3n sign at dps 30 governs, per the charge;
  1152's V2 established dps-30/50 sign stability on this
  route). A successor campaign should buy D3n **depth**,
  not just sign, at those three addresses.
- **Guard (a) held:** the worst defined margin in the whole
  acceptance table is +1.0555846747063067e-07 (at the
  untouched clean radius 24.2576185899); no defined margin
  anywhere is negative; fringe-radius min margins are
  +6.0e-06…+7.5e-05.
- **Guard (b) held exactly:** the four left-edge radii are
  **not worsened — they are unchanged**, and the registered
  decoupling is verified by read: the edge radii and both
  clean radii reproduce their bare-member β = 1.045 values
  at **diff 0.0 on every compared field** (0 mismatches in
  6 radii × 26 directions). No neighbour was broken
  (failure shape S3 excluded by the reads); the response
  was reachable at every address (S1 excluded).

No repair iteration was needed (first acceptance complete).

## 4. What this decides, and its scope

Per entry 2243's G1 clause: **the fringe is write-reachable.**
A concrete, banked write set (76 HD writes at the 19 fringe
radii) makes the member Type-I throughout the needle window
at β = 1.045 at deciding strength, with margins improved and
everything outside the write supports bit-identical. Combined
with §2, the picture is sharp: the member is fringe-free at
its defended operating point β = 1.0; the fringe switches on
at β ≈ 1.017–1.022 (at r\*); and where it has switched on,
local writes switch it off.

Scope, stated plainly: this kill-test decides the window at
β = 1.045 (acceptance) and β = 1.0 (table), the onset at one
radius, and nothing else. The written member has **not**
been re-audited at the other rungs or β values, nor between
the window radii, nor over the continuum; the writes' jets
inside their ±0.0002 supports are unaudited except at their
centres (no window radius lies inside another write's
support). The fringe campaign of entry 2243's G1 clause —
the full β range of the window, the member's re-audit under
the writes, the pose re-pose on the repaired member — is the
successor, priced from this phase's reads (the DE search
cost ≈ 300–520 screens per radius; a full-window mp table
is 650 refined; the LP instrument should not be the
successor's search instrument at this address — the DE form
on true reads is the one that worked).

## 5. Incidents and notes

- **I-1153-1 (the phase's own search LP was tolerance-
  poisoned on its first run — repaired and re-run).** The
  first trial-radius run's LP returned p = 0 "solutions"
  that violated their own constraints by ~7e-13: the D3n
  constraint rows (~1e-13 scale) fall below HiGHS's default
  primal feasibility tolerance — the I-1149-4 mechanism,
  recurring in this phase's LP. The same run's DE fallback
  also carried an uncapped D3n reward term (reaching ~1e12)
  that swamped its margin penalty. Both were repaired
  before any deciding read: LP rows rescaled to O(1)
  (D3n ×1e14, margins ×1e7 — the feasible set unchanged),
  LP solutions verified against the unscaled linearised
  floors before use, and the DE reward capped at +1e-12.
  Cost of the broken run: the trial radius's total across
  both runs is 826 + 370 screens; the phase stayed inside
  every cap. The anatomy in §3 is from the repaired
  instrument.
- **I-1153-2 (log warnings, no deciding read affected).**
  The inherited lineage RuntimeWarning from phase752/work/
  p752_lib.py (invalid value in log) appears throughout, as
  in every phase of this lineage; the diff-0.0 entry
  controls are the standing evidence it touches no deciding
  read. One screen in the spend file carries the stage
  label 'debug' — the instrument-checkout read that exposed
  the NaN margins at non-Type-I directions (masked out of
  the Jacobian in the shipped search code); it is search
  spend in substance.
- No cap guard stopped or was softened; the ledger was not
  touched by this phase.

## 6. Records

- Registration: `phase1153/results/p1153_registration.md`
- Entry controls: `phase1153/results/p1153_entry_controls.json`
  (PASS at diff 0.0)
- β = 1.0 table: `phase1153/results/p1153_table_beta_1.0.json`
  (fringe 0/19)
- Bisection: `phase1153/results/p1153_bisection.json`
  (onset [1.016875, 1.0215625] at r = 24.2156185899)
- Search: `phase1153/results/p1153_search.json` (19/19
  solved, all by the DE instrument)
- Write set: `phase1153/results/p1153_writes.json` (76 writes)
- Acceptance: `phase1153/results/p1153_acceptance_beta_1.045.json`
  (19/19 flipped, guard held, decoupling diff 0.0)
- Verdict: `phase1153/results/p1153_verdict.json` — **G1 PASS**
- Spend (append-only): `phase1153/results/p1153_spend.jsonl` —
  final cumulative {0 audits / 9,825 screens / 1,612 refined}
  vs caps {30 / 20,000 / 3,000}.
