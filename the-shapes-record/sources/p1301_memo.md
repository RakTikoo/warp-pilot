# Phase 1301 — the disc census-under-writes: the two-dose chain across the side band's full failing extent, priced

**Verdict: K1p POSITIVE.** The two-dose chain, continued
across the disc side face's full failing profile extent,
passes **every census address at k = 1 at all three
surfaces — 6,505/6,505** (plus_peak 2168/2168, minus_peak
2168/2168, w0 2169/2169), all Type-I, im/s = 0.000
everywhere, with census minima **min margin +14.16 and
min D3n +11.12** — not hairline passes. The disc's side
band is **paid in full at sampled strength**. The total
bill is banked: **26,128 writes** across the three
surfaces' chains (8,704 / 8,704 / 8,720 per surface;
544 / 544 / 545 chain units), at a written scale of
**max s 34.24, median s 26.84** (min 23.35) across the
census. A census at sampled strength on a test host, at
the side face's addresses. A paid side band is not a
legal shape: the front/back hairline (entry 2526) — which
the extent scan finds present on the side face everywhere
outside the band as well — and the rim (entry 2531) stand
as priced, and other angles, the speed sweep, the
continuum defence and realisation all remain. BREP and
982's member remain NOT FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1299**: all 66 cover A rows of `p1299_reads.json`
  plus cover B's six k = 1 centre rows, reproduced
  through `p1296_lib.audit_cfg` with `p1299_lib`'s
  builders, max abs diff **0.0**.
- **EC-1298**: 1299's procedure verbatim (1300's form):
  the port (static check equal; cross-route identity
  0.0 at both ξ; FD chain Tcov strings equal; FD max
  abs diffs equal to the banked floats at h = 2e-6 /
  2e-7) and all 30 aim rows at diff 0.0.
- **EC-1300**: all 99 rows of `p1300_reads.json` — the
  interior strips (3 surfaces × 2 k × 11 addresses) and
  the control strips (3 × 11 at k = 1), including the
  interior unit's 33/33 pass at k = 1 and the end-unit
  control's single-dose failures at the two peak
  surfaces — reproduced through `p1300_lib`'s chain
  builders, max abs diff **0.0** on every compared
  field.

## The extent (stage 0 (ii), from the unwritten reads)

The unwritten side face was read across the band
(1253's host, 1296's χ = 90 configuration, β = 1.0,
dps 50), anchored at the w0 ξ: δ = n·1e-4 over
[−0.024, +0.024] (481 reads), extended at 2e-4 steps
to ±0.096 with coarse probes to ±0.3 (728 reads), and
the edges refined at 5e-5 (6 reads) — 1,215 reads, all
banked in `p1301_scan.json`. The unwritten read passes
**nowhere** in ξ ∈ [23.905, 24.505], but it fails in
two distinct classes:

1. **The band.** A single contiguous **non-Type-I**
   interval — the flux pair present, im/s ≈ 1 in the
   body fading smoothly to 0 at the edges, D3n < 0 —
   containing all three surfaces, with zero Type-I
   rows inside it. At 5e-5 resolution:
   **E_lo = 24.15085** (δ = −0.05415; the row at
   −0.0542 is Type-I) and **E_hi = 24.25925**
   (δ = +0.05425; the row at +0.0543 is Type-I).
   Width 0.1084 — nine times the width of 1300's
   neighbourhood. The unwritten scale inside runs
   from s = 2.80 at the S″ peaks through 0.048 at
   |δ| = 0.024 down to the plateau at the edges.
2. **The tails.** Outside the band the read is
   Type-I, im/s = 0, on a constant plateau block
   (s ≈ 2.9e-5…3.1e-5, not decaying — the host's
   asymptotic region), failing **only** the hairline
   clauses of entry 2526: min margin = −2s
   (SEC-bound, −5.7e-5…−6.2e-5) and D3n positive dust
   below F (1e-12 down to 1e-111). This is the
   front/back faces' own hairline, present on the
   side face everywhere outside the band — a
   separately priced bill, not the band.

**Extent as stated in the plan (before the census):**
the contiguous non-Type-I interval [24.15085,
24.25925] — the side face's failing *profile* extent,
the failure the chain exists to pay. The
registration's end-effect clause presumes
unwritten-passing territory adjacent to the extent;
as measured, the adjacent territory is Type-I with
only the 2526 hairline failing, at ~1/1000 of the
band's peak scale. The chain's end effects land
there (see the end controls). The discrepancy from
the registration's literal wording is recorded here;
the full scan is banked for audit.

## The census (k = 1, the deciding amplitude)

