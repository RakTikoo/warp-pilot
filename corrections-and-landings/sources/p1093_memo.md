# Phase 1093 — THE RESPONSE-CEILING ANATOMY: memo

Registration: p1093_registration.md (+ Amendment
A1). Verdict: p1093_verdict.md — **Y2**. Records:
p1093_stage0.json (stage 0 + 0b), p1093_ladder.json,
p1093_responses.json. Spend at close: **792 / 800
refined; 1 / 3,000 screens; 84 f64_points** (the
f64 accounting counter — see I-1093-2). No ledger
append by this phase.

## What was asked

1091 grafted the 72-jet carrier train onto 1084's
far-side bank and got almost nothing (420 evals;
sampled minimum at cells 1/8 never reached 1e-10;
ceiling 4.531e-11 at B_D ×183). Its explanation:
1082/1084's uniform scale-down divided the base's
D3n VARIATION SCALE ~100×, and the carrier couples
through that scale. This phase measured the
carrier's level and B responses per unit amplitude
on three bases at matched designs, against each
base's own variation scale, all on the true route.

## Stage 0 — entry controls (all passed)

EC-A PASS (file round trips; carrier(joint, u*) ==
1080's amplitude file exactly; carrier(base, 0) ==
base for all three bases). EC-JOINT, EC-PLATEAU,
EC-FARSIDE all PASS at diff 0.0 (full-zone true
reads reproduce the banked records: floors, counts,
attaining-cell sampled/B on both legs).

EC-CEILING PASS — 1091's eval-277 state was
reconstructed exactly (incumbent dv_212 + 3e-5 in
v on the (da, c2, j2) coordinate): the FIRST
candidate verified on the f64 route digit-for-digit
against eval 277's log (sampled 4.5314394159294726
e-11 / 4.5314394159504714e-11; B 1.2727267190270792
e-07 / 1.272726719027072e-07), and the TRUE read at
cells 1/8 confirms the datum on the deciding route:
sampled 4.5314393666132094e-11 / 4.531439366618363
e-11, B 1.2727267170509042e-07 / 1.2727267170515655
e-07 (rel diffs ~1.1e-8 / ~1.6e-9, bars 1e-3).
**1091's ceiling datum is a true-route fact.**

## The variation scales (true route, attaining cells)

| base | V_spr (mean) | V_tay (mean) | s̄ (stress scale) |
|---|---|---|---|
| joint (cells 4/5) | 7.370e-11 | 4.929e-10 | 2.547e-02 |
| plateau (cells 4/5) | 2.290e-10 | 1.438e-09 | 3.412e-02 |
| far-side (cells 1/8) | 1.202e-10 | 3.479e-10 | 4.199e-05 |

**The premise's central fact is false.** The
far-side base's D3n variation scale is NOT ~100×
smaller than the joint base's: it is ×1.63 LARGER
on V_spr and ×0.71 on V_tay — the same order on
both measures. (On the far-side base the spread is
carried by two stencil-corner excursions to
~1.1e-10 over a ~4e-12 centre.) What the uniform
scale-down actually divided was the STRESS scale:
s̄ on the far-side base is ×1/606 of the joint
base's. D3n is normalised by s⁴, so its variation
is scale-free and did not inherit the division.

## The ladder (design A = base + λ·u*, true route)

| base | λ | sampled_D (attaining, min) | Δ vs base | B_D (max) |
|---|---|---|---|---|
| joint | 1 | +3.9155742335208346e-08 (banked) | **+3.9154e-08** | 3.708e-02 (banked) |
| plateau | 1 | +3.516247867374124e-08 | **+3.5156e-08** | 6.425e-02 |
| far-side | 1 | −1.4250256356869148e-07 | **−1.4250e-07** | 3.131e-05 |
| far-side | 10 | −1.4351368061542014e-05 | **−1.4351e-05** | 3.242e-03 |

Notes on the reads:
- On the two unflattened bases the train responds
  as designed and nearly identically (Δ ratio
  plateau/joint = 0.898) despite a ×3.1 variation
  difference — the response is not a function of V
  there either; the fitted exponent is ≈ −0.10.
