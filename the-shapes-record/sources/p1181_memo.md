# Phase 1181 memo — THE MARGIN-REDESIGN CAMPAIGN:
# ANCHOR PLACEMENT AT THE VALLEY RADII (CONTINUUM LINE)

**VERDICT: K2 FAIL.** The redesigned member (BREP + M2
pairs anchored at all 28 inter-anchor valley radii) does
not certify a single inside-support cell, and the guard
breaks on both limbs. The failure is not the kill-test's
lift failing — the D leg's sampled side is fixed in 80%
of inside cells, exactly as 1179 predicted. The failure
is the carrier: the M2 pair at its banked jets and width
0.0015 poisons the m leg everywhere its groups sit, at a
near-constant depth of ≈ −4.71, converting the m leg
from B-bound (on BREP) to sampled-dead (on BRED) across
the whole window. Spend {7 audits / 11,389 screens /
15,439 refined} vs caps {30 / 60,000 / 100,000} and
stage-0 sub-cap {4 / 10,000 / 2,000} — inside on every
axis; no guard softened; no pickle. Tier 2 did not run
(its gate: zero B-bound-refused inside cells). Ledger
not touched. Phase 1180 untouched.

## Entry controls — both pass, diff 0.0

- EC-1: 1179's M2 k=1 lift at r = 24.245 reproduced
  exactly (D3n = 0.3758804923607852 at β = 1.0 /
  0.37588046872574743 at β = 0.1363, all fields).
- EC-2: the four violating points on BREP reproduced
  exactly (dec −22.672187487349802 / −13.550734576385837
  / −6.320478392107575 / −3.2934489827348576).
  See I-1181-1 for the first run's defect and fix.

## 1. Placement verification (stage 0)

The valley limb of the placement claim PASSES outright:
at every one of the 28 valley radii, both betas, in-plane
D3n on BRED ≥ 0.01503 (min at 24.2463685899, β = 0.1363)
— the inter-anchor dust (CTRL ~3e-14) is gone, by three
orders above the floor at the worst valley. Anchor D3n
min 2.13e-04 (24.2561185899, β = 0.1363), all ≥ F.

The anchor limb, registered as "anchors unbroken
(D3n ≥ F, margins ≥ 0)", FAILS on its registered terms —
and the CTRL comparison (58 reads, same instrument)
shows the standard was mis-posed: on BREP itself, 52/58
anchor reads are broken under that standard, almost all
on the margin limb. Write centres of this member read
margin-negative under the in-plane certificate read —
a pre-existing pointwise disease of centres, the same
genus as the four violating points. The placement is
not the cause (8 anchor reads broken only on CTRL, 2
only on BRED). One anchor matters beyond the statistic:
24.2156185899, which on CTRL was D-pinned (1.35e-09) but
margin-clean at hairline +5.06e-05, and on BRED is
D-healthy (0.328) but margin-destroyed (−4.71). That
trade is the recount guard's whole story (§3).

## 2. The four violating points — dispositions

- r = 24.2495: **REPAIRED by the valley placement**
  (final margins ≥ 0 at both betas; min sec +0.641).
- r = 24.2565: **REPAIRED by a dedicated k=1 pair.**
  Its upper group (centre 24.25725) extends writes
  beyond the 1158 support, to 24.25875 — stated here
  on the face, as registered; its guard coverage is
  the global recount (§3: no other radius moved).
- r = 24.2440: **EXCLUDED.** Placement read dec −58.53;
  dedicated pairs k=1 and k=4 both fail; final read on
  BRED dec −28.23 (β = 1.0). The k=4 pair remains in
  the banked write list (best effort stands; the point
  remains a pointwise violation of the redesigned
  member, inherited from BREP, not created by it).
- r = 24.2455: **EXCLUDED.** Same path; final dec
  −19.17. k=4 pair likewise retained.
  The 4 tier-1 cells containing an excluded point (per
  beta) are flagged in the certificate table; none
  certifies under any counting.

## 3. The guard — broken on both limbs

**Recount limb** (1158 §8 form, all seven rungs, vs
1154's bare rows): totals **26 at every rung** (bare 0);
per-radius diffs 1 at each scope; all four global
min-margin keys decreased at every rung. The entire
break is ONE radius: lat:24.2156185899, bad in 26/26
dirs with mp_bad 26 (genuine, not an f64 artefact) —
the hairline anchor of §1, whose +5.06e-05 margin the
two groups stacked at that anchor (from valleys
24.2148685899 and 24.2163685899) drove to −4.02 (f64
min over dirs). All other 1,626 radii read identically
clean. The redesign costs the audit defence exactly
one hairline radius, and that is enough: the guard's
form is totals-0, and 26 ≠ 0.

**Acceptance limb** (Amendment A-1181-1 comparative
form, BREP control read with the same instrument):
- Limb (i), D3n: CLEAN, and improved — no point's
  n_neg rose; points with n_neg > 0 fell 32 → 7.
- Limb (ii), margins: FAILED at **75 points**. On BREP,
  zero acceptance points read margin-negative; on
  BRED, 78 do. Every A1 lattice radius inside the
  window, and most A2/A3 points, went from hairline
  clean (+1e-5…+1e-4) to ≈ −4.71 — the same constant
  depth as the anchor reads: it is the placed groups'
  own jet signature at their centres and probes.
- Limb (iii), the redesign's own valleys (absolute
  form): FAILED at **3 valleys** — 24.2418685899
  (−52.7), 24.2433685899 (−124.6), 24.2448685899
  (−60.1), all in the cluster region beside the two
  excluded points, all with n_neg = 0 (their D leg is
  fine; their margins are not). The other 25 valleys
  pass the absolute form.

