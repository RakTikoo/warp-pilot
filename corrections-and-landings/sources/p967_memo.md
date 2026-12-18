# Phase 967 — The Tail's Edge

**Verdict: E2 — THE EDGE IS BOUNDED.** On the tail-on variant
(966's construction), no shaping of the tail's rising edge in
the registered design space clears the edge. The binding term
is **curvature — the lapse's second jet a″, as carried by the
builder's float64 spline representation** — with **centre
regularity** (the mass spline's undershoot below R_in) binding
the seven sub-R_in radii. Capacity is explicitly *not* the
binding term: widening the rise bought capacity and cleared
most of the mid-foot range, and what remains is representation
noise, not a density shortfall. **No member is banked; the
selection is null; 966's variant remains unbanked; 943's
member stands.** The dust band's collapse (966) is untouched:
the band reads 0 at both scopes in 24 of 26 probes.

Registration: `phase967/work/p967_registration.md`
(E-967-1..9), filed before any deciding read. Driver:
`phase967/work/p967_driver.py`. No ledger append.
DESK: NO DATA CONTACT.

## 1. Entry controls (E-967-3) — all pass

(i) The tail-off state is canon-equal to 943's banked member
state. (ii) The doorway D3 at r = 4.2906185899 reproduces
966's banked −3.0900938568023586e-05 at diff 0.0 through 961's
path. (iii) 945's Tier-M path reproduces 966's banked
+2.1587227421150733e-07 (gate) / +8.315388894943352e-08 (β1)
at diff 0.0. (iv) 966's two spot adjudications reproduce
(0.8906185899: 26 decided-bad at both scopes; 2.6906185899:
0). (v) The base variant's TIER1 f64 rows (EDGE ∪ BAND, both
scopes) reproduce 966's banked scan rows exactly. All deciding
reads float64 exact through 900's exact instrument at true
abscissae, in 965's uniform form, NaN-aware.

## 2. The design space (E-967-1)

Base state: 966's variant — `state_comp940()` with
z[0] := 0.0. A candidate overrides the host grading
coefficients (c0, c1, c2, c3); defaults (0.0,
−107.92751032957996, 4.106403979952126, −1.7751210558850317).
Measured reason these are the edge's degrees of freedom:
ρ = ρ0·Box4_W[φ·1_[R1,R2]] with W = 3.6328174 and
R1 = R_in + 2W, R_in = 1.0 a constant of `build_host`, so
ρ_tail(R_in + s) ∝ ∫₀^s (s−d)³φ(R1+d) dd — the failing range
(s ≤ 0.51) samples φ only over d ≤ 0.51, where only the
B-splines B_0, B_1, B_2 are nonzero; the band adds B_3.
Of the brief's three placements, two are not reachable in
this build form and are recorded as out-of-form, not dropped:
*below the first sample radii* would require moving R_in
(a family constant, not a state DOF), and *inside a flat
shelf* has no object at the foot (the build form's shelves
are S-side windows at r ≥ 4.28). The reachable placement —
*spread wide across the deep interior* — is the width
ladder's wide end, probed to saturation (the 90%-mass width
d_90 reaches 9.65, the full [R1, R2] span).

## 3. Anatomy of the edge debt (E-967-4)

The base variant's edge debt (966: 660 decided directions
over 28 radii at gate, 554 over 26 at β1, r ∈ [0.8906,
1.5010]) has three channels, separated by direct jet reads
and by jet surgery at four radii (1.0156, 1.0906, 1.2156,
1.5010; the slaving pair a1s = m/(r(r−2m)),
a2s = d/dr[m/(r(r−2m))], and the density-consistent pair
m1ρ = 4πr²ρ_spline, m2ρ = d/dr[4πr²ρ_spline]):

**(a) The lapse channel binds above R_in — exactly.** The
family's rest stress is (ρ, 0, p_t, p_t) with p_r ≡ 0 by the
slaving and p_t = (r/2)ρa′ ≈ 0 at dust scale. At every
measured foot radius the entire defect is the tangential
pressure error

  δp_t = (a2_spline − a2_slaving) / (8π),

closing to three digits against the read tensor:

| r | a2_resid | δp_t predicted | p_t read |
|---|---|---|---|
| 1.0156185899 | −3.97e-14 | −1.58e-15 | −1.585e-15 |
| 1.0906185899 | −1.28e-09 | −5.08e-11 | −5.074e-11 |
| 1.1156185899 | +1.24e-09 | +4.93e-11 | +4.931e-11 |
| 1.2156185899 | +3.44e-09 | +1.37e-10 | +1.370e-10 |
| 1.5009739290 | −3.99e-09 | −1.59e-10 | −1.588e-10 |

