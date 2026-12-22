# Phase 1316 — Memo: the rim strip across the speed sweep (census strength)

**Verdict: K1p POSITIVE.** The rim strip as paid in full by the
1303–1308 arc passes **207/207 census addresses plus both end
controls at every rung** of β ∈ {0, 0.1363, 0.25, 0.5, 0.75, 0.9}
(β = 1.0 is the banked control, reproduced by EC-1308 at diff 0.0).
The rim is sweep-stable at census strength. No 1293-class low-β
interior shell exists anywhere on the strip.

Charged as ledger entry 2565, on 1314's K1p clause (entry 2564):
1314's screen read the disc's three paid *aims* across the sweep and
all passed, but aims cannot see an interior (between-anchor) shell —
the failure mode that broke the sphere's tiled host at low β (1293).
The rim is the one disc surface whose paid object is final and
banked, so its census across the sweep ran now, in parallel with the
face (1311) and side-band (1301) work.

## The object (stated in p1316_plan.json before reading)

The strip as paid, in its two banked constructions, on 1253's
all-carrier host, read through 1302's rim formation verbatim
(edge_long; per-address ξ and inv_Rls in mp string arithmetic;
audit_cfg at dps 50) with **β the only changed parameter**:

- **Construction A** — 1303's fixed-dose two-dose chain: cover-A
  units at origins R_C + m·2e-4, m ∈ [−14, 39] (54 units, 216
  centres, 864 writes) at k = 4. Pays addresses n ∈ [−43, 155] and
  the two end controls (n = 156, δ = +0.0078; n = 157, δ = +0.00785).
- **Construction B** — 1305's shaped-dose chain (12 pairs, n ∈
  [−51, −40], doses by 1304's banked rule) with 1308's headline
  taper family-A f = 1/4 (pair@−0.0025 × 0.25, k_eff = 19.307…;
  96 writes). Pays the segment addresses n ∈ [−51, −44].

Addresses: δ = n·5e-5, n ∈ [−51, 155] (207) + 2 controls. Full
block per read (Type-I, margins per leg, D3n, im/s, flux02).
1 refined per read.

## Entry controls (all pass; spend 215 refined)

- **EC-STACK**: versions exact (3.12.3 / 2.5.5 / 1.18.1 / 1.3.0 /
  1.14.0). 0 charge.
- **Static checks** (no charge): 1303's chain spec check exact
  (864 writes, centres with multiplicity); 1308's identity taper
  check exact (96 writes).
- **EC-1308**: all 209 paid β = 1.0 rows (207 census + 2 controls,
  each through its paying construction) reproduced at **max abs
  diff 0.0**. 209 refined.
- **EC-1314**: 1314's six rim aim rows (one per rung, through 1302's
  pair builder) reproduced at **max abs diff 0.0** on the CMP1296
  field set. 6 refined.

## Census results (1,254 refined; 209 per rung)

| β | census | controls | min margin (at δ) | min D3n (at δ) | max im/s |
|---|---|---|---|---|---|
| 0 | 207/207 | 2/2 | +61.449 (+0.0077) | +171.02 (−0.0021) | 0.0 |
| 0.1363 | 207/207 | 2/2 | +61.450 (+0.0077) | +172.86 (−0.0021) | 0.0 |
| 0.25 | 207/207 | 2/2 | +61.391 (+0.0017) | +176.36 (−0.0018) | 0.0 |
| 0.5 | 207/207 | 2/2 | +56.140 (−0.0021) | +177.13 (+0.0073) | 0.0 |
| 0.75 | 207/207 | 2/2 | +46.532 (−0.0021) | +176.79 (+0.0076) | 0.0 |
| 0.9 | 207/207 | 2/2 | +37.915 (−0.0021) | +176.52 (+0.0076) | 0.0 |

Sweep minima: min margin **+37.915** (β = 0.9, δ = −0.0021);
min D3n **+171.02** (β = 0, δ = −0.0021). Every read Type-I with
im/s = 0.0000 — the flux carrier stays buried at every rung.

## Texture

- The sweep's binding addresses sit in the **chain region**, never
  in the tapered segment; the rung minimum margin declines gently
  with β (61.4 → 37.9), continuing smoothly toward the banked
  β = 1.0 chain reads. As at 1314's aims, the danger direction is
  upward in β.
- The **tapered segment** passes wide at every rung (segment minimum
  margin +651.4 at β = 0 → +614.9 at β = 0.9). The deepest address
  (δ = −0.00255) *strengthens* as β drops (margin +864.8 at 0.9 →
  +1752.7 at β = 0; its carrier flux02 falls linearly to 0.0000 at
  β = 0). The dose taper is not a β = 1 artefact.
- **No 1293 effect**: at β = 0 and 0.1363 the strip is as clean as
  at β = 1.0 — no interior shell, no aim-level break, nothing to
  classify. The sphere's low-β failure mode does not reproduce on
  the disc's rim.

## Incident

**I-1316-1** (EC driver, repaired, no result affected): EC-1308's
first run scored max abs diff ∞ on all 209 rows because the
comparison set included the `delta` label — a field the arc's
slim() wrappers add and raw audit_cfg rows do not carry. Every
*measured* field diffed exactly 0.0 on every row. The comparison
set was corrected (labels excluded) and the row verdicts recomputed
from the banked per-field diffs — no read repeated, no charge added
(EC-1308's spend stayed 209 refined). EC-1308 then passed at 0.0;
EC-1314 passed independently at 0.0. The census gate (all ECs pass)
held throughout. Full record in p1316_entry_controls.json and the
verdict file.

## Spend

{0 audits / 0 screens / **1,469 refined**} against caps
{40 / 120,000 / 6,000} — exactly the plan's stated projection
(EC-1308 209 + EC-1314 6 + census 6 × 209). One append-only spend
file, p1316_spend.jsonl, verified as this phase's own; the cap
guard read the cumulative file inside charge() before every
tranche. Records banked as they completed; drivers resumable.

## Scope and what remains

A census at sampled strength of one surface's paid object across
the sweep, on a test host. With this landing, the disc's
census-across-β campaign stands **two tranches from complete**: the
face tranche (charges when 1311's paid face object lands) and the
side-band tranche (when 1301's lands). The rim's own remainders
stand as named on the arc's record (the second lobe beyond its
first address; the ρ_e = 0.075 and transverse rims, priced by 1296,
unanchored). Other angles, the continuum defence and realisation
all remain. Nothing here is a legal shape or a member. Nothing uses
or seeks negative energy. BREP and 982's member remain NOT
FTL-legal at every outcome.
