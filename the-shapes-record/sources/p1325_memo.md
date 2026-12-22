# Phase 1325 — The shoulder-aimed cover: the face shell's aimed-pair test

**Verdict: BETWEEN BARS — reported as measured.** The aimed pair's delivery at a
convicted address is real, right-signed and sufficient — at k = 16 a single aimed
pair passes all four convicted offsets, and the four pairs together pass them at
both doses — but no stated placement/dose passes them without breaking a control:
every all-four configuration breaks the resident aim and the + half-step, and the
pair aimed at w = 0.001825 breaks the test centre itself. K1p's bar (convicted
passing with centre, aim, half-step and guard reads intact) is met by no
configuration, and K2's letter — no stated placement/dose makes the convicted
offsets pass without breaking a control — is simultaneously satisfied. The cover
fails by **relocation**, not by absent delivery: the added pair's own groups land
2e-5–2.5e-5 from a control and their shoulders break it. The cover question on
this record is decided negatively; the mechanism is now measured, not inferred.

Scope, binding: a kill-test at one centre of a test disc at β = 1.0, sampled
strength. Nothing here uses or seeks negative energy or any sector outside the
live list. BREP and 982's member remain NOT FTL-legal at every outcome.

## The question

1311 (entry 2584) mapped the front face's shoulder shell under 1310's single-pair
tiling (k = 4, spacing 3e-4) and convicted the two-dose chain there (K2): around
the interior centre w = +0.0019 the shell is one-sided (aim-side), at offsets
{−2e-5, −2.5e-5, −3e-5, −7.5e-5}, all Type-I, DEC-bound, D3n healthy; under the
chain the shell became generic because a shell address's read is dominated by its
own nearest group's shoulder, whose wrong-signed DEC delivery the second dose
strengthens (~1.7×) rather than covers. This phase tested the one cover not yet
tried on the face: placement C (1295's sphere fix) — an additional anchor pair
**aimed** at a convicted address, so the address sits at the added pair's aim,
where the pair's delivery is right-signed and strongest (1309: a single pair's
aim converts at every k in {1, 4, 16}, margins +7.669 / +30.676 / +122.700).

## Entry controls — all pass at diff 0.0

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath 1.3.0 /
  sympy 1.14.0 — exact match with the lineage record. Charge 0.
- **EC-1309**: all 73 reads of `p1309_reads.json` re-read through 1309's own
  code paths (baseline 7 + written ladder 21 via `p1296_lib.audit_cfg`; columns
  45 via `p1292_lib.audit_face_w`). Max abs diff 0.0. Charge 73 refined.
- **EC-1310**: the test centre's 6 tiling rows (`aim|82`, `centre|82|-1`,
  `centre|82|1`, `column|0.25`, `halfstep|81`, `halfstep|82`) re-read through
  `audit_face_w` with `p1310_lib.written_host_full()`. Max abs diff 0.0.
  Charge 6 refined.
- **EC-1311**: (a) all 15 shell-map rows re-read through 1311's shell route —
  max abs diff 0.0; (b) the 25 chain-census rows whose w is in the pose read
  set re-read through `written_host_chain()` — max abs diff 0.0. Charge 40
  refined.

EC total 119 refined, as stated in the plan's charge table before running. The
pose driver asserted the banked entry-controls record before any pose read.

## The pose, as stated in the plan before building

- **Placement rule**: an added pair is 1279's `groups_at` pair with its AIM at
  the convicted address — aim ξ = `nstr(mpf('24.205') + mpf(w_aim), 30)` (the
  `audit_face_w` formation); its two group centres are formed by 1309/1310's
  float arithmetic from the aim float, ±1e-4. Writes are merged onto 1310's
  tiling exactly as built (306 centres at k = 4) through `p1277_lib`'s
  `_WrittenCarrier`/`_Host` on 1253's all-carrier host — `written_host_full`'s
  composition route with the centre list extended. The resident tiling is never
  re-dosed.
