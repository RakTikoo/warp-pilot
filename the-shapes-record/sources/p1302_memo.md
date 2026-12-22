# Phase 1302 — anchors at the rim: is the disc's worst surface payable by the anchor mechanism? (stage-0 kill-test)

**Verdict: BETWEEN BARS.** The rim point does **not**
convert at k = 1 — K1p's clause fails — but it converts
**cleanly at k = 4 and k = 16**, by exactly 1298's
mechanism, so K2's clauses do not fire either. The
texture is unambiguous: at every k the flux at the aim,
1/R_ls carrier included, is **untouched to the fourth
decimal** (flux02 = +9.882527 unwritten → +9.882477 /
+9.882329 / +9.881736 at k = 1 / 4 / 16) while one
diagonal leg of the block grows past it (diag leg-0:
+0.150 → −11.54 → −46.62 → −186.94; s tracks it
exactly). The 1/R_ls carrier is neither cancelled nor
amplified by the writes — it is **buried**, the same
diagonal overwhelming that paid the side band, at a
higher dose: the rim's bill (~3.5× the side band's
peak) is paid at k = 4-class amplitude (written
s = 46.6 at the aim, 4.7× the unwritten bill) where
the side band converted at k = 1. The pair's centres
fail at **every** k reading as the unwritten host —
1299's centre law holds at the rim exactly — and the
conversion footprint at k = 4 is the aim ± 5e-5. A
stage-0 kill-test at sampled strength, at one rim
address on a test host. A payable rim is not a legal
shape: the faces' hairline, the rest of the rim,
other angles, the speed sweep, the continuum defence
and realisation all remain. Nothing here uses or
seeks negative energy. BREP and 982's member remain
NOT FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy
  1.18.1 / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- **EC-1296**: all 8 rim-edge rows of
  `p1296_pose_b.json` (edge_long/edge_tran ×
  ρ_e ∈ {0.0075, 0.075} × u = ±peak) reproduced
  through `p1296_lib.audit_cfg` on the unwritten
  host with 1296 pose B's formations verbatim, max
  abs diff **0.0** — including the named worst read
  (edge_long, ρ_e = 0.0075, −peak: flux02
  +9.882526828866778, D3n −390.2600835640787).
- **EC-1300**: all 66 interior rows of
  `p1300_reads.json` (3 surfaces × k ∈ {1, 16} × 11
  deltas) reproduced through `p1296_lib.audit_cfg`
  with `p1300_lib` chain builders, max abs diff
  **0.0**.

## The placement (stated in p1302_plan.json before reading)

The target is 1296's worst read: the disc's
longitudinal rim edge at ρ_e = 0.0075, −peak
(ξ_aim = 24.200061407886533, R_ls = ρ_e + w =
0.002561407886533, inv_Rls = 390.41), read through
1296's edge_long configuration (n = (0, √2/2, √2/2),
Q = diag(0,1,1), β = 1.0). The adaptation is the
read configuration only: the composition route is
1299's verbatim (`written_host` — 1279's
`groups_at` through 1277's `_WrittenCarrier`/`_Host`
onto 1253's all-carrier host; the writes are
ξ-bumps and know nothing about the edge), with the
pair centred on the rim point's ξ — R_C =
float(ξ_aim), centres C∓ = R_C ∓/± 1e-4, so the rim
point sits at the pair's midpoint, the converting
offset of 1298/1299. inv_Rls is formed per read
address as 1/(ρ_e + (ξ − R_REF)) in mp string
arithmetic. The static spec check passes (specs
equal 1279's group modulo centres; centres seen
with multiplicity exactly as stated; 8 writes).

## The aim

| k | flux02 | im/s | s | Type-I | min margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| unwritten | +9.8825 | 1.0000 | 9.8825 | no | — | −390.26 | no |
| 1 | +9.8825 | 0.7831 | 11.5433 | no | — | −252.37 | no |
| 4 | +9.8823 | 0.0000 | 46.6238 | **yes** | **+24.190** | **+50.98** | **yes** |
| 16 | +9.8817 | 0.0000 | 186.9388 | **yes** | **+120.210** | **+723.84** | **yes** |

