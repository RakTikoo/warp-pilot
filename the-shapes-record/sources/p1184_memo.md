# Phase 1184 memo — THE CARRIER KILL-TEST:
# A FORM THAT LIFTS D WITHOUT KILLING m (CONTINUUM LINE)

**VERDICT: BETWEEN BARS** (registered §6, named in
advance). Four carriers pass the pointwise screen —
the spanning form and the narrow HD group lift the D
leg at every valley without touching the anchors at
all. But the selected carrier (SPAN-4) placed at all
28 valleys fails the certificate strip exactly where
the M2 pair failed it: the m leg refuses on its
sampled side in every strip cell, and the acceptance
guard breaks at 8 points inside the carriers' own
supports. The screen's points cannot see the wall;
the wall is the write family's interior jet signature,
and it is carrier-independent so far. The recount
guard, by contrast, is fully clean — the audit defence
survives the SPAN-4 redesign intact. Spend
{2 audits / 3,254 screens / 7,628 refined} vs caps
{20 / 30,000 / 12,000}; stage 0 {0 / 0 / 880} vs
sub-cap {4 / 10,000 / 4,000} — inside on every axis;
no guard softened; no pickle. Ledger not touched.
Phase 1183 untouched.

## Entry controls — both pass, diff 0.0

- EC-1: 1179's M2 k=1 lift at r = 24.245 reproduced
  exactly at both betas (D3n = 0.3758804923607852 /
  0.37588046872574743, all fields).
- EC-2: BRED's inside m-leg range reproduced at its
  endpoints — 4 banked tier-1 cells (per beta the
  min- and max-sampled_m fully-inside cells) re-run
  through `cell_certificate`, every leg field
  identical (range [−35.86179443351551, −11.99]).

## 1. The screen — four carriers pass; the control fails as designed

Per (form, valley): BREP + the form at that valley,
reads at the valley and both flanking anchors
(θ = π/2, both betas). Valley bar absolute (Type-I,
D3n ≥ F, min_margin ≥ 0); anchor bar comparative
(no degradation > 0.05 vs 1181's banked CTRL anchor
reads).

| form | valley bar | anchor bar | worst valley D3n | worst anchor degradation |
|---|---|---|---|---|
| SPAN-1 | 28/28 | 28/28 | 1.89e-08 | 0.0 (exactly) |
| SPAN-4 | 28/28 | 28/28 | 2.98e-07 | 0.0 (exactly) |
| HDN-4 | 28/28 | 28/28 | 1.34e-08 | 0.0 (exactly) |
| HDN-16 | 28/28 | 28/28 | 2.12e-07 | 0.0 (exactly) |
| M2W-1 | 3/28 | 0/28 | 2.89e-14 | −2.02 |
| M2-1 (control) | 28/28 | 0/28 | 4.54e-05 | −2.36 |

- The valley-centred forms (SPAN, HDN) degrade the
  anchors by exactly 0.0 — their supports (±0.00039 /
  ±0.0002) never reach the anchors, and the anchor
  reads are bit-identical to CTRL. At the valleys
  they lift D3n above F at all 28, with min_margin
  ≥ 0. SPAN-4 has the largest worst-valley D3n and
  was selected as carrier by the registered rule.
- M2-1, the 1181 carrier run as control, passes the
  valley bar 28/28 and fails the anchor bar 0/28 —
  the screen catches its m-kill at its own groups,
  as designed. The kill-test instrument is not
  blind; what it cannot see is §3's failure.
- M2W-1 (narrower pair, width 0.0005) fails on D
  itself: groups at ±0.00075 with half-width 0.0005
  leave most valleys nearly unlifted (worst D3n
  2.9e-14, valley bar 3/28), and its groups still
  poison their anchors (−2.02). Narrowing the pair
  is not a route.

**Guard-radius reads** (24.2156185899, both betas):
valley-centred forms leave the radius bit-identical
to CTRL (min_margin +5.0607212430575224e-05 at
β = 1.0) — the 1181 recount break cannot recur under
them. Pair forms: stacked reads −4.71 (M2-1) /
−4.03 (M2W-1); single-group reads −2.36 / −2.02 —
the stacking is exactly additive, and even ONE pair
group at an anchor carries ≈ −2.4 of m damage in
the point instrument. The registered single-group
disposition halves a pair placement's guard-anchor
damage but cannot cure the pair form; it stands in
the record for any future pair-form use.

## 2. The guard on BRED2 — recount clean, acceptance broken at 8 points

BRED2 = BREP + SPAN-4 at all 28 valleys (260 writes,
`p1184_writes.json`).

**Recount (deciding scope): PASS.** Totals 0 at both
rungs (β = 0.1363 gate, β = 1.0 beta1) vs bare 0;
zero per-radius n_bad diffs at both scopes; no
class-(ii) min-margin key decreased at either rung.
The redesign costs the audit defence nothing — the
direct opposite of the M2 placement's 26-at-every-
rung break.

