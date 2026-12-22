# Phase 1295 — Memo: THE SADDLE FIX — CLOSING THE LOW-BETA INTERIOR SHELL (stage-0 kill-test, two stages)

**Verdict: K1p POSITIVE** — the saddle shell closes.
Of the three placements priced at β = 0.1363, exactly
one is viable: **placement C, a pair displaced about
every saddle radius** (681 distinct centres). It
passes the full 1,281-probe census at β = 0.1363
(1281/1281, extracted grid 120/120) with comfortable
minima (min margin +0.1803, min D3n +1.614e-3), and
in stage 1 its full sweep on the plan-stated read set
is clean: censuses 1281/1281 at β = 0, 0.25, 0.75
(min margins +0.1798…+0.1803, min D3n
+1.614e-3…+1.625e-3 — essentially β-independent),
grids 120/120 at β = 0.5, 0.9, 1.0, and off-plane
grids 120/120 at θ = π/4 and π/6 (β = 1.0). The
written host under placement C is therefore a
fixed-vector sampled pass across the sweep at
θ = π/2 and off-plane at β = 1.0, at sampled strength
on the test host — with two named gaps on the
verdict's face (below). Placement A (a third group at
each saddle radius) does not close the shell — it
**moves** it one shell outward. Placement B (the
wider pair) destroys the grid outright.

## Entry controls — ALL PASS

- EC-STACK matches 1288's banked record (python
  3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0
  / sympy 1.14.0).
- EC-1293 (REPRODUCTION, same path — p1279_lib
  .placed_host + p1276_lib.read_rot verbatim through
  p1293_lib / p1288_lib, fresh cache tag
  p1295_base_k1): all 3,282 charged comparisons at
  diff 0.0, 0 mismatches (the interior censuses at
  β = 0.1363 / 0.5, the sweep grids at
  β ∈ {0, 0.25, 0.75, 0.9}, the off-plane grids);
  the covered sweep grids at β = 0.1363 / 0.5
  (census rows at the grid radii vs 1293's sweep
  rows) also 0 mismatches. Assertions exact: the
  failing sets reproduced as sets (110 radii at
  β = 0.1363; 85 at β = 0.5; nesting 85 ⊂ 110);
  grid passes 120/120 at all six sweep rungs;
  off-plane 120/120 at both angles.
- Static spec check (no charge): each placement's
  write specs are exactly 1279's pair specs modulo
  centre; centre counts A 480, B 240, C 681 (720
  candidates, 39 exact-float collisions deduped);
  the census set is 1,281 radii, contains all grid
  radii and all 240 saddle radii; 1293's 110 failing
  radii are all saddle radii as the plan defines
  them.

## The placements (stated in the plan before reading)

All on 1288's written host (the u = 0.98
spin-cancelled host plus its 240 pair groups), the
banked narrow HDN group, jets × k = 1 throughout;
the census set is 1288's 1,281 probe radii verbatim
for every placement. The saddle radii are the
failing shell's positions: s±(a) = (a ∓ 1e-4) ∓ 5e-5
— offset 5e-5 outside each group centre, 1.5e-4 from
the aimed point a.

- **A — third group at each saddle radius:** the
  240 base centres plus the 240 saddle centres
  (480 total).
- **B — wider pair:** the pair displacement widened
  from ±1e-4 to ±2e-4 (240 centres, replacing the
  base pairs).
- **C — saddle-aimed pairs:** for each saddle radius
  s, a pair at s ± 1e-4 added to the base tiling
  (681 distinct centres total).

## Stage 0 — the placement screen at β = 0.1363

| placement | grid (extracted) | census | min margin | min D3n | viable |
|---|---|---|---|---|---|
| A (480 centres) | 120/120 | 1171/1281 | −0.00445 | −0.0376 | no |
| B (240 centres) | **0/120** | 1093/1281 | +7.4e-5 (Type-I rows) | −0.0348 | no |
| C (681 centres) | 120/120 | **1281/1281** | **+0.1803** | **+1.614e-3** | **yes** |

**Placement A's anatomy — the shell migrates.** A's
failing set is again 110 probes (109 non-Type-I +
the same single Type-I margin-fail at the wall
centre, r = 24.2056, margin −0.00445, D3n +3.24e-6),
in the same radial range [24.1909, 24.2191] with the
same character (worst im/s 0.9535, min D3n
−0.03765) — but at radii offset ±2e-4 from the
nearest aimed point, one shell OUTSIDE the original
±1.5e-4 shell. A group centred on a saddle cures
that radius and exports the saddle to its own outer
flank: the shell is a property of the outermost
groups' flanks, not of the radii it first appeared
on.

