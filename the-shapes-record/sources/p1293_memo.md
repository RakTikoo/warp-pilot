# Phase 1293 — Memo: THE TILED HOST ACROSS THE SPEED SWEEP AND OFF THE PLANE (stage-0 kill-test)

**Verdict: K2 FAIL** — on one limb only. The written
host (1288's tiling, k = 1) passes the full 120-point
grid at **every** sweep rung — β = 0, 0.1363, 0.25, 0.5,
0.75, 0.9, and β = 1.0 by the EC-1288 reproduction —
and passes off-plane at β = 1.0 (θ = π/4 and θ = π/6,
120/120 each). It fails the probe-interior censuses at
the two low/mid rungs where they were charged: at
β = 0.1363, 110 of 1,281 probe radii fail; at β = 0.5,
85 fail. The failure's character is banked below: an
interior flux-pair return at low β, localised to the
innermost probe shell in the central band. The tiling
is therefore **not** a β = 1 cancellation phenomenon
on its grid — it passes at β = 0 there — but its
between-points closure is β-dependent, and as a
fixed-vector object it is priced accordingly: grid-clean
at all speeds, interior-dirty at low speed, at sampled
strength, on the test host.

## Entry controls — ALL PASS

- EC-STACK matches 1288's banked record (python 3.12.3 /
  numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0 /
  sympy 1.14.0).
- EC-1288 (REPRODUCTION, same path — p1279_lib.placed_host
  + p1276_lib.read_rot verbatim through p1288_lib, fresh
  cache tag `p1293_tiling_k1`): all 1,401 of 1288's k = 1
  composition rows (120 grid + 1,281 interior) reproduced
  at diff 0.0, 0 mismatches; assertions exact — grid
  passes 120/120, interior passes 1281/1281, grid median
  min_margin 0.3147916011233978 == banked. All 473 of
  1288's k = 1 alone-control rows reproduced at diff
  0.0, 0 mismatches.

## The object and the reads

1288's written host verbatim: the u = 0.98
spin-cancelled host plus the 240 pair-placement groups
at k = 1, ε = 0.04. Reads (all full audits, dps 50):
the β sweep {0, 0.1363, 0.25, 0.5, 0.75, 0.9} on the
120-point grid at θ = π/2; the 1,281-radius probe
census at β = 0.1363 and β = 0.5 (the registration's
stated subset); the k = 4 control at β = 1.0 (grid);
off-plane grids at β = 1.0, θ = π/4 and θ = π/6.

## Per-rung reads

Grid, θ = π/2, k = 1 — **120/120 passes at every rung**:

| β | Type-I | passes | min min_margin | min D3n |
|---|---|---|---|---|
| 0 | 120 | 120/120 | +0.2352 | 3.976e-3 |
| 0.1363 | 120 | 120/120 | +0.2547 | 3.977e-3 |
| 0.25 | 120 | 120/120 | +0.2677 | 3.980e-3 |
| 0.5 | 120 | 120/120 | +0.2870 | 3.990e-3 |
| 0.75 | 120 | 120/120 | +0.2900 | 4.007e-3 |
| 0.9 | 120 | 120/120 | +0.2897 | 3.974e-3 |
| 1.0 (EC) | 120 | 120/120 | +0.2895 | 3.852e-3 |

No failing class at any grid rung; no read failures.
The grid minima are comfortable everywhere and barely
move with β — the writes, not the host's β = 1 spin
cancellation, carry the grid pass (contrast 1276's
unwritten-host control: 0/120 Type-I at β = 0.1363).

Off-plane, β = 1.0, k = 1 — **120/120 at both angles**:
θ = π/4 (min margin +0.2901, min D3n 4.003e-3) and
θ = π/6 (min margin +0.2870, min D3n 3.989e-3). No
off-plane flux return at either angle.

k = 4 control, β = 1.0: 120/120 passes (min margin
+1.158, min D3n 6.460e-2), and 0 field mismatches
against 1288's banked k = 4 grid rows.

Probe interiors, θ = π/2, k = 1 — **the failing limb**:

