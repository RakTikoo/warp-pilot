# PHASE 1039 — THE E_sigma-EXACT RANGE READ — MEMO

Charge: ledger entry 2106 (Intake-62 kill-test
discipline; STAGE-0 ONLY). Question: on the
E_sigma = 0 family parametrised EXACTLY via 1028's
closed form, what scale can the deciding knots
attain with E_phi/E_psi at bar — against the posed
targets (knot 31: 5.138397736051676; knot 5:
6.537619971127869)? Verdict: **X2 — THE FAMILY
FALLS SHORT** (p1039_verdict.md). Final spend:
**7,888 / 10,000 screens, 0 audits, 0 refined** —
inside the hard cap; append-only spend file,
mirrors at sweep granularity, the guard inside the
loop throughout and never fired.

## SS0 — Entry controls (ALL PASS)

p1039_stage0.json. (a) 1035's knot-31 stall record
through this phase's point_read: scale ratio
0.6238763928213836 (reldiff 0.0), live A1 ratios
[2.4652597081310303e-11, 3.742561270390552e-17,
0.30262249709138667] — identical to the banked
digits. (b) The knot-31 polish record: scale ratio
0.6631418483129785 (reldiff 0.0); E ratios identical
under the live-denominator convention (I-1039-1).
(c) Closed-form E_sigma over the banked mu=0 state
(185 points): maxabs 2.8528598290899914e-08 vs
banked 2.852859829089993e-08 (reldiff 5.8e-16) —
pure arithmetic on banked coefficients, no screens.
(d) Base A (bank A_gn_t1) at knots 31 and 5 is the
ZERO jet vector (scale 0.0, all E ratios 0.0) — the
smoothed knots carry no jets in the warm state.
Family coefficients from p1028_coeffs.npz:
knot 31 (point 169): A 0.42858202137635715,
B 0.9999465234239077, C 0.9999465234239078;
knot 5 (point 143): A 0.46746093016686263,
B 0.9999821340334922, C 0.9999821340334927.
B ~ 1 at both knots: the registered branch (sig2
solved from the family equation) is
well-conditioned. Measured cost: 9.67 screens per
point_read. Stage-0 spend 244 (two runs, I-1039-1).

## SS1 — The parametrisation and its verification

E_sigma = exp(-2 sig0).[A sig1 + B sig2 +
2 C sig1^2]; the family is the zero set of the
bracket. Every sample: sig0, sig1 chosen; sig2 =
-(A sig1 + 2 C sig1^2)/B in float64. Sector facts
(1028, exact): E_phi depends only on phi jets
(linear, coeffs c), E_psi only on (psi1, psi2)
(linear, coeffs d), chi leaves all E rows
invariant, psi2 does not enter the scale. Across
ALL 848 family reads of the phase: max |E_sigma|
= 2.0e-15 (knot 5 Tier 1), max |E_sigma|/den
~ 1e-15, max family-equation residual 5.6e-17.
The parametrisation is exact at roundoff, verified
through the true map at every sampled point — the
registration's validity condition holds.

## SS2 — Tier 1 (the charge's letter)

Non-sigma jets fixed at the reference jets; grid
sig0 in linspace(-0.4, 0.4, 9), sig1 in
linspace(-0.6, 0.6, 25); sig2 solved; no grid point
was sig2-inadmissible at either knot (the family's
sig2 stays in (-1.3, 1.3) over the whole sig1
range). Pattern refinement on (sig0, sig1) from
the grid maximum.

KNOT 31 (reference = 1035's stall point; E_phi /
E_psi ratios there 2.5e-11 / 3.7e-17, constant
along the family): grid best 3.1100699655364346
at sigma = (-0.4, 0.05, -0.0264), refinement added
nothing at printed digits. The strict
one-parameter slice sig0 = 0.4 (the stall's own
sig0) reads 3.109712630294712: the family scale is
nearly sig0-flat (spread 4e-4 across the full sig0
range). Best point's full record
(p1039_family_k31_tier1.json): E =
[-3.7e-11, 3.5e-18, 6.9e-18], ratios
[2.47e-11, 3.7e-17, 1.9e-16], min margin -4.108,
Type-I True. NOTE the comparison that decides the
physics: the OFF-family stall point reads scale
3.205725044449484 — the exact family reaches
3.11007, i.e. 97% of the compromise point's scale.
Exactness costs ~3%, not the 37% gap to target.

