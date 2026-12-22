# Phase 1282 — Memo: spin on the box — the pair-closer against the collapsed residual

**Verdict: K2 FAIL.** Spin closes the box's residual pair
completely, at every rung — and lifts the D leg past its
floor at the higher rungs — but every Type-I mid-ramp point
fails the DEC margin by a deficit the spin carrier does not
touch at all: min_margin ≈ −0.1845, constant to ~5×10⁻⁴
across all 24 points and all four nonzero rungs, while the
block's scale grows around it. At ε = +0.04 the scale meets
the deficit and the read is exactly min_margin ≈ −s
(margin/s = −1.0011 at all 24 points) — the fingerprint
pattern named in the K2 bar. No rung produces a single
mid-ramp point with margins ≥ 0, so K1p never fires and its
D-only-failing sub-case never arises. The box+spin
composition closes; the box's mid-ramp is priced as a
closed pair, a liftable D leg, and one fixed DEC deficit.

Registration: `p1282_registration.md` (ledger entry 2501).
Plan (pose, ECs, charge table, bars, best-rung rule — all
stated before reading): `p1282_plan.json`.

## 1. Entry controls — ALL PASS at diff 0.0

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0 — match.
- **EC-BOX** (60 refined): 1280's box host at ε = 0 through
  1280's own route (`p1280_lib.read_point`) reproduces
  1280's banked β = 1.0 rows at the 30 deciding points —
  0 mismatches on every banked field.
- **EC-ROT(a)** (30 refined): the box host through
  `_tcov_mp_rot` at ε = 0 reproduces the same banked rows
  at diff 0.0 — the rotating route is validated on this
  host; these rows double as the ε = 0 deciding rows.
- **EC-ROT(b)** (120 refined): 1267's rotating host at
  ε = +0.04, β = 1.0 over the full 120-point grid
  reproduces 1267's banked rows at diff 0.0 (the EC-CANCEL
  form of 1268).

## 2. The pose (as stated in the plan before reading)

1280's box host verbatim (wrapped `'p1282_rot'`, zero
perturbation) plus 1267's frame-drag carrier through
`p1144_lib._tcov_mp_rot`. The assembly reads S from the
host's own `_S` carrier, so Ω(r) = ε·S_box(r) — the box
profile's own shift. ε ∈ {0, +0.01, +0.02, +0.04, +0.08};
reads at the 24 mid-ramp + 6 corner points of 1280's zone
census, θ = π/2, β = 1.0, dps 50, one assembly evaluation
per point (`p1267_lib.read_rot`).

## 3. The reads — the three legs separated

### Mid-ramp (24 points)

| ε | Type-I | margins ≥ 0 | im/s med | s med | D3n ≥ F | min_margin (Type-I) | margin/s | binding |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | — | 0.0220 | 0.0462 | 0/24 | — | — | — |
| +0.01 | 24 | 0 | 0.0000 | 0.1050 | 2/24 | −0.1843…−0.1847 | −1.757…−1.761 | DEC 24/24 |
| +0.02 | 24 | 0 | 0.0000 | 0.1477 | 4/24 | −0.1842…−0.1848 | −1.249…−1.250 | DEC 24/24 |
| +0.04 | 24 | 0 | 0.0000 | 0.1844 | 21/24 | −0.1843…−0.1848 | −1.0011 (all) | DEC 24/24 |
| +0.08 | 21 | 0 | 0.0000 | 0.0631 | 20/21 | −0.1887…−0.1942 | −2.989…−3.082 | DEC 21/21 |

Full passes: 0 at every rung. D-only-failing points
(margins ≥ 0 with D3n < F): 0 at every rung — the K1p
positive-signal configuration never occurs.

Three measured facts:

1. **The pair closes, completely, at the smallest rung.**
   im_over_scale median 0.0220 → 0.0000 at every nonzero ε
   (the residual flux is gone, not reduced); Type-I 0/24 →
   24/24 at ε ∈ {0.01, 0.02, 0.04}. At ε = 0.08 the pair
   begins to reopen at the edges (21/24).
2. **The scale does not collapse — it grows.** Against
   1267's price on the tanh host (band-median s 0.465 →
   0.026), here s median rises 0.0462 → 0.105 / 0.148 /
   0.184 across ε = 0.01/0.02/0.04, falling back to 0.063
   at 0.08. The D leg grows with it: D3n ≥ F at 2 → 4 →
   21 of 24 Type-I points (20/21 at 0.08); at ε = +0.04
   the D dust that failed every mid-ramp point at ε = 0
   (−9.04e-9…−7.42e-12) is lifted past F at all but three
   points (D3n range 6.24e-9…6.13e-8).