## 4. Tier-1 certificate — the D leg carries, the m leg refuses

400 cells (1175's grid verbatim), both betas, on BRED:

| beta | floor in | design in | sign in | sign all |
|---|---|---|---|---|
| 1.0 | 0/100 | 0/100 | 0/100 | 38/200 |
| 0.1363 | 0/100 | 0/100 | 0/100 | 50/200 |

Refusal anatomy inside the support (per beta, of 100):
B-bound 0; sampled-m only 80; sampled-both 10;
undefined (a sample leg undefined — non-Type-I sample
points in the cluster rows) 10. **D-leg sampled ≥ F in
80/100 inside cells** (max 1.865) — against 1175's
0/100 on BREP (max 2.53e-11). The anchor placement did
at grid strength what the kill-test showed pointwise.
**m-leg sampled ≥ 0 in 0/90 defined inside cells**
(range −35.9…−12.0, both betas): the m leg refuses on
its sampled side in every inside cell, so no finer
read can certify there and B never becomes the binding
term — best inside slack −172.47 (cell
r[24.245, 24.250], θ[2π/5, π/2], both betas). Outside
the support the table matches BREP's pattern (sign
38 + 50 = 88, as at 1175; floor 0 — the outside
dust-scale D ceiling is untouched by a redesign that
only writes inside the window).

**Tier 2 did not run**: its registered gate requires
≥ 1 B-bound-refused inside cell; there are none.
K1p is likewise not met — its letter requires the
refusal mode to become B-bound; the D leg's mode
changed as hoped, the m leg's changed adversely, and
the conjunction fails.

## 5. What this decides, separated

- **The D-leg half of the support-window wall is
  placement-solved at sampled strength.** Anchor
  placement at the valleys lifts in-plane D3n above
  the floor at the tier-1 sample points in 80% of
  inside cells (and at all 28 valley point reads).
  1179's mechanism survives contact with the grid.
- **The M2 pair at banked jets / width 0.0015 is not
  a viable carrier.** Its groups' centres and probes
  carry a ≈ −4.71 margin signature that (a) kills the
  m leg's sampled side in every inside cell, (b)
  breaks the acceptance limb at 75 points, and
  (c) breaks the recount at the one hairline audit
  radius its groups stack on. The pair form's healthy
  point is its centre (the valley); its groups sit on
  the anchors, and the anchors pay.
- **The comb-window extension is NOT priced as
  viable from these rates.** The same carrier at the
  Gate-69 comb addresses would predictably import
  the same m-leg signature. The extension question is
  premature until a carrier survives its own window.

## 6. What remains (priced from this phase's rates)

The deciding unknown is now a CARRIER question, and it
is kill-test sized. Pointwise form screen at the 28
valleys (1179's form: 8 refined per (form, radius,
both betas) read set): SPAN-1 / SPAN-4 (1179's spanning
form kept min_margin +9.5e-05 at its lifted read —
the only form whose margins stayed positive at the
read point), HDN at the banked width 0.0002 with
k ∈ {4, 16}, M2 with width re-set to 0.0005 — bar:
D3n ≥ F AND min_margin ≥ 0 at the valley, with the
flanking anchors' reads recorded alongside. ≈ 28 × 4
× 8 ≈ **0.9k refined**. A carrier passing pointwise
earns a one-row certificate strip (rows fully inside
the support: 8 rows × 10 cols × 2 betas = 160 cells
at this phase's measured 16.8 refined/cell ≈ **2.7k
refined**) plus the guard re-reads at this phase's
measured costs (deciding-scope recount 3,254 screens;
acceptance comparative ≈ 8.1k refined) before any
full certificate (400 cells ≈ 6.7k refined) is
charged. The campaign-scale alternative — re-solving
the placed pairs' jets at width 0.0015 against both
legs jointly — is a solve, not a placement; it is
noted, not priced here.

Also standing from this phase, independent of the
carrier question: the redesigned member as built is
NOT a successor candidate (guard broken, two excluded
points standing). BREP remains the standing successor
candidate; BRED is banked as a record object
(`p1181_writes.json`) and must not be quoted as an
improvement — its D leg is better and its m leg is
worse, and the defence it would need is broken.

## Incidents

- I-1181-1: the first entry-control run read EC-2's
  r = 24.2565 point at the rounded literal instead of
  the banked scan abscissa 24.256500000000003, yielding
  7 field diffs at ~1e-9 at that point only (EC-1 and
  the other three points exact). Driver fixed to read
  at the banked abscissae; re-run passed at diff 0.0.
  The first run's 6 refined stand in the spend file.
- I-1181-2: the first acceptance driver crashed on
  its first tranche (min over an empty set — all 26
  dirs margin-undefined at a left-edge radius) after
  its 260-refined pre-charge; the charge stands and
  the reads re-ran under the corrected driver. The
  crash exposed the registered acceptance form's
  defect, corrected prospectively as Amendment
  A-1181-1 (comparative form; the absolute form fails
  on BREP itself at the edge radii).
- I-1181-3: the two tier-1 beta processes were
  launched concurrently; the β = 0.1363 process was
  stopped before its first row charge (the shared
  spend file's read-append form is not race-safe) and
  re-run sequentially after β = 1.0 completed. No
  charge was lost or doubled; its partial cells
  resumed from the banked partial file.
- Inherited p752 RuntimeWarning (log of a negative
  argument, guarded in the lineage lib) appeared in
  driver logs; no deciding read affected.

Ledger not touched.