**Acceptance (A-1181-1 comparative, BREP control
banked by 1181): FAILED on limb (ii) only.** Limb
(i): no point's n_neg worsened (0). Limb (iii): all
28 valley points pass the absolute form on BRED2 —
at the acceptance instrument, the placed carriers'
own centres are clean. Limb (ii): **8 points** clean
on BREP went violating on BRED2: A1 24.255
(+4.43 → −38.49); A2 24.2504869645 (+6.8e-05 →
−0.0059); six A3 probes (24.2400185899, 24.2407185899,
24.2415185899, 24.24370929495, 24.24520929495,
24.25119625945) at −55.9…−140.3. Every failing point
lies inside a placed SPAN write's support but off
its centre — the probes sit at resident centres
± 0.0001 that fall within 0.00039 of a valley.

## 3. The strip — D carries in 60/80, m refuses in 80/80

160 cells (8 fully-inside rows × 10 cols × 2 betas)
on BRED2: **floor 0/80, design 0/80, sign 0/80 at
each beta.** Refusal anatomy per beta: sampled-m in
80/80 cells; B-bound 0; undefined 0. sampled_m range
[−44.0, −37.76] at both betas — uniformly deep, no
cell close. The D leg's sampled side clears F in
60/80 cells per beta (max 0.328) — the anchor
placement works on the strip grid too. Best inside
slack_min −218.4. Zero B-bound cells, so the K1p
letter (failure on B-bound grounds only) is not
met; a tier-2-style refinement would decide nothing
here — the refusal is sampled-side, as at 1181.

## 4. What this decides, separated

- **The pointwise screen is necessary and not
  sufficient.** It kills the pair forms at their
  groups (anchor bar) and certifies the valley/
  anchor behaviour of the valley-centred forms
  exactly. But the m leg's deciding failure lives
  at off-centre points inside the writes' supports
  — cell sample points at general θ, and 26-dir
  probes near centres — which no θ = π/2 centre/
  anchor screen can see. Two structurally different
  carriers (M2 pair: groups at anchors; SPAN:
  single centred write) produce the same genus of
  failure: healthy at the write's centre, violating
  in its interior. This is the same pointwise
  disease the resident centres themselves carry
  (1181 §1: write centres of this member read
  margin-negative under the in-plane read) — the
  wall is the write family's interior jet
  signature, not a carrier choice.
- **The D-leg half of the support-window wall
  remains placement-solved at sampled strength**
  (strip D ≥ F in 60/80; valleys 28/28; acceptance
  limb (iii) clean), and the SPAN-4 redesign holds
  the audit defence exactly (recount clean at
  deciding scope, limb (i)/(iii) clean). What BRED2
  is not is certified: its m leg is worse than
  BREP's inside the window, so BRED2 is banked as
  a record object, NOT a successor candidate. BREP
  remains the standing successor candidate.
- **The comb-window extension is again NOT priced
  as viable.** No carrier has survived its own
  window; the extension question stays premature.

## 5. What remains (priced from this phase's rates)

- **The screen must move to cell-sample points.**
  The remaining passers (SPAN-1, HDN-4, HDN-16)
  are undecided at strip strength. The deciding
  read is a one-row mini-certificate per form —
  the strip's first row (10 cells × 2 betas ≈ 340
  refined at this phase's measured 17.0/cell),
  form placed at all valleys — before any full
  strip is charged for them. HDN's narrower support
  (0.0002) covers ~half of SPAN's cell fraction;
  whether that is enough is exactly what the row
  decides. ≈ 1.0k refined for all three forms.
- **The campaign-scale route is a solve, not a
  placement** (1181 §6, still standing): re-solve
  the placed writes' jets against both legs jointly
  over the support interiors — the interior points
  (A3-probe form, 26 dirs) enter the objective, per
  the acceptance-set rule (entry 2248). Not priced
  here; it is a construction phase, not a screen.
- **Wild:** a carrier whose interior jet is
  m-neutral by construction — an on-equation field
  over the support (the 994/1040 realisation form),
  where the ECs are read off a field that satisfies
  the equations instead of being imposed by bump
  jets. The bump family's interior signature has
  now refused in three placements (resident, M2,
  SPAN); the wild route changes the object, not
  the placement.

## Incidents

- I-1184-1: the screen's point cache is keyed by
  builder tag, and all valleys of a form shared one
  tag — so valley V[k]'s anchor_lo read was served
  from the cache entry computed under the builder
  with the form at V[k−1] (where that point is
  anchor_hi). Verified numerically exact by 48
  fresh cross-builder re-reads with distinct tags
  (0 mismatches; the field at the shared anchor is
  identical under both builders at every sampled
  anchor, all six forms, both betas, including the
  M2-1 boundary case at distance = width and the
  guard anchor): the write profiles are compactly
  supported, so no differing write reaches the
  shared point. No deciding read affected; the
  verification reads are charged in the spend file
  (96 refined, stage screen_cache_verify) and
  banked in `p1184_screen.json`.
- Inherited p752 RuntimeWarning (log of a negative
  argument, guarded in the lineage lib) appeared in
  driver logs; no deciding read affected.

Ledger not touched.
