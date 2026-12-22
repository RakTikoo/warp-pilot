# Phase 1298 — can the disc carry anchors? (stage-0 kill-test)

**Verdict: BETWEEN BARS.** The port works at the stated
strength, and the aimed point — a side-band midpoint of
the disc at the +peak surface, the orientation law's
hardest face address (unwritten: flux02 = −2.796235,
s = 2.796, non-Type-I, D3n = −31.27) — **converts to a
full pass at every amplitude in 1279's ladder**,
including the deciding k = 16 (Type-I, min margin
+122.786, D3n +710.7). K2's aim clause therefore does
not fire. But K1p's probe clause does not fire either:
at k = 16, four of six interior probes pass and the two
failures sit **exactly at the anchor groups' centres**
(δ = ±1e-4 from the aim), where the written disc reads
as the unwritten host and fails with it. The product is
the anatomy below. A stage-0 construction test at
sampled strength, at one angle's addresses on a test
host; a conversion here is not a legal shape. BREP and
982's member remain NOT FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1289**: all 19 rows of `p1289_reads.json`
  reproduced through `p1289_lib.audit_box`, max abs
  diff **0.0**.
- **EC-1296**: all 12 angle-table rows reproduced
  through `p1296_lib.audit_cfg` with 1296's exact input
  strings, max abs diff **0.0** (the χ = 90 rows are
  this phase's unwritten aim addresses).
- **EC-1297**: all 6 cone rows reproduced through
  `audit_cfg` with 1297's cone configurations, max abs
  diff **0.0**.

## The port (as stated in p1298_plan.json before running)

The disc host is `p1253_lib.all_carrier_host()` — the
only host the box/disc geometries have ever been read
on. Each of its carriers is wrapped in
`p1277_lib._WrittenCarrier` with the writes from
`p1279_lib.groups_at(k, centres)` — 1279's own
composition code, imported verbatim; the base builder
and the centre list are the only changed parameters. A
lineage write is a function of the carrier's argument
alone (`p980_lib._write_eval_mp`: a quadratic in
x = argument − centre times the C∞ bump on
|x| < width = 0.0002), and the box route consumes
`builder.carrier(name).eval_mp(xi, mp)` — the identical
interface the spherical lineage consumes at r. No write
number was re-typed anywhere in this phase.

- **Static spec check** (no charge): the disc pair's
  specs at k = 1 equal 1279's own pair specs modulo the
  `center` fields; centres seen exactly
  {24.209838592113467, 24.210038592113467} =
  ξ\*_peak ∓ 1e-4 (float formation, 1279's pattern),
  8 writes (the 4-write group × 2 centres).
- **Cross-route identity**: the written builder (pair,
  k = 16) through `_tcov_mp_box` at the spherical
  configuration vs `p1287_lib._tcov_mp_radial`
  ('sph') — max abs Tcov diff **0.0** at both the aim
  ξ and a probe ξ (bar 1e-30).
- **FD on the written configuration**: 1296's
  `tcov_fd` on the explicit plane metric (carriers as
  functions of position, no chain-rule helpers) at the
  aimed point. At the deciding step h = 2e-7: max abs
  diff **2.21e-09** (bar 1e-6). At 1296's step
  h = 2e-6: 2.22e-05 — over the bar, and diagnosed as
  pre-registered in the plan: the ratio of the two
  diffs is 1.0022e4 ≈ 10⁴, the exact h⁴ stencil
  scaling, i.e. the coarse step is resolution-limited
  on the 2e-4-wide bump, not a port error (the
  cross-route identity at 0.0 independently confirms
  the jets).

**The port is validated at the stated strength.**

## The aim — reads (β = 1.0, side face, +peak surface)

The pair is centred at ξ\*_peak ∓ 1e-4, so the aimed
point sits at offset ±1e-4 (one half-width) inside each
group's support — 1279's pair geometry transposed from
r to ξ.

| read | flux02 | im/s | s | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| unwritten aim | −2.796235 | 0.99989 | 2.796 | no | — | −31.27 | no |
| pair k = 1 | −2.79626 | 0 | 11.681 | yes | +6.067 (SEC) | +3.234 | **yes** |
| pair k = 4 | −2.79633 | 0 | 46.773 | yes | +30.441 (SEC) | +44.999 | **yes** |
| pair k = 16 | −2.79660 | 0 | 187.135 | yes | +122.786 (SEC) | +710.717 | **yes** |

**The conversion mechanism is diagonal overwhelming,
not flux cancellation.** flux02 at the aim is
essentially untouched at every k (−2.7963 vs the
unwritten −2.7962 — the orientation law's price is
paid, not negotiated). What the writes add is a large
legal diagonal block on top of the flux-carrying one:
ρ grows 2.80 → 10.80 / 46.57 / 187.08 with k, the block
scale s grows with it, the spectrum goes Type-I
(im/s = 0), and every margin goes positive and grows
(NEC = WEC = DEC = +154.885, SEC = +122.786 at k = 16).
This is the same conversion character as 1279's aim on
the sphere (s = 7.919, margin +5.194 at k = 16),
transposed to an address whose deficit is ~400×
larger — the pair's delivered content scales past it.

**Interior probes at the +peak** (δ from the aim;
unwritten probes all fail, flux02 ≈ −2.794…−2.796,
D3n ≈ −31.2):

| δ | k = 1 | k = 4 | k = 16 |
|---|---|---|---|
| −1.5e-4 | fail (im/s 0.970) | fail (im/s 0.550) | **pass** (+11.889, D3n +9.20) |
| −1e-4 (centre) | fail | fail | fail |
| −5e-5 | **pass** (+3.020, D3n +1.48) | **pass** (+21.917, D3n +24.90) | **pass** (+89.280, D3n +388.26) |
| +5e-5 | **pass** (+3.092, D3n +1.46) | **pass** (+22.121, D3n +23.79) | **pass** (+90.060, D3n +370.44) |
| +1e-4 (centre) | fail | fail | fail |
| +1.5e-4 | fail (im/s 0.971) | fail (im/s 0.552) | **pass** (+12.342, D3n +7.93) |

**The centre anatomy.** The two failing probes at
every k are exactly the group centres. There the
written disc reads as the unwritten host (flux02
−2.79503 / −2.79509, s ≈ 2.795, D3n ≈ −31.25): the
bump delivers almost nothing at its own centre. The
arithmetic is exact from `_write_eval_mp`: at x = 0
the delivered jets are (j0, j1, j2 − 2j0/w²), and the
banked specs satisfy j0 = j2·w²/2 to within 6.2e-5
relative on all three jet-carrying profiles
(da: 1.000046, dm: 1.000056, sigma: 1.000061), so the
delivered second jet at the centre is
−ε·j2 ≈ 0.003–0.004 at k = 1 against j2 ≈ 52–85. The
anchor is an offset device — its content lives at its
interior offsets, not its centre — which is 1279's own
anatomy ("the D-lift lives at its interior offsets,
not its centre") read from the other side: on the
sphere the centres were never themselves read (1279's
probe set steps over them); here they were, and they
are the pair's only uncovered addresses in the probed
set. The ±1.5e-4 probes (one group's outer offset,
outside the other's support) convert only at k = 16.

**The w = 0 control.** The written w = 0 rows are
bit-identical to the unwritten χ = 90 w = 0 row at
every k (max abs diff **0.0** on all compared fields):
the writes, centred ~4.94e-3 away in ξ, do not reach
the mid-surface — as stated in the plan. The w = 0
address itself still fails (it is the unwritten row:
non-Type-I, D3n −1.9e-11); no conversion at w = 0 was
possible under this aim placement, and none is
claimed.

## Bars

- **Port limb**: validated at the stated strength
  (static check pass; cross-route 0.0 ≤ 1e-30; FD
  2.21e-09 ≤ 1e-6 at h = 2e-7).
- **K1p** requires the k = 16 probes all clean: 4/6 —
  the centre probes fail. **Does not fire.**
- **K2** requires the aim to convert at no k: it
  converts at all three. **Does not fire.**
- **BETWEEN BARS**, on the plan's registered clause
  (k = 16 converts the aimed point but an interior
  probe fails), with the peak anatomy above as the
  product.

## Spend and incidents

{0 audits / 600 screens / 75 refined} vs the plan's
projection {0 / 400 / 74} and caps {40 / 120,000 /
6,000}. **Incident**: the port driver's first FD run
crashed on a comparison-helper indexing bug after the
h = 2e-6 FD evaluation had been charged but before it
banked; the fixed rerun re-charged that one point
(200 screens + 1 refined charged twice). No result
affected: the banked h = 2e-6 read is the rerun's, and
both validations stand on the cross-route identity
(0.0) and the deciding FD step. One append-only spend
file, this phase's own, verified before first charge;
the guard sat inside every charge path and never
fired. Records banked as they completed. No pickle.
Ledger not touched.

## What remains

- **The centre addresses.** A disc tiling built from
  this pair leaves a failing point at every group
  centre, unless the tiling covers centres by
  construction (a centre placed at another group's
  offset, a third centred group — the same structural
  question as the tiled sphere's saddle shell, in a
  new guise). Pricing that coverage is a campaign
  question, not charged here.
- The conversion is at **one tangential address** (the
  side-band midpoint) at the +peak surface, sampled
  strength. The −peak surface, the rest of the side
  band, the front/back hairline (which needs its own
  carrier — the face-carrier question, entry 2526),
  the rim (the disc's worst bare reads), the other
  angles, the speed sweep, the continuum defence and
  the realisation question all remain untouched.
- The written configuration's block scale grows with
  k (s = 187 at k = 16): the anchor pays in amplitude.
  Whether a tiled disc's overlapping writes compose
  the way the sphere's did (1283/1288) is unmeasured
  on this host.
- No member standing moved. BREP stands; 982's member
  and BREP remain NOT FTL-legal at every outcome of
  this phase.

Ledger not touched.