At k = 1 the pair's delivery is real but calibrated
to the side band's scale: the block's scale grows
only 9.88 → 11.54, im/s improves 1.000 → 0.783 and
D3n −390 → −252, and the pair does not close. At
k = 4 the delivered diagonal reaches 4.7× the bill
and the point converts with margin +24.19 (not
hairline); at k = 16, +120.21. The cure ratio at the
aim grows 0.0243 (unwritten) → 0.465 → 1.933 → 7.805
with k.

## The probes

**Across-strip** (δ rel. ξ_aim; the unwritten strip
fails at every address, flux02 +9.57…+10.24, D3n
−366…−419 — the rim's deficit is strip-wide, not a
point spike):

| δ | unwritten | k = 1 | k = 4 | k = 16 |
|---|---|---|---|---|
| −2e-4 | fail (−419) | fail | fail | **pass** (+56.20 / +195.5) |
| −1.5e-4 | fail (−412) | fail | fail | fail (−32.5) |
| −1e-4 (centre C−) | fail (−404) | fail (−404) | fail (−404) | fail (−404) |
| −5e-5 | fail (−397) | fail | **pass** (+11.98 / +24.4) | **pass** (+83.86 / +398.5) |
| 0 (aim) | fail (−390) | fail | **pass** (+24.19 / +51.0) | **pass** (+120.21 / +723.8) |
| +5e-5 | fail (−384) | fail | **pass** (+14.31 / +26.1) | **pass** (+89.54 / +382.8) |
| +1e-4 (centre C+) | fail (−378) | fail (−378) | fail (−378) | fail (−377) |
| +1.5e-4 | fail (−372) | fail | fail | fail (−20.5) |
| +2e-4 | fail (−366) | fail | fail (−0.38) | **pass** (+59.07 / +180.0) |