3. **The margin deficit is ε-independent.** min_margin
   sits at −0.1842…−0.1848 at every Type-I point at
   ε ∈ {0.01, 0.02, 0.04} (spread ~5×10⁻⁴ across 72
   points), DEC-bound at every one; at ε = 0.08 it worsens
   slightly (−0.1887…−0.1942). The spin carrier
   contributes nothing to the binding leg. The margin/s
   ratios (−1.76, −1.25, −1.00, −3.02) are the same fixed
   deficit read against a moving scale; at ε = +0.04,
   where s ≈ 0.1844 ≈ |min_margin|, the pattern is
   exactly min_margin ≈ −s at all 24 points.

### Corners (6 points)

Spin leaves the corners essentially untouched except at
ε = +0.04. At ε ∈ {0, 0.01, 0.02, 0.08}: 0/6 Type-I,
im_over_scale 0.997–1.000 (pure flux, as at 1280), s
medians 8.7–16.8. At ε = +0.04: the **inner corner goes
3/3 Type-I with D3n ≥ F at all three** (D3n 0.010–0.054,
im/s 0.0000, s median 1.382) but margins −1.656…−3.867,
SEC-bound, margin/s −1.410…−1.626 — the fingerprint band
itself; the outer corner's scale collapses (s median
16.82 → 0.534) while staying non-Type-I (im/s 0.9993).
The corners remain the wall's worst region in margin
terms at every rung.

### Plateau guard (best rung ε = +0.01, by the stated rule)

90/90 Type-I, 90/90 margins ≥ 0, D3n ≥ F at 0/90
(D3n max 3.73e-12), passes 0, s median 5.74e-6 — the
plateau state is unchanged in character from ε = 0
(Type-I, margins positive, failing only on the standing
carrier-set D dust). Spin neither gains nor damages the
plateaux; nothing was traded away there.

## 4. Verdict basis

- **K1p does not fire.** At no ε do ≥ 6 (or any) of the
  24 mid-ramp points stand Type-I with all margins ≥ 0;
  the count is 0 at every rung. The D-only-failing
  sub-case — the configuration that would have made the
  anchor composition the named successor — occurs at
  0 points at every rung.
- **K2 fires.** At ε = 0 the mid-ramp stays non-Type-I;
  at every nonzero ε it turns Type-I only with margins
  negative at every point, in the fingerprint pattern —
  exactly min_margin ≈ −s at the central rung
  (ε = +0.04, margin/s = −1.0011 at all 24 points), and
  the same fixed deficit at ratios −1.76 / −1.25 / −3.02
  at the other rungs. The scale-collapse limb is not the
  operative one (the scale grows); the closure is the
  margin limb. Per the registration, the box's mid-ramp
  is priced as pair-residual plus dust — refined by this
  phase's reads to: pair closable, D liftable, and one
  ε-independent DEC deficit of ≈ 0.1845 that neither
  mechanism reaches. The box+spin composition closes.

## 5. Spend

{0 audits / 0 screens / 420 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's projection
(EC-BOX 60 + EC-ROT(a) 30 + EC-ROT(b) 120 + deciding
reads 120 + plateau guard 90). One append-only spend
file (`p1282_spend.jsonl`, this phase's own, verified
before first charge); the cap guard read the cumulative
file inside `charge()` before every tranche; never
fired.

## 6. Incidents

- **I-1282-1**: the first EC launch failed at import
  (`p993_lib` not yet on `sys.path` inside
  `neutralise_lineage_spend`) before any charge or read;
  repaired by importing `p1280_lib` first in that helper.
  0 charged; no deciding read affected.

## 7. What remains

- The mid-ramp's binding object is now a single named
  number: a DEC deficit of ≈ 0.1845, constant across the
  whole mid-ramp, on a block whose pair spin closes and
  whose D leg spin lifts past F at ε = +0.04. Nothing in
  this phase priced changing the box host's diagonal /
  value content (1253's `_a`/`_m` Taylor modes, carried
  verbatim) at this address — a successor would have to
  address the DEC leg directly there. Not charged here.
- The inner corner at ε = +0.04 (3/3 Type-I, D-healthy,
  SEC margins −1.66…−3.87) is banked as a fact; the
  corners otherwise stand as 1280 left them — pure flux,
  the grid's worst points.
- 1280's BETWEEN BARS and its correction to the
  fingerprint theory stand untouched. 1271's pass remains
  a screen; nothing here is a construction. BREP and
  982's member remain NOT FTL-legal.