Per surface, the chain of 1300's composition
continued: cover-A units at origins R_C + m·2e-4
covering the extent with the registered one-unit
extension in centre-span terms (C_lo ≤ E_lo − 2e-4,
C_hi ≥ E_hi + 2e-4 — every census address carries
the infinite chain's full two-dose cover). Static
spec checks pass at all three surfaces (specs equal
1279's group modulo centre; centres seen with
multiplicity exactly as stated). Reads at every
δ = n·5e-5 in the extent — every 1e-4 lattice
address and every 5e-5 half-step probe.

| surface | addresses | pass | min margin | min D3n | max im/s |
|---|---|---|---|---|---|
| plus_peak | 2168 | **2168** | +14.160 (δ −0.0102) | +11.122 (δ +0.0157) | 0.000 |
| minus_peak | 2168 | **2168** | +14.160 (δ −0.0003) | +11.122 (δ +0.0255) | 0.000 |
| w0 | 2169 | **2169** | +14.160 (δ −0.0053) | +11.122 (δ +0.0206) | 0.000 |

Texture worth banking:

- **The mechanism is 1298's, at band scale:** flux02
  is untouched everywhere (e.g. −2.796 at the
  plus_peak centre addresses, +2.796 at minus_peak,
  ≈ 0 at w0) while the diagonal block grows to
  s = 23.3…34.2 — the flux is buried under a legal
  diagonal, and the burial now covers the whole
  band, centres, seams and edges alike.
- **The floor is a property of the tiling, not of a
  place:** the three surfaces' minima agree to
  three decimals (+14.160 / +11.122) but sit at
  unrelated addresses on each surface — the written
  block dominates so completely that the surface
  identity survives only in flux02's sign.
- **The chain only adds — at band scale, and the
  far field helps the seams.** Where the census
  overlaps 1300's interior strip, the saturated
  addresses reproduce 1300's rows at diff 0.0
  (δ = +0.0002: margin +14.676544215289907 in both;
  δ = +0.00025: +22.01137672297473 in both), while
  the seam-class addresses read **stronger** under
  the full chain than under 1300's three units
  (δ = 0: +14.682 vs +10.515; δ = +0.0005: +14.676
  vs +10.592) — the accumulated delivery of ~540
  units is constructive exactly at the addresses
  that were weakest locally. The census floor
  (+14.16) therefore sits **above** 1300's strip
  floor (+10.0). No census address reads weaker
  than its 1300 counterpart anywhere the two
  overlap.

## End controls (k = 1, not bar events)

Per surface: the chain's two outermost centres and
the first 5e-5 address outside the extent on each
side — **12/12 pass**. The outermost centres read at
the single-dose scale (s ≈ 5.86 / 5.83, margins
+3.78 / +3.88, D3n +0.73 / +0.66 — compare 1299's
single-dose w0 row, margin +3.937) and pass, because
the local unwritten deficit there is the Type-I
hairline (~3e-5), not the band: one dose buries it.
The outside addresses read at full interior strength
(margins +11.4…+17.7). The chain's ends cost nothing
measurable — the end effects land in hairline
territory, as the registration's control arithmetic
intends.

## The price

| surface | units | centres (w/ mult.) | writes |
|---|---|---|---|
| plus_peak | 544 | 2,176 | 8,704 |
| minus_peak | 544 | 2,176 | 8,704 |
| w0 | 545 | 2,180 | 8,720 |
| **total** | **1,633** | **6,532** | **26,128** |

Written scale across the census: **max s 34.24,
median s 26.84, min s 23.35**. The anchor pays in
amplitude and in count: a 0.1084-wide band at the
two-dose density costs ~8.7k writes per surface
chain and holds the written block at s ~ 23–34 —
roughly ten times the band's own peak scale (2.80) —
at the weakest converting amplitude k = 1.

## Bars

- **K1p** requires every census address passing at
  k = 1 at all three surfaces. **Met — 6,505/6,505,
  census minima margin +14.16 / D3n +11.12. Fires.**
  The disc's side band is paid in full at sampled
  strength; the disc's remaining bills are exactly
  the front/back hairline (entry 2526) and the rim
  (entry 2531), both already priced.
- **K2** requires any census address failing at
  k = 1: none. Does not fire.

## Spend and incidents

{0 audits / 400 screens / 7,984 refined} vs caps
{40 / 120,000 / 12,000} and the plan's projection
{0 / 400 / 7,943}. Breakdown: entry controls 208
refined + 400 screens; extent scans 1,215; census
6,505; end controls 12; timing probe 3 (below); the
residual +41 against the projection is the restart
double-charge (below). One append-only spend file,
this phase's own, verified before first charge; the
guard sat inside every charge path and never fired.
Records banked as they completed. Two incidents,
both disclosed:

1. **Timing probe (entry 2322).** Three audit_cfg
   reads (the w0 census chain at δ = 0, +0.02,
   −0.04, run to size the census's per-read cost)
   executed before their charge was banked — an
   order-of-operations error by the coordinator.
   Charged retroactively in the spend file at the
   time of repair and disclosed in the plan; the
   values were **not** used as census rows (the
   census re-read those addresses under its own
   charge; the re-reads agree in character — all
   pass at s ≈ 23.4).
2. **Driver death at a runtime restart.** The
   census driver was killed by a runtime restart
   after banking 1,609/2,168 minus_peak rows.
   Records were intact (banked per read); the
   in-flight tranche of 50 had already been
   charged, 41 of its reads unbanked, so the
   resumed run charged those addresses again —
   final spend exceeds the plan projection by
   exactly that +41. No read was lost or duplicated
   in the banked records; the driver was relaunched
   once and completed.

No pickle. Ledger not touched.

## What remains

- **The hairline (entry 2526).** The extent scan
  adds one fact to that bill: the hairline is not
  only on the front/back faces — it is the side
  face's state everywhere outside the band (Type-I,
  margin −2s at s ≈ 3e-5, D3n dust), i.e. it is a
  property of this host's asymptotic region on
  every face. The face-carrier question stands as
  priced there.
- **The rim (entry 2531).** Untouched by the chain:
  1296's worst reads live there (the longitudinal
  rim edge at the sharp radius, flux02 +9.88,
  D3n −390), and nothing in the census speaks to
  it.
- Everything beyond the side face's addresses at
  β = 1.0: the other angles (χ < 90 — where 1296's
  law prices the flux at sin χ of the side face's),
  the speed sweep, the continuum defence and the
  realisation question.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