- On the far-side base the same train drives the
  attaining cells' D3n strongly NEGATIVE — the
  response is ×3.64 the joint response in magnitude
  and opposite in sign. It is not weak; it is an
  overwrite. At λ=10 it grows ×100.7 (≈ λ² — the
  train's quadratic self-response), and at both
  λ=1 and λ=10 the m leg at cells 1/8 is UNDEFINED
  on the mp route (sampled None: the graft destroys
  Type-I definedness there).
- L3 (joint λ=0.3) and L5 (design B, far-side λ=1)
  were skipped-by-reserve (792 + cost > 800),
  recorded in p1093_ladder.json.

## The law test and κ*

Registered fit, design A at λ=1: exponent from the
plateau point p = −0.0950 (V_spr) / −0.1006 (V_tay);
predicted far-side Δ = +3.74e-08 / +4.06e-08;
measured −1.4250e-07. The measured ratio
Δ_f/Δ_j = −3.64 is negative — no power of a
positive variation ratio reaches it. **The law
fails for both measures, on the sign.** κ* is
UNDEFINED under its registered definition
(Δ_f(10) ≤ Δ_f(1) < 0 < Δ_j: the far-side level
response never goes positive, so no amplitude
restores the joint response), and B_D at λ=1 is
already 3.131e-05 — 2,847× the 1.1e-08 band.

## The true obstruction (named from the measurements)

The carrier does not couple through the base's
D3n variation scale; there is no variation-scale
law. What 1082/1084's scale-down divided was the
base's stress scale (s̄ ×1/606), and D3n — being
s-normalised — kept its variation. The fixed
ABSOLUTE train is a small perturbation on an
unflattened host and responds there as designed;
on the flattened far-side host the same train is
~600× larger relative to the host's own stress,
i.e. non-perturbative: the attaining cells read
the train's own quadratic self-response (negative
at cells 1/8, λ²-scaled), not a base response, and
the graft breaks the m leg's definedness. 1091's
4.531e-11 ceiling (now true-route-confirmed) was a
property of 1091's constrained probe space — its
merit fenced precisely these failure modes (band
rows, dust caps, definedness) — not evidence of a
weakly-responding base. The far-side base responds
violently; in the wrong direction, and
off-certificate. The two bases' deficits are not
complementary under this graft for a second,
deeper reason than 1091 supposed: there is no
amplitude at which the train is both perturbative
on the far-side host and strong enough to matter,
because "perturbative" there means ~600× smaller
than the design that already fails on floors on
the joint host.

## Successor (per the charge, Y2 branch)

The certificate-in-loop campaign on the JOINT base
(1087's successor (a)) stands as the gap line's
successor: ~15,000 screens + ~2,000 refined, D
side closable on 1087's evidence, m side a ~670×
level problem not expected to close. A far-side
re-scaled carrier does NOT price: the measurement
shows there is no re-scaling to price (κ*
undefined; the response is sign-negative at every
amplitude read). A carrier redesigned in RELATIVE
units (train scaled to the host's s̄) would be a
new genus, not a re-scaling of this one, and is
named here only as a reopening direction, unpriced.

## Incidents

I-1093-1 (stage-0 script defects, caught before
any deciding read, no charge beyond init): the
first stage-0 launch called a non-existent
install_repair987 path on the lib (the lineage
form is L.S.install_repair987()); the second
launch stopped on the lib's cross-check literal
for cell 5's m-leg B on the joint bank (a digit
transposition in the coordinator's literal —
0.32592624788133684 vs the disk record's
0.3259262478813634). Both fixed from source/disk;
the EC targets were always the disk records.

I-1093-2 (EC-F accounting; Amendment A1): stage 0
completed every control, but the registered EC-F
screens expectation mis-specified the machinery's
counters (f64 point work accounts under
f64_points, 84 for the one candidate tried;
screens advanced 1). EC-F's substance passed
(foreign md5s unchanged in-process; refined
advance exactly 591), but the script exited on
the equality assert before dumping its record,
losing the in-memory variation extractions.
Amendment A1 (filed before the ladder) restated
EC-F in the machinery's counters, recovered the
variation measures by direct stencil-point reads
(stage 0b, 78 refined, advance exact), and
reprioritised the ladder to protect the deciding
reads (L1, L2, L4 ran; L3, L5 skipped-by-reserve).
No verdict bar, cap, definition, or registered
read changed under the amendment.
