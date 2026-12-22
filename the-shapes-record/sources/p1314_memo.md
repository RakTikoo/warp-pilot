# Phase 1314 — Memo: the disc's speed screen

**Verdict: K1p POSITIVE.** All three of the disc's paid
aim configurations pass at every rung of the sweep
{0, 0.1363, 0.25, 0.5, 0.75, 0.9} (β = 1.0 is the
banked control, reproduced by the entry controls at
diff 0.0). The disc's paid points are sweep-stable at
sampled strength. This is an eliminative screen
(entry 2045): three aim points across the sweep, not a
census at any rung.

## Entry controls (all pass, diff 0.0)

- EC-STACK: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1
  / mpmath 1.3.0 / sympy 1.14.0 — exact match.
- EC-1298: 1298's written aim rows at k ∈ {1, 4, 16}
  re-read through 1298's own path — max abs diff 0.0.
- EC-1302: 1302's written aim (strip δ = 0) rows at
  k ∈ {1, 4, 16} through 1302's own path — 0.0.
- EC-1309: 1309's written aim rows at k ∈ {1, 4, 16}
  through 1309's own path — 0.0.

## The reads (as stated in the plan before reading)

The three written aim configurations, each read
through its own formation with only the β argument
changed (the builders are β-independent; β enters
only through `audit_cfg`'s metric assembly): the
side-band +peak aim under 1298's pair at k = 1 and
k = 16; the rim aim under 1302's pair at k = 4; the
face aim under 1309's pair at k = 4 — 24 reads.

## Results, per configuration

Every read is Type-I with im/s = 0.0000 — the flux
pair never reopens at any aim at any rung.

**Face, k = 4** — essentially β-invariant. flux02 =
0.0 exactly at every rung (χ = 0: no flux carrier
exists on a face at any β). min_margin 30.6827 at
β = 0 → 30.6774 at β = 0.9, continuing smoothly to
the banked β = 1 control (+30.676); D3n ≈ 44.4
throughout; SEC binding at every rung.

**Side band, k = 1** — min_margin declines gently
with β: 7.672 (β = 0) → 6.399 (0.9) → banked +6.067
at β = 1. flux02 grows linearly in β (0 → −2.517 at
0.9; banked −2.796 at 1.0) and stays buried — the
diagonal overwhelming does not care about β. D3n
rises with β (2.78 → 3.22; banked 3.234).

**Side band, k = 16** — flat: min_margin
122.747–122.779 across the whole sweep (banked
+122.786 at β = 1); D3n ≈ 710.7–710.8 throughout.

**Rim, k = 4** — min_margin declines with β: 30.999
(β = 0) → 25.568 (0.9) → banked +24.190 at β = 1.
flux02 grows linearly (0 → +8.895 at 0.9; banked
+9.882 at 1.0), the 1/R_ls carrier scaling with the
shift, and stays buried (im/s = 0 at every rung);
D3n rises with β (43.84 → 50.49; banked 50.98).

**The sweep's direction.** At all three aims the
hardest rung is β = 0.9 or the β = 1.0 control
itself: the danger direction is upward in β, and no
1293-class low-β effect appears at any aim. The
sphere's low-β shell was an *interior*
(between-anchor) effect, and this screen reads aims
only — so the screen does not discharge the
census-across-β question; it removes the aim-level
version of it.

## The successor, priced (per the K1p clause)

The disc census-across-β: the three surfaces'
censuses re-run at the six sub-unity rungs. Per-rung
anchors from the banked record: rim strip census
440 refined (1303's actual); face column census 733
refined (1310's actual); side-band census at 1301's
banked cost when it lands (its scoping analogue,
1300, cost 208 refined for a 3-unit strip). The two
banked surfaces price at 1,173 refined per rung,
~7,000 refined for six rungs; with the side band the
three-surface six-rung campaign prices at roughly
8,000–15,000 refined total, chargeable per surface
per rung in tranches under standard caps.

## Spend and incidents

Spend {0 audits / 0 screens / 33 refined} vs caps
{40 / 120,000 / 6,000} — exactly the plan's
projection (ECs 9 + sweep 24). Cap guard inside every
charge path, never fired. One incident, driver-only:
the screen driver's first run raised a KeyError on
its state dict before any charge was made (a stale
initializer key); fixed and re-run, no read repeated
or double-charged, no result affected.

## What remains

The census-across-β question (priced above — the
interior shell is the live risk this screen cannot
see); the disc's other remainders (the second lobe;
the ρ_e = 0.075 and transverse rims; other angles;
the continuum defence; realisation). Phases 1301,
1306 and 1311 were still running at this verdict.
No member standing moved: BREP and 982's member
remain NOT FTL-legal — a sweep-stable aim is not a
legal shape.
