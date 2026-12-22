# Phase 1304 — the rim's divergent end: frame or physics, and the shaped dose (stage-0 kill-test)

**Verdict: BETWEEN BARS — as measured, with both
questions answered in substance.** (A) **The
divergence is in the tensor, not the frame.** The
independent FD route — the Einstein tensor of the
explicit disc SDF metric, which never takes
inv_Rls as an input — reproduces the divergent
carrier at both addresses: flux02 = +75.5519
against the chain route's +75.5519 at δ = −0.0024
(rel. diff 1.9e-7), and +1006.8613 against
+1006.8765 at δ = −0.00255 (rel. diff 1.5e-5, the
h-ladder converging monotonically), with D3n
agreeing to 0.5% at the deepest address. The
frame-artefact hypothesis is dead on the carrier
channel. One clause of the plan's comparison bar
is nevertheless unmet on its letter — the FD
block-scale read at R_ls = 1.14e-5 is corrupted by
a diagonal-channel stencil truncation term
(~h⁴, extrapolating to the chain value) — so
limb A neither confirms on the bar's letter nor
contradicts the carrier, and K1p cannot fire.
(B) **The shaped dose pays all six addresses.**
With k(ξ) = 4·F(ξ)/F_aim (dose proportional to
the measured deficit, calibrated on 1302's
converting aim), every failing address converts
at its pair's midpoint — Type-I, im/s = 0.0000,
margins +119 … +2471, D3n +1.17e3 … +4.97e5, none
hairline — and the control converts too, so no
K2 clause can fire either. The pair's centres
remain holes at every shaped dose (the centre law
survives, ≤ 1.3% flux leak at k ≈ 408). A
stage-0 kill-test at sampled strength, at six
addresses on a test host. Paying the strip's end
is not a legal shape: the faces' hairline, the
second lobe and the other rims stand as priced
or named, and other angles, the speed sweep, the
continuum defence and realisation all remain.
Nothing here uses or seeks negative energy. BREP
and 982's member remain NOT FTL-legal.

## Entry controls (all pass, diff 0.0)

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 /
  scipy 1.18.1 / mpmath 1.3.0 / sympy 1.14.0 —
  exact match.