Surgery confirms causation: replacing (a1, a2) by the
slaving pair — alone (b) or with the m pair (d) — makes
**every margin positive at both β = 0 and β = 1 at all four
radii** (all margins = +ρ up to the true p_t ≈ 0; Type-I
26/26, including r = 1.5009739290 at β = 1, where the base
jets are non-Type-I in 25 of 26 directions — the edge's
classification failures are the same defect at larger
amplitude). Replacing (m1, m2) by the density-consistent
pair (c) changes nothing (the m channel is already
consistent: |m1 − 4πr²ρ| / m1 ≤ 2e-4 at the foot), and
zeroing the S jets (e) changes nothing (S ≡ 1 at the foot;
s1 = s2 = 0 exactly). The a-residual has two regimes:

- **Regime (α), s ≲ 0.07 — the sub-ulp stretch.** The
  lapse's foot variation ∫a′ ~ 1e-17 is below one f64 ulp of
  its O(1) offset (a(R_in) = −0.6305366…, ulp 1.1e-16), so
  the spline's data is exactly constant there and it carries
  a1 ~ 1e-148, a2 = 0. The rest tensor then sits on the
  slaving cancellation ρ + 2p_t ≈ 0, and SEC fails by a
  scale-free residue ≈ −(7–8)×10⁻¹⁶·ρ at rest (a few f64
  eps of ρ), negative at every sampled radius in the regime
  at both scopes. A ratio, not an amount: no dose or width
  changes it.
- **Regime (β), 0.09 ≲ s ≲ 0.5 — data-rounding noise.**
  |a2_resid| ∈ [1.2e-9, 4.0e-9] ≈ ulp(a)/dr² (dr = 2.5e-4),
  sign oscillating from radius to radius. This term is a
  property of the representation (an absolute f64 spline of
  an O(1)-offset function on a 2.5e-4 grid), independent of
  the tail: capacity can dilute it (and did — §4) but the
  noise reshuffles with every change of the data, so
  individual radii remain luck-of-the-rounding.

