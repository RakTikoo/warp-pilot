# Phase 1262 — Memo: the micro-descent at 24.2036185899

**Verdict: K2 FAIL.** No rung of the micro-ladder achieves
centre-cure and interior-clean at this radius — no rung is
centre-cured at all, and no rung is interior-clean at all. The
one band 1258 left to extrapolation is now measured, and the
extrapolated near-touch is refuted: the two conditions' measured
amplitude ranges are disjoint, with a both-fail dead zone between
them. The DISP form closes for adoption **by measurement** at all
four radii, no unresolved hairline. Spend {0 audits / 0 screens /
3,952 refined} vs caps {20 / 60,000 / 4,000}.

## Entry controls — ALL PASS at diff 0.0

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  sympy 1.14.0 / mpmath 1.3.0, dps 30 route (1258's stack,
  identical).
- **EC-CURE** (52 refined): the per-radius cure builder (BREP +
  this radius's 1249 cure writes) reproduces 1249's banked
  deciding read at k = −16 at diff 0.0, both betas, 26 dirs
  (worst D3n +169.366 @1.045 / +169.381 @0.97).
- **EC-INTERIOR** (260 refined): this radius's 10-point subset of
  1250's 72-point interior set on the combined builder reproduces
  1250's acceptance summaries at diff 0.0 on every field present
  in the banked record. All 10 points predate the
  `n_dirs_no_margin` field; the absent field was noted at every
  point, never compared (the I-1258-1 handling, applied from the
  start).
- Spend file verified absent/fresh before first charge; every
  record carries this phase's own caps.

## The ladder (banked in `p1262_plan.json` before any read)

DISP− at 24.2036185899 only, geometric ratio 4:
k ∈ {−2.56e-04, −6.4e-05, −1.6e-05, −4e-06, −1e-06, −2.5e-07,
−6.25e-08}, each rung read at 1258's strength (centre deciding
read, 26 dirs × both betas, D3n AND margins; full 18-point
support interior at mp on 1250's point set for this write).
Anchors: k = 0 (banked) and k = −0.0009765625 (1258's fresh
rung). Criteria verbatim from 1258/1250, None-safe throughout.

## Per-rung reads (β = 1.045 / β = 0.97)

| k | centre worst D3n | centre min margin | interior bad | interior worst margin |
|---|---|---|---|---|
| 0 (banked) | −5.365e-11 / −3.691e-11 | +2.374e-06 / +2.744e-06 | 6/18 | +4.834e-07 |
| −6.25e-08 | −5.720e-11 / −4.147e-11 | +1.742e-06 / +2.189e-06 | 7/18 | +5.720e-07 |
| −2.5e-07 | −6.909e-11 / −5.213e-11 | +1.543e-07 / +6.207e-07 | 7/18 | +1.543e-07 |
| −1e-06 | −1.458e-10 / −1.251e-10 | none (26/26 dirs) / none | 12/18 | −9.523e-07 |
| −4e-06 | −1.543e-12 / +2.433e-12 | −2.310e-05 / −2.308e-05 | 14/18 | −2.328e-05 |
| −1.6e-05 | +1.888e-10 / +1.889e-10 | −1.047e-04 / −1.047e-04 | 16/18 | −1.062e-04 |
| −6.4e-05 | +2.792e-09 / +2.792e-09 | −4.313e-04 / −4.312e-04 | 16/18 | −4.377e-04 |
| −2.56e-04 | +4.369e-08 / +4.369e-08 | −1.737e-03 / −1.737e-03 | 16/18 | −1.764e-03 |
| −9.766e-04 (1258) | +6.322e-07 / +6.322e-07 | −6.639e-03 / −6.639e-03 | 16/18 | −6.741e-03 |

## Where the bounds sit — measured, not extrapolated

**Centre D3n condition** (worst-dir D3n ≥ 0, both betas): first
holds at |k| = 1.6e-05; fails at 4e-06 at β = 1.045
(−1.5e-12; β = 0.97 alone crosses in (1e-06, 4e-06]). Bound
bracket (4e-06, 1.6e-05]. 1258's linear extrapolation said
~8e-08 — the measured response is superlinear in |k| above the
crossing (×14.5–15.7 growth per ×4 amplitude step), putting the
true bound ~50–200× higher than the extrapolation.

**Centre margin condition** (margins present and ≥ 0, both
betas): holds at |k| ≤ 2.5e-07 (and at k = 0); fails at
|k| = 1e-06 — where the centre has *no* margin-carrying dir at
either beta (26/26) — and at every larger rung, where 1258's
affine law (min margin ≈ +3.9e-06 − 6.8027|k|) reproduces every
fresh read to ~1%. Bound bracket [2.5e-07, 1e-06).

**The two centre conditions are disjoint by measurement**, and
between their brackets lies a dead zone, |k| ∈ [1e-06, 4e-06],
where both fail at once (at 1e-06: D3n negative and margins
absent; at 4e-06: D3n negative at β = 1.045 and margins
negative). The holds-edges miss by a factor 64; the bracket
edges by a factor ≥ 4. There is no near-touch anywhere near
7–8e-08: at 6.25e-08 and 2.5e-07 the margins are healthy and
the centre D3n is *more* negative than at k = 0 — the write
first deepens the hairline (−5.365e-11 → −6.909e-11 →
−1.458e-10 at 1e-06) before its gap response turns D3n around.

**Interior**: never clean at any rung. The worst interior
margin stays positive through |k| = 2.5e-07 (+1.54e-07) and
turns negative at 1e-06 (−9.52e-07) — the interior margin bound
sits in (2.5e-07, 1e-06), also above its extrapolated ~7e-08.
The interior's badness changes character across the ladder —
D3n hairlines only at micro amplitudes (7/18 bad at 6.25e-08
and 2.5e-07, every interior margin positive; the micro-write
even adds hairline-bad points over bare BREP's 6/18), margin
violations at larger amplitudes (16/18) — but it never
vanishes. The interior contains the centre point itself
(offset +0.0001), so its D3n side inherits the centre's
measured bound.

**Sub-band [1e-08, 6.25e-08]**: no fresh rung, closed by the
bracket registered in the plan before running — both endpoints
(k = 0 and k = −6.25e-08) fail on the D3n side with all margins
positive, and the measured D3n trend above the bracket stays
negative until 1.6e-05. A cure inside the sub-band would need
a sign reversal of the D3n response inside a factor-6.25
interval that occurs nowhere in the five-plus measured
decades. Stated as a bracket, not a read.

## Incidents

None. No re-charges; the spend file is a single clean sequence
of 3,952 unit charges reconciling exactly by stage (EC-CURE 52
+ EC-INTERIOR 260 + centre 364 + interior 3,276). The
inherited p752 RuntimeWarning appears in driver logs only; no
deciding read affected (every entry control at diff 0.0).

## What remains

The DISP form is closed for adoption by measurement at all
four radii — the other three by 1258's curves, this radius's
hairline by this descent. Per the registration's K2 clause,
the left-edge address rests on 1237's background-structure
form — a modification of the member's background structure
where the flux lives — untested and unpriced; nothing is
charged here. 1249's K1 stands on its own registered bars and
is not re-judged; 1250's refusal of the combined object
stands; BREP stands as the successor candidate. BREP, the
combined object and 982's member remain NOT FTL-legal at
every outcome.
