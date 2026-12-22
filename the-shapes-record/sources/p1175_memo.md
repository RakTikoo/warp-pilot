# Phase 1175 memo — THE FINE CERTIFICATE OVER THE SUPPORT WINDOW (CONTINUUM LINE)

**VERDICT: K2 FAIL.** No cell inside the support certifies at
the F floor — none certifies at *any* tier, not even the
certificate's own sign criterion — and the deciding anatomy
shows why no finer read can change that on this member: inside
the support the D leg fails on its **sampled side**. In-plane
D3n is pinned at dust scale (~1e-12, max sampled_D over all
inside cells 2.53e-11) at both claim betas, four orders of
magnitude below the floor F = 1e-08; since the variation bound
only subtracts (slack = sampled − B, B ≥ 0), refinement —
which shrinks B — cannot lift a sampled value. **The support
window joins the comb windows as certified-refused ground at
the F floor on this member family, stated plainly.** Spend
{0 audits / 0 screens / 6,994 refined} vs caps
{20 / 30,000 / 12,000} — inside on every axis; no guard
softened; no pickle. All 400 registered cells ran; nothing
was truncated.

## Entry controls — both pass

- EC-A (certificate transcription, same-path): 5 of 987's
  banked thin_sec cells re-run on 987's own builder through
  this phase's driver reproduce 1173's banked ctrl987 cells
  identically — certified flags and both legs' sampled and B
  at diff 0.0, all five cells (93 refined). 1173's EC-3 had
  verified those cells against 987's banked stage-1 cells;
  the chain is re-closed in this phase's hands.
- EC-B (support-window sampled margins): 1173's 18 SAMPLE-B
  probes re-read through the sound-route point read on the
  repaired member reproduce the banked mp_rep fields at
  diff 0.0 (18/18, all margin keys); the base-builder
  cross-check is also diff-free (36 refined).

## The read (400 cells, dr 0.005 / dth pi/10, BREP only)

| set | cells | sign | floor (≥1e-08) | design (≥5e-08) |
|---|---|---|---|---|
| inside support | 200 | 0 | 0 | 0 |
| fully inside | 160 | 0 | 0 | 0 |
| outside support | 200 | 88 | 0 | 0 |
| **all** | **400** | **88** | **0** | **0** |

Per beta: β = 1.0 sign-certifies 38 cells, β = 0.1363
sign-certifies 50 — every one of them *outside* the support.
The best inside-support cell (β = 1.0, r [24.250, 24.255],
θ [π/2, 3π/5]) has slack_min = −2.761 (m slack −2.214,
D slack −2.761). The best outside cell reaches only
+3.71e-12 (β = 1.0) / +3.42e-12 (β = 0.1363) — sign-positive
but ~3 orders below the floor, the same dust-scale D ceiling
1173's coarse read found (+3.2e-12); refining dr 0.01 → 0.005
and dth π/4 → π/10 moved it only to +3.7e-12.
Retrodiction: 14 banked break addresses fall in window cells
(12 cluster + 2 full_range); every containing cell is
uncertified at every tier — **0 falsifications**.

## Anatomy — two different refusals, one window

**Inside the support, the D leg is sampled-side refused.**
sampled_D (the min of D3n over a cell's 3×3 grid) never
exceeds 2.53e-11 in any inside cell at either beta; per-row
maxima sit at ~2–3e-12 almost uniformly, and probe centres
read the same (best-inside centre D3n = 4.9e-14 at β = 1.0).
The near-vanishing is *directional*: it is the in-plane
(equatorial, the certificate protocol's named frame) D3n
that is pinned at dust scale throughout the window, while
off-plane directions at the same radii read D3n = 0.2476
(EC-B). The spatial block is near-degenerate along in-plane
directions across the whole support interior even where its
eigenvalue margins are healthy — the writes repaired the
margins (below) but the in-plane discriminant structure is
the member's own, untouched in kind.

**The m leg inside is bound-side blocked, and spacing
responsive — but it cannot certify alone.** sampled_m is
healthy (max 7.96e-05, above the 5e-08 design target), yet
B_m ≥ 1.814 in every inside cell at dr 0.005: the bound is
set by write-scale variation (at the best centre the secant
term dominates: 2.214 vs Taylor 2.094). The scaling probe
(§5 of the registration; 112 refined) shows the Taylor part
at the quietest inside centre collapsing
2.094 → 3.16e-03 → 6.95e-08 over dr 0.005 → 0.0025 →
0.00125 — a Taylor-only dr* ≈ 0.0015 at which the m leg
alone would clear its centre margin minus F (a full-window
read there prices at ~4,290 cells ≈ 79,365 refined, both
betas). That number is recorded as bound structure only:
**it buys nothing**, because the D leg's sampled side is
below the floor at every inside address, and certification
requires both legs.

**Outside the support**, the refusal is the familiar one
(987/1173): sign-certified cells whose D-leg slack is
dust-scale (+3.7e-12 ≪ F). The window's in-plane D3n is
dust-scale on both sides of the support edge.

Ten inside cells per beta (row r [24.210, 24.215], the
support's lower-edge row) have undefined m legs — non-Type-I
grid points — consistent with the cluster-break neighbourhood
stopping just below the support edge (entry 2286).

## Why K2 and not K1p

K1p requires the fine-spacing B structure to identify a
named, priced margin-redesign target, or a priced finer
spacing at which named cells would floor-certify. Neither
exists on this evidence: (i) no spacing certifies any inside
cell — the binding leg fails on sampled values, not on the
bound; (ii) no write form is identified by this read that
lifts in-plane D3n. What certification inside the window
would require is a member-level redesign of the in-plane
discriminant margin itself — D3n from ~2e-12 to ≥ 1e-08
uniformly across the window — which is construction
(985-lineage campaign content), not a read, and cannot be
priced from a certificate table. The K2 statement is
therefore the honest one, with the anatomy sharpened beyond
1173's: the comb windows refuse at the floor because their
margins are dust-scale against the bound; the support window
refuses because its in-plane discriminant is dust-scale
*before* any bound is applied.

## Measured rates (for the record)

Fine certificate: 16.9 refined/cell (6,753 refined / 400
cells), against 1173's 17.9 coarse — per-cell cost is
stencil-dominated and spacing-insensitive, as at 987. Entry
controls 129 refined; scaling probe 112 refined.

## Incidents

- I-1175-1: a service restart killed the β = 0.1363 driver
  mid-row (50 cells banked; rows charged through
  r [24.190, 24.195]). Resumed from the partial; the two
  computed-but-unbanked in-row cells were re-run and charged
  at row completion. No banked read lost, no double charge.
- I-1175-2: two parent-side waiter exec sessions were
  SIGTERM'd by restarts during the runs; no phase state
  affected (drivers are resumable from partials).
- Inherited p752 RuntimeWarning (log of negative argument,
  guarded in the lineage lib); no deciding read affected.

Ledger not touched.
