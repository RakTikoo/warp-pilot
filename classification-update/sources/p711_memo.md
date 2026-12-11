# Phase 711 — THE BAD-BAND READ

**Verdict: (2) NO BAD BAND** — elected on the form's
defining substance under J-711-1 (flagged below): there is
no band of poisonous multiplier *values*. The defect is a
property of transitions themselves. Read 1's map: a
constant multiplier held across the span is Type-I-clean
at every radius where the value is held, at every value
in [0, 2]; every failure in the shoulder's value range
sits at the profile's transition radii. Read 2's probe: a
single jump between two good values fails at the jump
radius itself — 26 of 26 directions, both spacings, all
six profiles — with the no-jump radii in the same
profiles clean. The consequence of the charge's form (1),
second branch, therefore attaches on the evidence: **no
multiplier-transition shoulder carries in this family at
this pose** (reopening conditions in the successor
statement).

The three goals on this phase's face: (1) a working FTL
drive, (2) a functional wormhole, (3) the best subluminal
record. This phase serves goal (1)'s existence layer: it
decides whether the shoulder family's lineage-gate defect
(707 F3, 709 F3) is a property of the multiplier values
its transitions traverse — in which case a band-jumping
shoulder is a candidate — or of the transitions
themselves. It is the transitions. Goals (2) and (3) are
untouched: the wormhole leg stands where 620/644 left it,
and the subluminal record (0.194921875c, banked) is
unchanged. The shoulder's β = 1 flank win itself stands
(706/707/709): what closes here is the multiplier-
transition *form* of the shoulder at the slow-speed gate,
not the win.

DESK: NO DATA CONTACT.

Registration: `phase711/work/p711_registration.md`, filed
before any deciding read. All arithmetic float64. No
ledger append (the parent enters verdicts).

## What was built

`p711_lib.StageShift16P` is 709's builder with the stage
generalised by a mode flag (E-711-2); at mode 'shoulder',
w = 0 it is 707's stage verbatim (verified bit-exact
against p709_lib: S profile diff 0.0). Mode 'const'
removes the shelf and multiplies the posed cumulative's
increments by a constant m on the whole stage span
[8.0, 12.25] (1 outside), by 707's sharp node-rescaling;
mode 'jump' multiplies by m_a on [8.0, 11.25) and m_b on
[11.25, 12.25]. All reads are at the seed pose
z0 = (668's y, 9.0, 10.25), β = 0.1363, no polish
(E-711-1), in 707 Step 1's deciding form (tier quote +
nan-aware dense companion + the anatomy extraction at
both spacings). The map's deciding column is Type-I
completeness on the significant set (E-711-5); Tier M,
per-EC minima and the dense worst ride as the price
record (full per-value table banked in
`p711_map_summary.json`, 49 rows).

## Entry controls — both pass

- **EC-711-1 (host identity) PASSES:** (a) the
  stage-absent builder at β = 0 reproduces 707 Step 0's
  β = 0 Tier M +2.4388738952942545e-07 at **diff 0.0**
  (band 1e-9); (b) the 'const' builder at m = 1 is the
  unmodified host: int_Fr2 and k at diff 0.0, S profile
  max diff 1.1e-16.