- **Dose ladder**: k_add ∈ {4, 16}. k = 4 is the tiling's own dose; k = 16 is
  1309's measured escalation (aim margin ~linear in k; the worst convicted debt,
  −126.81, is of the k = 16 order). k = 1 was not read: its aim delivery
  (+7.669) is ~5× below even the smallest convicted debt (−41.85) — priced out
  by 1309's ladder.
- **Configurations (11)**: B0 = 1310's tiling as built (the control); S1–S4 =
  one aimed pair at each convicted address, k = 4; S5–S8 = the same at k = 16;
  C4 / C16 = all four aimed pairs simultaneously at k = 4 / 16.
- **Read set (33 addresses, identical for every configuration, 1 refined
  each)**: the 15 shell-map addresses; the resident aim (0.0018); the far
  half-step (0.00165); the added pairs' group centres not already in the set;
  and the added centres' own ±2.5e-5 shoulders — the guard ring that catches a
  new shell at the added groups' shoulders. A control is *broken* at a
  configuration if any address that passes under B0 fails there. Each
  configuration's no-charge static spec check (specs equal 153 resident pair
  copies at k = 4 plus the stated added copies at k_add, modulo centres;
  centres seen exactly as stated) passed before its charge.

## Baseline (B0): the shell is wider than the centre-relative map

B0 passes 25/33. Its 15 shell-map addresses reproduce 1311's banked shell map at
max |margin diff| 0.0. The failures are the four convicted — 0.00188 (−126.81),
0.001875 (−96.12), 0.00187 (−41.85), 0.001825 (−85.27), all DEC-bound — **plus
four more in the guard ring**: 0.001725 (−98.15), 0.00177 (−31.95), 0.001775
(−83.58), 0.00178 (−111.54), all DEC-bound, Type-I, D3n healthy. These are the
minus-centre's own shoulder span (+2.5e-5 to +8e-5 from pair 82's minus-centre
at w = 0.0017). The shell wraps **both** groups of the pair, not only the
centre-relative offsets 1311 sampled: at this centre 8 of 33 sampled addresses
fail under 1310's tiling.

## Per-address results under the cover

Convicted margins (B0 → best readings):

| w | B0 | S1–S4 (k=4 singles) | S5–S7 (k=16 singles) | C4 | C16 |
|---|---|---|---|---|---|
| 0.00188 | −126.81 | −72.0 … −71.4 (S4: −103.3) | +50.4 … +52.1 | +33.5 | +350.9 |
| 0.001875 | −96.12 | −41.3 … −41.1 (S4: −56.2) | +67.7 … +68.2 | +59.8 | +403.9 |
| 0.00187 | −41.85 | **+3.7 … +6.7 (passes in all four)** | +98.4 … +99.8 | +96.2 | +457.5 |
| 0.001825 | −85.27 | −61.6 … −30.4 | +5.8 … +64.4 | +47.2 | +328.9 |

(S8, the k = 16 pair aimed at 0.001825, passes 0.001825/+76.0, 0.001875/+35.0,
0.00187/+87.7 but not 0.00188/−32.8, and also cures the minus-side span
0.00177/0.001775.)

Controls (margin at B0 → under the covers):

| control | B0 | broken by | worst |
|---|---|---|---|
| centre 0.0019 | +15.21 | S4 (−112.64), S8 (−533.41) | −533.41 (S8) |
| resident aim 0.0018 | +30.68 | S1–S3, S5–S7, C4, C16 | −1315.16 (C16) |
| half-step 0.00195 | +6.54 | S1–S3, S5–S7, C4, C16 | −1569.05 (C16) |
| far half-step 0.00165 | +6.54 | never | — (rises to +328.4 at C16) |