| β | Type-I | passes | failing census |
|---|---|---|---|
| 1.0 (EC) | 1281 | 1281/1281 | — (min margin +0.01944, min D3n 5.17e-7) |
| 0.5 | 1197 | 1196/1281 | 84 non-Type-I + 1 Type-I margin-fail |
| 0.1363 | 1172 | 1171/1281 | 109 non-Type-I + 1 Type-I margin-fail |

## The failure's anatomy (banked)

- **Where:** every failing probe at both rungs sits at
  offset exactly ±5e-5 from its nearest group centre —
  the innermost probe shell, the saddle radii flanking
  each aimed point between its pair's two groups. No
  probe at the ±1e-4 or ±1.5e-4 shells fails at either
  rung. Radially the failures occupy the central band
  only: r ∈ [24.1909, 24.2191] at β = 0.1363,
  r ∈ [24.1934, 24.2166] at β = 0.5.
- **What:** the flux pair reopens between the points
  (non-Type-I, worst im/s 0.954 at β = 0.1363 and 0.862
  at β = 0.5 — partially reopened, against the
  unwritten host's ~0.9997; min D3n −0.0376 / −0.0134
  on the non-Type-I rows). At the aimed points
  themselves the pair stays closed at all β (the grid
  is clean), so the writes' closure is β-robust at
  their centres and β-dependent in the saddle between
  a pair's groups, where the two lifts overlap least
  and the host's own β-dependent pair shows through.
- **The single Type-I failure per rung** is
  margin-only and D-healthy: at β = 0.1363,
  r = 24.2056, margin −4.477e-3, D3n +3.19e-6; at
  β = 0.5, r = 24.2039, margin −8.238e-4,
  D3n +4.67e-6 — both at the wall centre.
- **Monotone in β:** the β = 0.5 failing set is a
  strict subset of the β = 0.1363 set (85 ⊂ 110), and
  β = 1.0 is clean — the interior failure shrinks
  monotonically toward the β = 1 state.

## Verdict basis

K1p does not fire (the interior subsets at β = 0.1363
and β = 0.5 are not clean). K2 fires on the interior
limb, with the character banked above — **not** the
β = 1 cancellation signature the registration named
first (the grid passes at β = 0), and not an off-plane
flux return (π/4 and π/6 are clean); it is a named
other: a low-β interior flux-pair return at the pair
saddles. Per the registration, the tiling is priced as
a β = 1-clean / low-β-interior-dirty object at sampled
strength, and the front's next question is designed
from the failure's address — the ±5e-5 saddle shell at
low β — not from the grid.

## Spend

{0 audits / 0 screens / 5,516 refined} vs caps
{40 / 120,000 / 12,000} — exactly the plan's projection
(EC-1288 1,874 + sweep grid 720 + interior subsets
2,562 + k = 4 control 120 + off-plane 240). One
append-only spend file (this phase's own, verified
before first charge), guard inside every charge path,
never fired. No incidents. (One read of the rows file
by the coordinator raced a mid-write dump during the
run and returned a JSON parse error; no charged read
was affected and the completed file parses cleanly —
noted here, not an incident on any deciding read.)

## What remains

Banked, not charged here: (i) the saddle shell at low
β — whether a placement change (a third, centred group;
a wider pair; a saddle-aimed placement) closes the
±5e-5 shell at β = 0.1363 without breaking the grid is
the front's next question, designed from this record;
(ii) interior censuses at the remaining rungs
(β = 0, 0.25, 0.75, 0.9) were not charged — the grid is
clean there, the interiors unpriced; (iii) 1288's
remainder (iii), the realisation question for the
240-group written host, is NOT posed next from this
record in its β = 1 form — the object it would realise
is now known to be interior-dirty at low β; (iv) the
between-points state at finer-than-probe sampling
remains open at every β, β = 1.0 included (1288's
remainder (i) stands). 1288's K1p stands as banked —
it was a β = 1.0, θ = π/2 verdict and this phase does
not re-grade it. BREP and 982's member remain NOT
FTL-legal at every outcome; the Gate-69 refusal is
untouched, and the host here is not BREP.
