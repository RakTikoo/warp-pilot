# Phase 1151 — The Destination Feasibility Kill-Test

**VERDICT: D2 — FAIL. Attribution: INTRINSIC TO THE WINDOW AT β\* = 1.045.**
**The poison is the member's own field, not the path's needle writes. At this
address the pose front and the member front merge (entry 2239's named
consequence).**

Charged at ledger entry 2239 as the narrowed successor to 1150 R2: at the
single instant β = 1.045 and the needle window (25 footprint radii), does a
clean destination state exist at all — and is the poison the path's writes or
the member's own field at that speed? Registration:
`phase1151/results/p1151_registration.md` (written before any spend; boundary
tolerance BND_TOL = 1e-4 in the slot-weighted jet norm per channel at the
window's extreme radii r_lo = 24.2036185899, r_hi = 24.2606185899; smooth
B-spline window corrections at n = 20 primary, n = 40 / n = 10 diagnostic;
acceptance by true frozen reads only). Spend:
**{0 audits / 1,532 screens / 0 refined}** against caps
**{30 / 20,000 / 1,500}** — inside on every axis; no guard stopped or was
softened. VM-serial, stated on the registration's face (arms sequential by
design; the laptop-pool tree lacks this lineage's phase directories — the
1142/1150 finding).

---

## 1. Entry controls and posing reads — all pass

- **EC-1151-A (control (a)) — PASS at diff 0.0.** The standing footprint at
  β = 1.045 reproduced state-for-state from 1147's banked reads:
  **21/25 radii bad, worst margin −338.5841685627062** at r = 24.2456185899,
  8 undefined-margin states.
- **EC-1151-B (posing read (b)) — THE MEMBER-ONLY READ.** The standing path
  with all 12 needle writes OFF, at β = 1.045, over the 25 window radii:
  **bad at 24/25 radii** — worse in count than the standing destination
  itself (21/25). Worst *defined* margin **+1.0555846747063067e-07** at
  r = 24.2576185899 (the only clean radius). Anatomy of the 24:
  - 19 radii carry a hairline Type-I fringe: 2–4 bad directions each, every
    bad direction a Type-I failure with D3 at dust scale (max D3 among bad
    directions −1e-35 … −1e-37), and **every defined margin positive**
    (+1.3834730347351998e-07 … +1.2442369140385332e-06). There are no
    margin-negative directions anywhere in (b).
  - 5 radii are fully non-Type-I (26/26 directions): the four left-edge
    radii 24.2036185899 / 24.2066185899 / 24.2096185899 / 24.2126185899 and
    r_hi = 24.2606185899 (least-broken-direction D3: −3.8e7, −3.4e10,
    −3.3e6, −2.6e-28, −3.0e5).
  - The needle writes were **net protective**: they hold their three centres
    clean in the standing state (24.2156185899, 24.2406185899, 24.250973929),
    and all three are bad in (b).
- **EC-1151-C (control (c)) — PASS at diff 0.0.** 1150's needle-off edge read
  at β = 0.97 reproduced: 5/25 radii carry a bad direction (the same five
  fully-non-Type-I edge radii as in (b)), worst defined margin
  +1.7980657719061345e-06. The edge disease pre-exists at β = 0.97; at
  β = 1.045 it covers the window.
- **EC-1151-QS0 baselines.** Standing Tier D audit at β = 1.045: 0 bad
  directions (188 radii). Standing guard reads at β = 1.045: 30/34 bad,
  worst −599.2031562766924.

**Supplementary read (verdict stage, I-1151-1): the bare member.** The 982
member alone — no path writes of any kind — at β = 1.045 over the window:
**bad at 23/25 radii**, worst defined margin +1.0555846747063067e-07, clean
only at 24.2576185899 and 24.2606185899
(`phase1151/results/p1151_bare_member.json`). The member itself carries the
disease; the non-needle path writes add one net bad radius (24.2606185899);
the needle writes remove three.

## 2. Construction — no candidate reaches D1 or D1p

Construction form: background path (needle writes removed) + four B-spline
correction series over the span, solved by 1149's machinery with the
I-1149-4 repaired `solve_lp` (row equilibration; HiGHS primal feasibility
tolerance 1e-6; recomputed violation banked per round). Targets: footprint
cleanliness itself — expressly not the standing centre reads. Every arm
stalled identically: the round-0 LP step, certified against the linearised
model, **explodes on the true surface** (true V worse than V0 by 4–19
orders), and the improvement-only rule leaves the candidate at its anchor.
This is the 1147/1149 linearisation anatomy recurring at every anchor —
including, new here, at the mild background anchor with no needle jets
(arm 20-zero) and with the boundary rows deleted entirely (the relaxed
diagnostic, whose LP reports violation 0.0 — full linearised feasibility —
and whose step still lands at true V = 7.3e23).

| candidate | footprint bad | worst margin | boundary | QS | class |
|---|---|---|---|---|---|
| zero (θ=0 = read (b)) | 24/25 | +1.0555846747063067e-07 | dev 0.0, **held** | QS1 fail (10 Tier D bad dirs in span vs standing 0); QS2 held | neither |
| 20-st (n=20, needle-fit start) | 24/25 | −135.05808726456974 | dev 6.05e6, not held | QS1 fail (52); QS2 fail | neither |
| 20-zero (n=20, zero start) | 24/25 | +1.0555846747063067e-07 | dev 0.0, **held** | QS1 fail (10); QS2 held | neither |
| 40-st (n=40) | 24/25 | −273.5084835238909 | dev 2.10e7, not held | QS1 fail (52); QS2 fail | neither |
| 10-st (n=10) | 25/25 | −56.92323503793571 | dev 1.54e7, not held | QS1 fail (78); QS2 fail | neither |