**Placement B's anatomy — the pair's closure is
width-critical.** All 188 failures are non-Type-I,
spanning the whole band (r ∈ [24.17505, 24.23495]),
worst im/s ≈ 1.0; every aimed point itself fails
(120 of the failures sit at offset 0 from an aimed
point), so the extracted grid is 0/120. At ±2e-4 the
aimed point no longer sits where the pair's lifts
close its flux pair. (Every Type-I row under B
passes — 1093 — but Type-I is the minority class
under B.) The wider pair is priced and closed at
the stated displacement.

**Placement C** passes everything at β = 0.1363
with minima far from the floors (margin +0.1803 vs
the base tiling's β = 1.0 interior minimum +0.01944;
D3n +1.614e-3 vs the F floor 1e-8). Winner by the
plan's tie-break (the only viable placement).

## Stage 1 — placement C's full sweep

Censuses (1,281 probes, θ = π/2; grids extracted):

| β | passes | min margin | min D3n |
|---|---|---|---|
| 0 | 1281/1281 | +0.18028 | +1.614e-3 |
| 0.1363 (stage 0) | 1281/1281 | +0.18026 | +1.614e-3 |
| 0.25 | 1281/1281 | +0.18023 | +1.615e-3 |
| 0.75 | 1281/1281 | +0.17984 | +1.625e-3 |

Grids read directly: β = 0.5, 0.9, 1.0 — 120/120
each. Off-plane at β = 1.0: θ = π/4 and θ = π/6 —
120/120 each. Together with the extracted grids,
placement C's grid passes 120/120 at **every** rung
{0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0}. No failing
row anywhere in stage 1; the census minima barely
move in β — the pass is carried by the writes, not
by any β-dependent cancellation.

**Named gaps (stated in the plan before reading):**
the winner's interior censuses at β = 0.5, 0.9, 1.0
were not read. The registration's stage-1 census
set {0, 0.25, 0.75, 0.9} was trimmed to
{0, 0.25, 0.75} (the β = 0.9 grid still read) because
the full registered programme priced at 12,489
refined against the hard cap of 12,000 (entry
2221); the β = 0.9 census is the least dangerous
omission on the record (the base tiling's interior
failure nests monotonically in β — 110 at 0.1363,
85 at 0.5, 0 at 1.0 — and β = 0.9 is bracketed by
the read β = 0.75 census and the β = 1.0 end). The
K1p above is evaluated on the read set as stated;
the three unread winner censuses are the front's
first completion item from this record.

## Verdict basis

K1p fires on the plan-stated read set: placement C
is viable at β = 0.1363 (grid 120/120, interiors
1281/1281) and its stage-1 sweep is clean (all
grids 120/120 at all seven rungs, all read interior
censuses clean, off-plane clean). K2 does not fire:
two of three placements fail, but the bar is
existential over placements. The per-placement map
(A migrates the shell, B breaks the grid, C closes
it) is banked above as the phase's product.

## Spend

{0 audits / 0 screens / 11,568 refined} vs caps
{40 / 120,000 / 12,000} — exactly the plan's
projection (EC-1293 3,282 + stage 0 3,843 + stage 1
4,443). One append-only spend file (this phase's
own, verified before first charge), guard inside
every charge path, never fired.

## Incidents

I-1295-1 (driver bug, repaired, no deciding read
affected): the EC driver's assertion block crashed
on a repr-key format bug (int 0 vs float 0.0 in a
sweep key) AFTER all 3,282 charged EC reads and
both comparison passes had completed with 0
mismatches. The bug was in the assertion code only;
repaired and re-run at zero additional charge (all
reads banked), EC PASS on the re-run. No other
incidents; no read failures in any deciding read
(read_failed = 0 in every census).

## What remains

Banked, not charged here: (i) the winner's unread
interior censuses at β = 0.5, 0.9, 1.0 — the
completion of the fixed-vector sampled record for
placement C (1,281 reads each at the banked
strength); (ii) the realisation question (1288's
remainder (iii)) is posed next from this record —
whether the 681-group written host survives as a
construction (a field realisation in the
realisation line's sense) is now THE question for
this object, since at sampled strength its audit
record is complete but for (i); (iii)
finer-than-probe between-points sampling remains
open at every β (the census is a probe set, not a
continuum statement); (iv) placement A's migration
anatomy prices single-group additions generally —
any future "add a group at the failure" proposal
must answer it; (v) a k > 1 ladder on placement C
was not charged (k = 1 passes with wide minima; the
amplitude question is not the binding one).
Sampled strength on the smooth test host
throughout. BREP and 982's member remain NOT
FTL-legal at every outcome; the Gate-69 refusal is
untouched, and the host here is not BREP.