- **EC-1302** (1303's procedure verbatim): all 44
  of 1302's aim, centre and probe rows reproduced
  through 1302's rim read formation, max abs diff
  **0.0**; and **EC-1300**: all 66 interior rows
  of `p1300_reads.json`, max abs diff **0.0**.
- **EC-1303**: 1303's census rows at the six
  failing addresses and the first passing address
  (δ = −0.0022) reproduced through 1303's chain
  builder and rim formation, max abs diff **0.0**
  on the banked slim-row fields — including the
  divergent rows (flux02 +1007.1496885609786 at
  δ = −0.00255, +75.53067064826152 at −0.0024).
- EC spend {0/0/117}, exactly the stated
  projection.

## Limb A — the independent read

Method (stated in `p1304_plan.json` before
reading): unwritten host; FD point on the
edge_long diagonal at SDF = w(δ) (1302's
construction); metric `metric_fd_rbox` with its
gradient step matched to the stencil step
(p1296_lib's stated convention); extraction =
`audit_cfg`'s extraction verbatim applied to the
FD tensor with the chain route's g and frame
normal, so the routes differ only in the tensor's
provenance. **The comparison bar, stated before
reading:** limb A confirms at an address if the
FD flux02 **and** block scale s at the finest h
each agree with the chain route's unwritten
values within **1% relative**; it contradicts if
the FD flux02 misses the bar with the ladder
converged to the differing value.

**δ = −0.0024 (R_ls = 1.6141e-4) — confirms.**
flux02 rel. diff 7.8e-7 (h = 2e-6) → 1.9e-7
(h = 1e-6); s identical to flux02 (the block is
flux-pure); D3n −2.2907e4 (FD) vs −2.2900e4
(chain), 0.03%. The only FD–chain differences are
in the O(1) diagonal entries (block[0][0] 2.254
vs 2.129 at the finest h) — 0.3% of the carrier,
immaterial to every bar quantity.

**δ = −0.00255 (R_ls = 1.1408e-5) — the carrier
confirms; the s clause does not.**

| h | FD flux02 | rel. diff | FD s | FD D3n |
|---|---|---|---|---|
| 2e-6 | 1005.0305 | 1.8e-3 | 2.5552e6 | −4.0386e6 |
| 1e-6 | 1006.7452 | 1.3e-4 | 1.6862e5 | −4.0478e6 |
| 5e-7 | 1006.8613 | **1.5e-5** | 9741.0 | −4.0487e6 |
| chain | 1006.8765 | — | 1006.8765 | −4.0698e6 |

The flux channel converges monotonically to the
chain value (rel. diffs 1.8e-3 → 1.3e-4 → 1.5e-5)
and D3n agrees to 0.5% — **the divergent carrier
is present in the independent route's tensor at
its full size; it is not an artefact of the edge
frame's coordinates.** The s clause fails at
every h because the FD block's diagonal entries
carry a spurious term (block[0][0] = −2.555e6 →
−1.686e5 → −9704 against the chain's +30.03)
whose excess over the chain value falls 15.2×
then 17.3× per halving — the h⁴ signature of the
5-point stencil (prediction 16×) acting on the
diagonal channel at R_ls = 1.14e-5, where the
stencil span (±2h = ±1e-6 … ±4e-6) is a sizeable
fraction of the level sets' curvature radius. A
C·h⁴ fit to the ladder extrapolates the FD
diagonal to the chain's value as h → 0. The term
does not touch the flux entries (which agree at
every h) and inflates only the FD s and,
through it, the FD im/s (0.103 at the finest h —
an artefact of the inflated denominator, recorded
as such). **Disposition, per the standing pattern
(I-1287-1 / I-1289-1 / 1302's FD note): the bar
is diagnosed, not amended.** On the plan bar's
letter limb A does not confirm (s clause unmet at
−0.00255); on the contradiction clause it does
not contradict (defined on flux02, which meets
the bar at both addresses with a converging
ladder). The substantive finding stands as
measured above: **the 1/R_ls divergence is a
property of this metric's Einstein tensor.**

## Limb B — the shaped dose

**Dose rule (stated in the plan before
running):** k(ξ) = 4 · F(ξ) / F_aim, F(ξ) the
address's deficit (1303's census flux02; the
scan's unwritten flux02 agrees within 0.03%),
F_aim = 9.882526828866778. The rule holds the
delivered-diagonal-to-deficit ratio at 1302's
converting value (46.6238 / 9.8825 = 4.7177;
delivery 11.6560 per unit k at the aim) at every
address, and returns k = 4 at the aim by
construction. Cross-check against 1303's passing
boundary (delivered ratio 3.2648 at the largest
paid deficit): the rule never under-doses
relative to either banked calibration. One pair
per address, placed as in 1302 (the address at
the pair's midpoint).

| δ | R_ls | F | k(ξ) | aim s | margin | D3n | pass |
|---|---|---|---|---|---|---|---|
| −0.0023 | 2.6141e-4 | 48.485 | 19.625 | 228.14 | +119.20 | +1.174e3 | **yes** |
| −0.00235 | 2.1141e-4 | 58.835 | 23.814 | 276.82 | +144.74 | +1.725e3 | **yes** |
| −0.0024 | 1.6141e-4 | 75.531 | 30.571 | 355.33 | +185.82 | +2.838e3 | **yes** |
| −0.00245 | 1.1141e-4 | 107.348 | 43.450 | 504.95 | +264.24 | +5.720e3 | **yes** |
| −0.0025 | 6.1408e-5 | 190.803 | 77.228 | 897.39 | +469.57 | +1.802e4 | **yes** |
| −0.00255 | 1.1408e-5 | 1007.150 | 407.649 | 4735.92 | +2471.43 | +4.972e5 | **yes** |
| −0.0022 (control) | 3.6141e-4 | 36.430 | 14.745 | 171.45 | +89.51 | +6.649e2 | **yes** |

All seven aims are Type-I with im/s = 0.0000 —
the flux pair buried under the delivered
diagonal, 1298's mechanism at a shaped dose. The
delivered ratio s/F reads ≈ 4.70 at every
address (the rule's 4.7177, as read). **The dose
law, banked:** dose ∝ deficit; against R_ls the
dose runs k·R_ls = 5.33e-3 … 4.65e-3 across the
strip's end (the slow drift is the deficit's
additive band-scale part on top of the 1/R_ls
carrier). The written scale at the deepest
readable address is s = 4735.92 — the anchor pays
in amplitude, as everywhere on this line, and
the bill grows without bound as R_ls → 0: the
shaped dose follows the divergence address by
address, but no finite tiling covers the
singular point itself, which is not a surface
address (1303).

**The centres at the shaped dose.** All 12
readable centre reads fail (non-Type-I) reading
as the unwritten host at the same address:
written flux02 within 0.03% … 1.24% of unwritten
(the largest leak at the largest dose — the
k = 407.649 pair's C+ centre: 105.989 vs 107.320
unwritten, D3n −4.510e4 vs −4.622e4), the same
failing character everywhere. **The centre law
survives the shaped dose**: even at k ≈ 408 the
pair delivers ~nothing at its own centres, so a
shaped-dose tiling of the strip's end would
still need the two-dose cover, with per-address
doses. The C− centres of the two deepest pairs
(δ = −0.0026, −0.00265) lie past the singular
boundary (R_ls < 0) and were recorded as
not-a-configuration, not read (1303's
precedent).

## Bars

- **K1p** requires limb A to confirm within the
  stated bar **and** the shaped dose to convert
  all six. The dose clause is met in full; the
  limb-A clause is met on flux02 at both
  addresses but not on the s clause at
  δ = −0.00255. **Does not fire on its letter.**
- **K2** requires limb A to confirm **and** the
  shaped dose to fail at any of the six. The dose
  fails nowhere. **Does not fire.**
- **The frame-finding verdict** requires limb A
  to contradict the carrier. It does the opposite
  on the carrier channel. **Does not fire.**
- **Between bars**, as measured — with the two
  substantive findings on the record: the
  divergence is in the tensor (independently
  read), and the strip's end is payable address
  by address under the banked dose law. The
  anatomy-indicated successor — a shaped-dose
  two-dose chain census over the strip's
  divergent end, at per-address doses under the
  two-dose cover the centre law still requires —
  is named here as scoped from this record; it
  is not charged by this phase.

## Spend and incidents

{0 audits / 1000 screens / 153 refined} vs caps
{40 / 120,000 / 6,000} — **exactly the plan's
projection** (EC 117; limb A 5 FD points ×
(200 screens + 1 refined); limb B 31). One
append-only spend file, this phase's own,
verified before first charge; the guard sat
inside every charge path and never fired.
Records banked as they completed. No pickle.
**Incidents: none.** (1302's deviation — the FD
metric's gradient step held fixed across its
h-ladder — was not repeated: this limb matched
the metric's h_str to each stencil step, per
p1296_lib's stated convention; recorded in the
plan.) Ledger not touched.

## What remains

- The strip's divergent end is payable per
  address under the dose law, but it is not yet
  **paid as a tiling**: the shaped-dose two-dose
  chain census over δ = −0.0023 … −0.00255 (the
  successor scoped above) is uncharged, and the
  singular point R_ls = 0 itself is not a surface
  address and no dose covers it.
- The FD route's diagonal channel has an
  instrument limit at R_ls ≲ 1e-5 (stencil
  truncation ∝ h⁴ at practical h) — banked here;
  the flux channel reads clean to R_ls = 1.14e-5.
- The rim line's **second lobe** (δ ≥ +0.00785)
  stands unpaid on this line beyond its first
  address; the ρ_e = 0.075 rim and the
  transverse rim stand priced by 1296,
  unanchored.
- Everything the rim does not touch: the
  front/back hairline (entry 2526 — the disc's
  last unpaid bill among the censused surfaces),
  the rest of the disc, other angles, the speed
  sweep, the continuum defence and the
  realisation question.
- No member standing moved. BREP stands; 982's
  member and BREP remain NOT FTL-legal at every
  outcome of this phase.

Ledger not touched.