- **EC-711-2 (709's anchors) PASSES at diff 0.0 in both
  parts:** (a) the oldlib anchor tier quote reproduces
  +1.983661020217134e-07 exactly; (b) the β = 1 edge
  fixed-y read reproduces 678's banked
  −5.701033168801524e-04 exactly, in the rung's
  nan-aware deciding form.

## Read 1 — the constant-multiplier map

49 values read (coarse mesh 0.05 on [0, 2]; refinement
at 0.01 on (0.95, 1.00) and (1.00, 1.05), the only
completeness edges). **Type-I completeness holds at
exactly one value: m = 1.00** — the transition-free
host, which reads DEFENDED under both forms
(Tier M +1.983661020217134e-07, CONTINUUM-LEGAL,
Type-I 1.0 at both spacings). Every other value fails.
But the failures' *addresses* are the finding:

| regime | non-Type-I significant points |
|---|---|
| m ∈ [0.25, 1.45], m ≠ 1 | exactly 52: r = 8.0 (26) and r = 12.25 (26), both spacings — the span's two transition radii, nothing else |
| refined near 1 (0.96–0.99, 1.01–1.04) | partial direction sets at the same two radii only (0.99: 24 max, at 12.25 alone; 1.01: 35; 1.02: 47; all incomplete) |
| m ≤ 0.20 | the two transition radii, plus partial sets at r = 7.0 (10 directions at m = 0, falling to 0 by m = 0.25) and a single point at r = 15.75 (m = 0 only) |
| m ≥ 1.50 | the transition radii PLUS a spread into the span's interior from the left: +9.0 at 1.50, +9.25 at 1.55, +9.75 at 1.75, +10.25 at 2.00; the count grows 56 → 101 at m = 2.00; onset bracketed in (1.45, 1.50] |

At every radius where a constant multiplier is *held* —
the span's interior radii 9.0–11.75 — the tensor is
Type-I-clean for every m in [0, 1.45], which covers the
shoulder's whole value range (0 across the shelf,
μ = 1.3187396306064088 on the repayment, 1 outside).
There is no interval of values that is poisonous while
its neighbours are clean; the completeness set is the
single no-transition point. The m ≥ 1.50 interior
spread is a second structure, outside the shoulder's
range: whether it is the steepened slope's own
eigen-failure or the enlarged left jump's footprint is
not decided by this map (J-711-3: no refinement was run
at its onset — it is not a completeness edge), and the
memo claims neither.

The price record (Tier M, nan-aware deciding form):
negative for m ≤ 0.35 (worst −3.80e-05 at m = 0.20),
positive on [0.40, 1.25] peaking at +2.0460798480213287e-07
(m = 1.25), negative again from m = 1.30
(−2.48e-05) through −4.93e-05 (m = 1.65) and ≈ −3.7e-05
at m = 2.00. The shoulder's μ = 1.3187… sits just past
the Tier-M sign change. Two single-spacing SEC dips at
the kink radius are banked as read (m = 1.02:
−2.3976e-05 at r = 8.0, h = 0.01875 only; m = 1.04:
−2.3785e-05 at r = 8.0, h = 0.0375 only; the dense
companion is clean at both) — the kink's marginal
numerics, in the price column only; no verdict rides
on them.

## Read 2 — the point-kink probe

Six profiles, jump radius r_jump = 11.25 (a SET radius,
1.0 from both neighbouring shoulder corners), three
value pairs × two directions (E-711-6/J-711-2):
registered pair (0.5, 1.5); clean pair (0.5, 1.25)
(1.5's own interior is not clean at r = 9.0, per the
map); the shoulder's own pair (1.0, μ). Deciding read
per E-711-7 — Type-I at the jump radius, with the span
boundaries as context:

| profile | at 11.25 (both spacings) | at 8.0 | at 12.25 |
|---|---|---|---|
| reg up 0.5→1.5 | **26/26 bad** | 26/26 bad | 26/26 bad |
| reg down 1.5→0.5 | **26/26 bad** | 26/26 bad | 26/26 bad |
| clean up 0.5→1.25 | **26/26 bad** | 26/26 bad | 26/26 bad |
| clean down 1.25→0.5 | **26/26 bad** | 26/26 bad | 26/26 bad |
| mu up 1.0→μ | **26/26 bad** | **0/26 (no jump)** | 26/26 bad |
| mu down μ→1.0 | **26/26 bad** | 26/26 bad | **0/26 (no jump)** |

**A clean jump is not clean.** A single step between
two values the map certifies as interior-clean fails at
the jump radius in all 26 directions at both spacings,
in both directions, for every pair — including the
shoulder's own 1 → μ step transplanted to a neutral
radius. And the mu pair carries the control inside
itself: the radius where the multiplier passes without
jumping (8.0 in mu-up, 12.25 in mu-down) is 0/26 in the
same profile whose jump radii are 26/26. The poison is
the jump, at the jump, full stop.

## The verdict, stated precisely (J-711-1)