KNOT 5 (reference = base A = zeros): max
0.182184641916906. With all non-sigma jets zero the
scale is the sigma sector's own diag norm on the
family — nearly nothing at this radius. Tier 1 at
knot 5 is a weak slice by construction (the
reference carries no phi/chi load); Tier 2 is the
deciding read there.

## SS3 — Tier 2 (generosity) and Tier 2b

Tier 2 per knot: 140 seeded random draws — chi
uniform in bounds; phi uniform then projected
along c to restore E_phi EXACTLY to its reference
raw value; psi1 uniform with psi2 restoring E_psi
exactly (draws failing bounds skipped: 76 skipped
at knot 31 across projection/restore/sig2 checks);
sigma on the family; admissibility = live E_phi /
E_psi ratios <= 1e-3 at the read; then a pattern
ascent (chi, sig0, sig1) from the best admissible
draw.

KNOT 31: admissible max 2.6862205303997877 — the
draws never reached the Tier-1 incumbent (the
landscape is rugged, I-1035-4; the stall point's
phi/chi setting is a strong local configuration).
KNOT 5: admissible max 2.5837871651206443 (best
point: phi = (-2.7075, -0.0249, -0.6653) with
E_phi restored to 0 exactly, chi =
(-0.5739, 0.9101, 2.8287), sigma =
(-0.3745, 0.096, -0.0633); E ratios
[0.0, 3.7e-17, 2.1e-15]).

Tier 2b (I-1039-2): pattern ascent on (chi, sig0,
sig1) seeded at the Tier-1 incumbent, phi/psi held
(their ratios are exactly invariant under chi and
sigma motion; verified per read). KNOT 31:
3.110110225023107 (the incumbent, +4.0e-5; one chi
coordinate moved 0.8153 -> 0.784). KNOT 5:
1.1094294500166295 (chi alone from the pure-sigma
point; below the Tier-2 draws, which also had phi
motion). 

## The result

Family attained maxima vs targets:
knot 31: 3.110110225023107 / 5.138397736051676
= 0.605268 (short 2.02829);
knot 5: 2.5837871651206443 / 6.537619971127869
= 0.395218 (short 3.95383).
X2: the deciding knot falls short on the exact
family, so the parametrised construction cannot
source cluster B; knot 5 falls short too (no X3
split — its read is a second shortfall, not an
isolated target-repose). The reopening dies at
stage-0 cost. The strengthened statement and its
strength grading are in the verdict: the residual
fight cost ~3% of scale, not the gap; what binds
is the sigma sector's carrying capacity on its own
EOM surface, at both knots. The full construction
+ solve (~60k + 120-180k as priced at entry 2106)
is NOT registered — its premise failed the
kill-test. Spend by stage: stage 0 244; tier 1
knot 31 2,189; tier 1 knot 5 2,135; tier 2 knot 31
~1,935 (est. from mirror deltas); tier 2b knot 31,
tier 2 knot 5, tier 2b knot 5 the remainder to
7,888 — all lines in p1039_spend.jsonl.

## Incidents

**I-1039-1 (control (b)'s denominator convention).**
The registration posed control (b) with
denominators frozen at the stall point (the polish
memo's "den0 frozen A1-floored" — the convention of
the residuals INSIDE 1035's solve). The banked
record's E_ratio_live field is in fact the LIVE
convention, as in construct4's records: under
live denominators the polish record reproduces
EXACTLY (scale ratio reldiff 0.0; E ratios
identical, live_max_reldiff 0.0); under the
stall-frozen convention it does not (E_sigma reads
0.0194 vs banked 0.28434). The control was amended
on the face (stage-0 script, commented) to the
record's own convention and stage 0 re-run; both
conventions' numbers are carried in
p1039_stage0.json. No deciding read of this phase
is affected: all family reads use live denominators
throughout, the lineage convention.

**I-1039-2 (Tier 2b added, generous direction).**
As registered, Tier 2's ascent seeded only from
the best draw; at knot 31 the draws never reached
the Tier-1 incumbent, so the tier as registered
would have understated the family's reachable
range. Tier 2b (ascent seeded at the incumbent,
chi opened) was added BEFORE the verdict was
drawn, disclosed here; it changed no outcome (the
incumbent stands at both knots) and its spend is
inside the cap.

NO ledger append made.