**(b) Centre regularity binds below R_in.** At the seven
radii r < R_in = 1.0 the mass spline undershoots the support
boundary: m1 = −6.45e-44 at 0.9906185899 (and ρ_spline < 0
at 0.8906/0.9406/0.9906), putting a negative-density dust
tensor (margins = ρ < 0) at dust-of-dust scale, growing
geometrically toward R_in (~2288 decades per unit r, the
(2−√3) per-interval mode of the builder grid's splines).
The a-jets there are ~1e-200 and the S jets are 0 — this
channel is the spline's behaviour at the centre-side edge
of the support, and it is exactly invariant under the
design space: **182/182 bad directions at both scopes in
all 26 probe candidates** (§4). (The eighth sub-R_in
sample radius, 0.8656185899, is exactly clean — the leakage
underflows to 0.0.)

**(c) The tail itself, in dust units.** Base layer:
M_φ = 0.9375 (the φ-weighted span mass), d_90 = 0.00747,
φ(R1) = 1, ρ0 = 4.638188081523148e-04. The rise's density
onset is the 4-fold box moment law: ρ = 9.4e-20 at s = 0.001,
3.2e-15 at 0.0156, 7.6e-14 at 0.0406, 9.6e-13 at 0.0906,
1.8e-10 at 0.5010, reaching the band's 1.0e-9 at s = 0.90.
The rise's curvature flux at the foot is the a″ term above;
944's criterion at the edge reads through the same defect
(min D3 over directions is positive at most foot radii —
Type-I survives — and negative exactly where δp_t is
largest: 1.3156185899 at β1, 1.5009739290 at both scopes).

## 4. The probes (E-967-5) — no TIER1 pass

26 candidates (base + 8 width + 8 dose + 5 shoulder + 4
refinement), each read as f64 totals over EDGE
(r ∈ [0.84, 1.52]) ∪ BAND (1.9 < r < 2.9) at both scopes.
TIER1 totals (gate edge + β1 edge; the band is 0 at both
scopes except where noted):

- **Width (c1: −60 → 0, dose at base):** 1308, 1037, 785,
  818, 814, 811, 578, **552** — monotone improvement toward
  wide; the wide end (c1 = 0, M_φ = 8.18 = 8.7× base,
  d_90 saturated at the full span) clears most of regime
  (β), as the anatomy prices: capacity up ~an order, the
  a″ noise fixed.
- **Dose (c0 ∈ {−1, −0.5, +0.5, +1} at c1 = 0 and −1):**
  697, 845, 677, 660 / 860, 659, 715, 602 — the base dose
  (φ(R1) = 1 exactly) is best at both widths; the dose axis
  is inert-to-harmful, as a scale-free defect requires.
- **Shoulder (c2 ∈ {2, 0, −2}, c3 ∈ {0, +2} at c1 = 0):**
  741, 684, 925, 627, 796 — the base shoulder is best. The
  two shoulder-weakening probes are also the only ones that
  reopen the band (c2 = 0: β1 band 77; c2 = −2: β1 band
  263): the band's collapse is robust across the grid but
  not unconditional on the shoulder.
- **Refinement (c1 ∈ {−0.2, −0.4, −0.6, −0.8}):** 714, 577,
  649, 681 — no pass; neighbouring candidates differ by
  ±150 directions with no monotone trend, the signature of
  the regime-(β) rounding lottery once capacity dilution
  has done its work.

**Best candidate (c1 = 0, all else base), TIER1 = 552:**
gate 289 = 182 (sub-R_in, invariant) + 55 (regime (α):
r = 1.0010/1.0156/1.0406/1.0510 at 18/14/13/10) + 52
(r = 1.1406, 1.1510 at 26 each — regime-(β) survivors);
β1 263 = 182 + 42 (regime (α)) + 13 (r = 1.0906) + 26
(r = 1.1510). Regime (α) never clears in any candidate
(22–76 directions at gate, 27–79 at β1 across the grid);
the sub-R_in block is 182/182 everywhere. No candidate
reached TIER2; the selection is null.

**Spot adjudications (E-967-7)** on the best candidate,
through the exact instrument: gate scope at
r = 1.1509739290 — **26/26 decided-bad**; β1 scope at
r = 1.0906185899 — **13 decided-bad**. The best candidate's
surviving edge failures are genuine, not f64 artefacts.

## 5. The bound, stated at its scope

Within the build form p940-terminal-composition-pb, on the
tail-on variant, over the registered grading space
(c0, c1, c2, c3) — measured to be the only degrees of
freedom the edge samples — the tail's rising edge cannot be
shaped clear. Two representation channels bind, and neither
is capacity:

1. **Curvature (above R_in):** the lapse's second jet. The
   defect δp_t = a2_resid/(8π) is set by the builder's f64
   spline of an O(1)-offset function: a scale-free
   cancellation residue ≈ −7.7e-16·ρ where the foot
   variation is sub-ulp (s ≲ 0.07 — present for every tail
   whose band density stays at dust scale, since the
   variation vanishes at R_in faster than any fixed
   threshold), and data-rounding noise |a2_resid| ~ 2e-9
   where it is not. Shaping moves capacity against the
   second term only, and the term reshuffles per candidate.
2. **Centre regularity (below R_in):** the mass spline's
   undershoot across the support boundary (m1 < 0),
   exactly invariant under the design space (182/182 in
   26/26 candidates).

This is a bound on *edge-shaping in this build form*, not
on the variant's geometry and not on the member: the
surgery (§3) shows the same radii pass at both β with
margins = +ρ the moment the lapse carries its slaving jets.
The priced reopening is a builder-form change, outside this
phase's design space: carry the lapse as its deviation from
the foot value (a relative representation, removing the
O(1)-offset ulp floor), or impose the slaving
a′ = m/(r(r−2m)) in the builder, or give m a representation
that vanishes identically below R_in. Any of these is a new
build form and a new charge; none is a shaping of this one.

## 6. Disposition

No member banked; no recount, battery, or carriage owed
(the E1 path never opened). 966's variant remains unbanked
and 943's terminal member stands as the lineage's best.
966's result is untouched: the dust band stays collapsed
(0/0 in 24 of 26 probes; the two exceptions are the
shoulder-weakening probes at β1, recorded in §4). The
edge question's successor is the builder-form item named
in §5 — posed, not charged here.

Spend (instrument-counted, master file
`phase967/results/p967_spend.json`): audits 0/60, screens
1360/15,000, refined 104/2,500. Well inside every cap; the
E2 path spent no audits.
