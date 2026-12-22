# Phase 1253 memo — THE SMOOTH ALL-CARRIER HOST (MEMBER LINE, STAGE-0)

**VERDICT: K2 FAIL.** Diagonal content delivered smoothly
at the standing member's own levels does not dominate the
flux pair — it does not reach the block's diagonals at
all. The host fails at every off-sample deciding point,
by the same mechanism as 1252's shift-only host, and the
anatomy names why the member's escape does not transfer:
the block's diagonal gap is a property of the shift
profile's own jets, and what beats flux in the standing
family is diagonal JET content (writes at anchors), not
level content. Spend {0 audits / 8 screens / 482 refined}
vs caps {40 / 120,000 / 6,000} — inside on every axis; no
guard softened; no pickle. Ledger not touched.

The question (entry 2445, on 1252's anatomy): 1252's
smooth shift-only host kept a healthy block scale but
failed Type-I everywhere — a pure shift profile's stress
is flux-carried, the antisymmetric pair ±3.942 against
diagonals ~200× smaller. The standing member gets its
Type-I-ness from diagonal content delivered by knots and
writes, and the same flux-vs-gap shape was just cured at
the left edge by raising the gap (1249). The untested
combination: deliver the diagonal content SMOOTHLY — a
few-mode analytic base across all carriers, at the
member's own levels.

## 1. Novelty control — the genus is unposed

Checked against the three named records, verified
against the primary files (full record in
p1253_plan.json):

- **1220 Arm G** (records read): a smooth Gaussian
  A·exp(−((r−24.218)/0.05)²) imposed in the σ sector ON
  the write-carried member at one knot address — its
  jets added to the resident state's σ jets, the rest
  re-solved; the question was a D-support lift at
  flanking dust radii (scoped negative, entry 2379).
  An addition on the patchwork, not a smooth base; one
  sector, one address.
- **The trial line (Phases 235–253)** (Phase 244's memo
  read): Alcubierre/Natário profiles on the
  WarpFactory-era instrument for type-wall/kinematics
  questions — type irreducible in that profile class.
  Different instrument (predating the D3n/true-frame
  machinery), and pure shift profiles: the lineage's
  diagonal-content carriers were never in play.
- **Entry 2228's front account** (read in full):
  943/969 knot-carried PPoly bases + writes; the window
  host inside the same machinery; SPH-MC write-carried;
  TOR-HD knot-value toroidal; the Gate-68 rotating
  member on the same machinery; near-trapping analytic
  but a static core decided on doorway fences; laminate
  a composite of the member's structure. No smooth
  few-mode all-carrier base anywhere. A ledger-wide grep
  finds no "all-carrier" formulation.

Measured grounding (charged, p1253_grounding.json): the
982 base carriers over [24.10, 24.31] — _a a slow drift
−0.3537 → −0.3495 (band jets |d1| ≤ 0.021, |d2| ≤
0.0023); _m +6.063 → +6.072 (|d1| ≤ 0.043, |d2| ≤
0.029); _S the wall step with knot-localised jets;
_σ identically zero. And a fact the design rests on:
**the full member's carriers are identical to the
base's throughout the grounded range** — all 376 of the
member's writes are centred at r ∈ [1.74, 17.67] and
its redesigns at r ∈ [12.45, 17.69]. At the wall, the
standing member IS its base carriers.

## 2. Entry controls

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0 — matches 1252's record.
- EC-HOST redux: PASS at diff 0.0 — 1220's EC-DUST
  record (BREP, β = 1.0, r = 24.245, θ = π/2, true-frame
  route) reproduced exactly through point_mp_pt: D3n
  2.5476040827463215e-11, min_margin
  7.921318969979361e-05, s 9.095174477955067e-05,
  Type-I.
- EC-FLUX: PASS at diff 0.0 — 1252's anatomy point
  (r = 24.20025, θ = π/2, β = 1.0, 1252's own SmoothHost)
  reproduced through the corrected-driver route: all
  nine block entries mp-exact, Mb[0,2] =
  +3.942071219672746046454298, diagonals (0.017475…,
  0.017426…, −0.160790…), D3n −62.127853352627085,
  non-Type-I. The diagonal reads below are measured
  against exactly this flux.

## 3. The host (stated on the record before reading)

A smooth few-mode analytic base across all carriers —
no knots, no writes, no anchor lattice; analytic jets
at dps 50. **3 active modes.** Every amplitude is a
measured level of the 982 base's own carriers; nothing
tuned, scaled or fitted (full statement in
p1253_plan.json):

- _S(r) = S0·(1 − tanh((r − R)/w))/2 — **verbatim
  1252**, S0 = 0.028988964551345586, R = 24.205,
  w = 0.0075 (1 mode). The flux to beat is therefore
  EC-FLUX's flux, unchanged.
- _a(r): a quadratic Taylor mode about r = 24.2
  carrying the base _a carrier's own measured jets
  (−0.35156206340172125, +0.020782563893688447,
  −0.002290325744325361) (1 mode). The base _a is a
  slow smooth drift, so the Taylor mode tracks it
  across the band (Taylor range [−0.35219, −0.35094]
  vs measured [−0.3521, −0.3508]).
- _m(r): likewise, with the base _m jets
  (+6.067723108194698, +0.04236647751076202,
  −0.028272613305822432) (1 mode; Taylor range
  [6.0666, 6.0689] vs measured [6.067, 6.069]).
- _sigma ≡ 0 (0 modes) — the base's own measured
  state: no σ base exists in this lineage, and the
  member's σ writes read zero (value and jets) across
  the whole grounded range. There is no σ content at
  the wall to smooth; the host's diagonal content is
  carried by _a/_m, as the standing member's is at
  this wall.

Grid (1252's verbatim): 120 points r_k = R + (k+½)·
0.0005, k = −60..59, over the wall band [24.175,
24.235], θ = π/2, deciding strength (point_mp_pt,
dps 50); control at β = 0.1363; the flux-vs-gap
anatomy (block through the p1252_anatomy2 route) at
every point. A point passes iff Type-I, min_margin
≥ 0, and D3n ≥ F = 1e-08.

## 4. The deciding reads

**β = 1.0: 0 of 120 points pass. 0 of 120 are Type-I.**
D3n is negative at all 120 points (min −31.17, median
−0.768, max −4.31e-04); no point carries EC margins.
The failure is ~2× shallower than 1252's (median
−1.531) and identical in kind at 100% of points.

**The block scale does NOT collapse.** s reads min
0.0104 / median 0.4376 / max 2.7930 — healthy, and
equal to the flux magnitude at essentially every
point, as in 1252. The dust limb of K2 does not fire:
the added diagonal content does not reintroduce any
collapse, because (next section) it does not reach
the block at all.

**β = 0.1363 (control): the same failure.** 0/120
Type-I, D3n negative at 120/120 (median −0.0143),
cure ratio median 0.0028. Not a β = 1 effect.

## 5. The anatomy (the forcing, named)

The cure statistic is the (0,2) sub-block's reality
condition: with flux pair ±f and diagonal gap
g = Mb[0,0] − Mb[2,2], the sub-block spectrum is real
iff |g| ≥ 2|f|. Across the β = 1.0 grid the cure ratio
|g|/(2|f|) reads min 0.00014 / median 0.0206 / max
0.0410 — **at no point does the gap come within a
factor 24 of the cure line.**

At the EC-FLUX point (r = 24.20025, θ = π/2, β = 1.0),
side by side with 1252's shift-only block:

| | 1252 (_a=_m=0) | 1253 (all-carrier) |
|---|---|---|
| Mb[0,0] | +0.017475 | +0.017584 |
| Mb[1,1] | +0.017426 | +0.017540 |
| Mb[2,2] | −0.160790 | −0.161847 |
| flux ±Mb[0,2] | ±3.942071 | ±2.792985 |
| gap g | 0.178265 | 0.179431 |
| cure ratio | 0.02261 | 0.03212 |
| D3n | −62.128 | −31.171 |

Three facts, all measured:

1. **The diagonals do not move.** Adding the full
   _a/_m content at the base's own levels changes the
   block's diagonals by (+0.00011, +0.00011, −0.00106).
   In this ansatz's adapted frame, the wall block's
   diagonal entries are set by the shift profile's own
   jet structure, not by the lapse/mass carrier levels.
2. **The flux falls, by a near-uniform factor.** The
   _a/_m content rescales the flux pair by 0.7085 at
   the anatomy point, and by 0.7079–0.7085 across the
   band's min/median/max — a frame-level rescaling,
   not a competition the gap can win: the gap is
   unchanged (0.17827 → 0.17943) while the flux would
   need to fall a further ~31×.
3. **The gap is the _S profile's own.** It sits at
   ~0.18 in both hosts, two orders below the flux it
   must beat — exactly 1252's structure. The member's
   family escapes the type wall not because its base
   carriers carry the gap (at the wall they demonstrably
   do not) but because its WRITES put O(1–15) diagonal
   JET content at anchor radii, at the flux's own
   scale. That is sharpness — the very quantity the
   continuum certificate prices (1179's law, the
   carrier arc). Smooth level content is not a
   substitute for it at any point on the grid.

Stated plainly: **the one untested combination is
tested, and the escape does not transfer.** Both smooth
genera fail at the same wall (flux dominance); the
write-carried family passes the type wall only by
paying in jets, and then meets the D wall. The
obstruction's genus-independence (entry 2444) extends:
not only does no genus produce a pointwise-clean
β = 1 host, the two genera's failures now share one
mechanism, and the family's one escape from it is
priced by the other wall.

## 6. Verdict basis

K1p's bar (≥ 50% of off-sample points Type-I with all
margins non-negative and D3n ≥ F at β = 1.0) is met at
0%. K2 fires on the flux limb in its strongest form:
the flux pair dominates the diagonal gap at 100% of
deciding points at both betas (cure ratio ≤ 0.0410
everywhere), so no point is Type-I and no point
carries margins. The dust limb does not fire (no
s-collapse); the margins-with-Type-I limb does not
arise (Type-I holds nowhere). Per the registration's
scope clause this is kill-test depth on the registered
profile, not a no-go theorem.

## 7. What remains

The smooth genus closes at kill-test depth, both forms
decided, mechanism on the record. A smooth profile with
_a/_m amplitudes far above the base's own levels would
be a different host — tuned, not base-faithful — and is
not registered here; the measured scaling is the record
any such proposal must answer (the full base content
buys a 0.708 flux factor and no gap; the cure needs
~31× more). The smooth host's further ladder
(sourceability, full audit, acceptance, certificate)
is moot at K2. BREP, BREP2 (in audit) and 982's member
remain NOT FTL-legal at every outcome.

## Incidents

None. No driver crash, no cap approach, no re-run: the
corrected-driver pattern (I-1252-2) was used from the
start for every block read, and EC targets were kept on
the routes that banked them (I-1252-1). The inherited
p752 RuntimeWarning appeared in the grounding evals'
logs (lineage-known); no deciding read affected — both
ECs at diff 0.0 are the standing evidence.

Ledger not touched.