Form (1) is refuted on its premise: no band of values
exists — there are not two good values with a poisonous
interval between them; there is one good *profile*
(m = 1, no transition at all). Form (3) is refuted: the
map's structure is exact, not patchy — one radius pair
carries everything across a 1.45-wide value range.
Form (2)'s literal first clause ("completeness does not
fail on constant multipliers anywhere") does not hold
as written — constant-multiplier profiles fail at 48 of
49 values — but they fail *at their transitions*, which
is form (2)'s defining substance: the defect is a
property of transitions themselves, not of values.
The verdict is therefore entered as **(2) NO BAD
BAND**, with this paragraph as its precision, and the
election is flagged for the parent's ratification. The
design consequence is the one the charge attaches to
failing jumps, and it is stated without hedging: a
band-jumping shoulder is **not** a candidate (its jumps
fail at their radii); a continuously-transitioning
shoulder is what 709 already priced (its transitions
fail at theirs, shrinking only ~8 points per doubling
of blend width while the blend consumes the shelf).
**No multiplier-transition shoulder carries in this
family at this pose.**

## Elections, incidents, judgement calls — for parent ratification

- **E-711-1..7**: as registered (seed subject pose;
  span [8.0, 12.25] and sharp realisation; mesh and
  refinement rule; gate-fidelity read form;
  completeness definition; probe-value rule; target
  radii).
- **J-711-1 (verdict-form election)**: as argued above —
  form (2) elected on substance, its literal first
  clause corrected on the record; the no-carry
  consequence of form (1)'s second branch carried
  into the successor statement.
- **J-711-2 (supplementary probe pairs)**: the
  registered default pair (0.5, 1.5) was run as
  registered; two further pairs were added — (0.5,
  1.25), because the map shows 1.5's interior is not
  clean at r = 9.0, and (1.0, μ), the shoulder's own
  jump — because together they make the probe decide
  the design question rather than only the registered
  one. All six profiles agree; no verdict rests on a
  supplementary pair alone (the registered pair fails
  at its jump radius identically).
- **J-711-3 (no refinement at the interior-spread
  onset)**: the m ≥ 1.50 spread's onset is reported at
  coarse resolution, bracketed in (1.45, 1.50]; the
  registered refinement rule covers completeness edges
  only, and both sides of the onset are incomplete.
- **I-711-1 (service restart)**: a runtime service
  restart killed the refinement run after m = 1.02 was
  banked; m = 1.03/1.04 were relaunched from the banks
  (the driver skips banked values). No read was
  repeated or lost; all 49 map values and 6 probe
  profiles are banked exactly once.

## Budget

Audit units 59 of 200 (entry 4, map 49, probes 6, in
the registration's counting); screens 0 of 25,000 (no
polish in this phase). Phase wall ~1.7 h of the 72 h
fence. VM only; float64. Every read banked under
phase711/results/; failed runs (none — no construction
failures) would have been preserved.

## Successor statement (verdict (2) form)

The question that leaves is the **transition-gradient
bound**: is there a transition *gradient* — a blend
width at fixed value pair — at which a transition is
Type-I-clean? The clean posing is a single jump
(1 → μ) at a neutral radius (11.25, this phase's probe
radius) across blend widths, read in this phase's form:
709's four-corner version of that trend (bad count
falling ≈ 8 per doubling of w, c4 clearing at w = 0.5,
a dense pocket opening at c1) prices it as unlikely to
clear before the transition consumes the available
span, but the single-jump version has never been read.
Reopening conditions for a multiplier-transition
shoulder, any one of: (i) that read finds a clean
gradient regime *and* a placement with room for it;
(ii) a shoulder placement whose transition radii sit
where the base profile's tensor is Type-I-robust
(709's named alternative — the map's r = 7.0 partials
at small m and the mu-pair controls both show
robustness is radius-dependent); (iii) a shoulder form
that wins the flank without multiplier transitions at
all. The composed candidate (SHOULDER × MODERATED
RETURN) remains posed behind an F2-with-DEC-binding
landing, which neither 707, 709 nor this phase
produced; it is not charged here.

DESK: NO DATA CONTACT