The θ_st anchors' boundary violations are a property of the spline *fit*
(the clamped fit of the needle contribution rings at the span endpoints,
where the needle's own jet contribution is exactly 0.0 — measured at both
boundary radii in the EC stage); they are not a property of the destination
question, and the registered attribution rules below treat them as such.
**Best candidate: the θ=0 background state** — 24/25 bad radii, worst
defined margin +1.06e-07, boundary held exactly, QS1 not held.

## 3. Attribution — intrinsic to the window at β\*

By the registration's §8 rules, applied to the banked evidence
(`phase1151/results/p1151_verdict.json`):

- **Boundary-forced: NO.** The boundary-relaxed diagnostic (boundary rows
  deleted) reaches an internal footprint of 24 bad radii — identical to the
  best held candidate; the registered rule requires ≥ 5 fewer. The bad set
  persistent across all held candidates is 24 radii spanning the whole
  window — identical to read (b)'s bad set — not a boundary neighbourhood.
  (The boundary family does dominate the *linearised* violation at the
  θ_st anchors — 85% / 75% / 96% of the recomputed split at arms 20-st /
  20-zero / 40-st — but that is the fit's endpoint ringing, and the
  conjunction in §8 correctly refuses to call it boundary-forced: with the
  constraint removed entirely, nothing cleans.)
- **QS-forced: NO.** No candidate met the footprint clauses (best = 24 bad
  radii against the ≤ 3 bar), so QS never became the binding constraint.
  QS1 fails independently for every candidate (the background exposes
  Tier D bad directions in span that the needle writes were masking), and
  that failure is recorded — but the footprint itself is uncleaned, and
  that is what decides.
- **INTRINSIC: YES.** First exhibit: read (b). With the needle writes
  entirely off and the boundary constraint satisfied *exactly* (deviation
  0.0), the window is bad at 24/25 radii. The supplementary bare-member
  read sharpens the carrier: the member alone is bad at 23/25. The disease
  is the member's own dust-level Type-I fringe — the same character as the
  comb Gate-69 refused on (3,102 breaks; at the band, D3n a sign-indefinite
  dust quantity, 1140) — here read inside the pose's needle window at
  β = 1.045, where it covers the window instead of fringing it.

**Consequence (entry 2239's named merge):** the pose front and the member
front merge at this address. The needle segment's destination does not
exist as a clean state on this member at β = 1.045 — not because the path's
writes poison it (they were protecting their centres), but because the
member's field at that speed is itself Type-I-bad across the window. Any
successor destination at this instant inherits the member's continuum
wall; the segment question is a member question.

## 4. Scope of the verdict

D2 is a kill-test-depth verdict in the registered construction family:
smooth B-spline window corrections at three spacings (52 / 92 / 172
coefficients), two starts, LP-guided with true-read acceptance, plus the
boundary-relaxed diagnostic. It is not a theorem that no local field state
at β = 1.045 is clean. What is established by direct read, independent of
the construction family: the natural destination (member + background) is
bad at 24/25 radii, and the member alone at 23/25. What the family adds:
no correction in it cleans a single radius beyond its anchor — every
linearised step was void on the true surface at every anchor, the
1147/1149 anatomy now confirmed at a background anchor and under boundary
relaxation as well.

## 5. Incidents

- **I-1151-1 (verdict-stage supplementary read, disclosed).** The
  bare-member read of §1 was not in the registered EC set; it was run in
  the verdict stage (25 screens, inside the verdict sub-guard
  {3 / 800 / 100}) to separate "member itself" from "member + other path
  writes" for the attribution's wording. No bar was affected — D2 was
  already determined by the candidates; the read only sharpens §3.
- **I-1151-2 (log warnings, no deciding read affected).** The inherited
  lineage RuntimeWarning from `phase752/work/p752_lib.py` (invalid value in
  log) appears throughout, as in every phase of this lineage; the diff-0.0
  entry controls are the standing evidence it touches no deciding read.
  During arm 20-st's FD linearisation, RuntimeWarnings from
  `gate6/wa_auditor.py` (invalid value in sqrt) and `phase944/work/
  p944_lib.py` (overflow / invalid in cubic-discriminant arithmetic) were
  emitted at near-singular FD probe states around the needle anchor. No
  deciding read was taken from those probes: acceptance is by
  `frozen_anatomy` reads only, which completed finite for every candidate,
  and every arm's outcome (step rejected, anchor retained) is the
  conservative direction.
- No cap guard stopped or was softened; no pickle anywhere (JSON / plain
  records only); the ledger was not touched by this phase.

## 6. Records

- Registration: `phase1151/results/p1151_registration.md`
- Entry controls / posing reads: `phase1151/results/p1151_entry_controls.json`
- Construction: `phase1151/results/p1151_construction.json`
- Verdict: `phase1151/results/p1151_verdict.json`
- Bare-member supplementary read: `phase1151/results/p1151_bare_member.json`
- Spend (append-only): `phase1151/results/p1151_spend.jsonl` —
  final cumulative {0 audits / 1,532 screens / 0 refined} vs caps
  {30 / 20,000 / 1,500}.