(D3n in parentheses where the margin is not shown.)
Three priced facts: (1) **the centres are holes at
the rim exactly as on the side band** — at every k
they read as the unwritten host to ~0.1 in D3n
(im/s ≈ 0.99995), so a rim tiling needs the same
two-dose cover as 1299/1300, here at k = 4-class
amplitude; (2) the k = 4 conversion footprint is
exactly the aim ± 5e-5 — the pair's converting
interior; (3) at k = 16 the footprint widens
non-monotonically (±2e-4 convert through the
delivery's tails while ±1.5e-4, on the delivered
jet's shoulder, still fail) — the footprint is set
by the bump profile's shape, not by distance alone.
**No destructive interference anywhere**: no probe
passes unwritten (the whole strip fails), so no
written read breaks a passing address, at any k.

**Around-bend probes** (φ = 30°, 60°, n rotated
within the bend plane at the aim ξ): these return
the aim read **digit-for-digit at every k**,
unwritten included. Rotation of n within the y–z
bend plane is an exact symmetry of this
configuration (the motion is along x, the carriers
are ξ-only), so the around-bend direction prices
nothing new — reported as measured; the priced
neighbourhood of the rim point is the across-strip.

## The texture — what happens to the 1/R_ls carrier

It does not move. flux02 at the aim changes by
−5.0e-05 (k = 1), −2.0e-04 (k = 4), −7.9e-04
(k = 16) against its unwritten +9.882527, while the
block's leg-0 diagonal — the leg the writes feed —
grows from +0.150 to −11.54 / −46.62 / −186.94 and
the block scale s tracks it to the digit. The
conversion is 1298's diagonal overwhelming in its
purest form yet: the flux pair, superposed 1/R_ls
carrier and all, is left in place and the spectrum
is buried under a legal diagonal until the pair no
longer binds. The rim needs no new mechanism and
no cancellation — it needs a bigger dose of the
same one, and the dose–response is smooth in k
(cure ratio 0.465 → 1.93 → 7.80).

## Incident — the FD validation bar, diagnosed not amended

The registered FD validation point (written host
k = 1 at the aim, disc SDF, h = 2e-6) returned max
abs diff **9.288e-06 against the 1e-6 bar — the bar
FAILED on its letter and was not amended.** The
diagnosis, charged on the record (4 extra FD
points, +800 screens / +4 refined beyond the plan's
projection): (i) the same point on the **unwritten**
host gives 9.250e-06 — the offset is not an artefact
of the writes; (ii) an h-ladder on the written host
(h = 1e-6, 5e-7) gives 9.274e-06 / 9.273e-06 —
**h-independent**, so it is not FD truncation (the
stencil's error is O(h⁴) and would fall ~16× per
halving); (iii) the full diff matrix (unwritten)
puts the offset in Tcov[1,1] (9.250e-06), then
Tcov[0,0] (4.58e-06), everything else ≤ 2.0e-07.
Disposition: a constant ~9.3e-06 absolute offset
between the chain route and the FD route at this
sharp-edge configuration (R_ls = 0.00256 — 30×
sharper than the ρ_e = 0.075, w = 0 edge 1296
FD-validated at 1.3e-11), i.e. ~1e-6 relative to
every deciding scale at this address (flux02 9.88;
converting margins +12…+120; the closest failing
read misses by 0.38 in D3n). No read in this phase
can change verdict across it. The chain route's
rim reads — the route 1296's rim prices were banked
on, reproduced at diff 0.0 by EC-1296 — stand as
the deciding reads, and the offset is banked here
as a named instrument note for sharp-edge
configurations.

## Bars

- **K1p** requires conversion at k = 1: the aim
  fails at k = 1 (non-Type-I, D3n −252). **Does
  not fire.**
- **K2** requires no conversion at any k, or
  conversion only at a probe-breaking scale: the
  aim converts at k = 4 and k = 16 with zero
  destructive interference and both immediate
  offsets passing at both converting k. **Does
  not fire.**
- **Between bars**, as measured: the rim is
  payable by the anchor mechanism at k = 4-class
  amplitude, with the centre law and the
  ±5e-5 footprint priced. The anatomy-indicated
  successor — a rim census-under-writes by a
  two-dose chain at k = 4 (1299/1300's tiling form
  at the dose this address charges) — is named
  here as scoped from this record; it is not
  charged by this phase.

## Spend and incidents

{0 audits / 1,000 screens / 123 refined} vs caps
{40 / 120,000 / 6,000} and the plan's projection
{0 / 200 / 119}: the overage is exactly the FD
diagnosis (4 points × (200 screens + 1 refined)),
disclosed above. ECs 74 refined; unwritten strip +
bend 11; FD registered point 200 screens + 1
refined; written reads 33. One append-only spend
file, this phase's own, verified before first
charge; the guard sat inside every charge path and
never fired. Records banked as they completed. No
pickle. Ledger not touched. The one incident is
the FD bar above, diagnosed in the open.

## What remains

- The **rim census-under-writes** (two-dose chain
  at k = 4-class amplitude around the rim, the
  total written scale priced) — named, not charged
  here.
- The rim at the other edge radius (ρ_e = 0.075:
  the carrier adds, no catastrophe — 1296) and the
  transverse rim (already law-abiding, 1296) are
  priced but unanchored.
- Everything the rim does not touch: the front/back
  hairline (the face-carrier question, entry 2526),
  the rest of the disc's addresses beyond this
  strip, other angles, the speed sweep, the
  continuum defence and the realisation question.
- The written scale grows with the bill (s = 46.6
  at the converting k = 4, 186.9 at k = 16) — the
  anchor pays in amplitude, and a rim census would
  have to price the whole rim's bill.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