Broken guard addresses beyond the named controls: 0.001795/0.001805 (the
resident aim's shoulders) and 0.00194/0.001945/0.001955/0.00197 (the half-step's
shoulders) break with their controls under the plus-side pairs; 0.001745/
0.00175/0.001755 and 0.00189/0.00191 break under the 0.001825-aimed pair. All
breaks are DEC-bound, Type-I, with D3n growing with dose (aim at C16: margin
−1315.16, s 1119.2, D3n 26136.1). No configuration is clean: the five
configurations that pass all four convicted (S5, S6, S7, C4, C16) each break
7–11 B0-passing addresses; the k = 4 singles each break 6–7 while flipping only
the smallest debt.

## Mechanism

The aimed delivery is **sufficient**: 1309's aim law holds inside the tiling —
a single k = 16 pair aimed anywhere in the cluster passes all four convicted,
because its aim delivery (+122.700-scale on the bare host) reaches across the
cluster; the four pairs at the tiling's own k = 4 also pass all four. A single
k = 4 pair lifts every convicted margin by ~+25 to +55 but flips only the
smallest debt.

The cover fails on **placement geometry**. A pair's centres sit ±1e-4 from its
aim, so an added pair aimed at a convicted address necessarily puts a group
centre 2e-5–2.5e-5 from a control: pairs aimed at 0.00188/0.001875/0.00187 put
their minus-centre 2–3e-5 below the resident aim (0.0018) and their plus-centre
2–3e-5 above the + half-step (0.00195); the pair aimed at 0.001825 puts its
plus-centre at 0.001925, 2.5e-5 above the test centre. That group's shoulder —
the same wrong-signed DEC delivery 1311 convicted, now the *added* group's —
breaks the control, with a debt that grows with dose (the aim's debt reaches
−1315 at C16, ten times the original shell's worst). This is the mirror image
of the chain's failure: the chain strengthened the resident shoulder at the
address itself; the aimed pair delivers correctly at its aim and exports the
failure to the nearest control. At this spacing (pair half-width 1e-4, tiling
spacing 3e-4) there is no aim point in the cluster whose pair does not land a
group on a control. **The shell is conserved under aimed covers at this
spacing.**

## Adjudication against the registered bars

- **K1p — not met.** No configuration passes all four convicted offsets with
  the centre, aim, half-step and guard reads intact.
- **K2 — its letter is satisfied, its mechanism is not the measured one.** No
  stated placement/dose makes the convicted offsets pass without breaking a
  control — true of all ten cover configurations. But the shell is not
  uncoverable for want of delivery: the delivery exists and is measured. Per
  the plan's pre-stated classification rule (4/4 only with a break → between),
  the landing is **between bars, reported as measured**, and it lands on K2's
  side of the cover question: **there is no cover on the anchor record** —
  the centred third (1299), the two-dose chain (1311) and the aimed pair
  (here) are three for three negative, each for a now-measured reason.
- **K1p's successor is not priced.** A full-column re-tiling under 1310's
  tiling plus aimed covers would export this break to every centre. What a
  cover would need, priced by this measurement and not charged here: an added
  group whose shoulder does not reach a control — a narrower pair geometry
  than the 1e-4 half-width, or a re-spaced tiling. That is a new-construction
  question, not a cover on this record.

## Spend and incidents

Total spend **482 refined of the 3,000 cap** (0 audits of 40, 0 screens of
120,000): ECs 119 (EC-1309 73, EC-1310 6, EC-1311 40, EC-STACK 0) + pose 363
(11 configurations × 33 reads) — exactly the plan's projected total. One
append-only spend file (`p1325_spend.jsonl`), verified as this phase's own
before the first charge; the cap guard read the cumulative file inside
`charge()` before every tranche. Records banked as they completed; both
drivers ran detached under setsid and are resumable. **Incidents: none.**

## What remains

The face column's unpaid remainder is still this shell — now measured at 8 of
33 sampled addresses around pair 82, wrapping both of the pair's groups. No
cover on the anchor record pays it. Any further attack needs a different pair
geometry or spacing (new construction), or accepts the shell as the tiling's
standing remainder.
