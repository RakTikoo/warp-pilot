# Phase 1142 — The full route (C): the m-leg certificate over 1129's whole TD record

**Verdict: F2** — refusals beyond the last interval: **all twelve
intervals refuse**, and almost every refusal is a *proven* break (a
negative margin sample or a non-Type-I point inside the cell), not a
bound artefact. The last interval is not the only dirty one; the
flight is dirty from t = 0, in every interval, at radii the flight's
own audit grid never samples. The grid record's weakness is
systemic, and its mechanism is now named: the path is built from
narrow writes solved at their centres, the audit radii *are* the
write centres, and between centres the field is unsolved and badly
broken. Spend: **1 audit / 50 screens / 55,000 refined** against caps
10 / 20,000 / 55,000 (band 41,148; controls 327; needle
confirmation 21; tier-2 tranche 13,504 — the tranche consumed the
remainder and stopped at the guard, as registered).

## 1. Controls (stage 0, all before tier-1 spend)

All three controls reproduced at **diff 0.0** through the copied
1140 code path on this phase's superset surface S1
(`p1142_controls.json`):

- **C3 superset licence** — 1129's u = 0.8943375672974064 slice
  reproduced on S1: debt_f64, tierM_nonvac, min_mm, n_points all
  diff 0.0 (1 audit / 50 screens).
- **C1 the catch point** — (t = 195.97547045430818,
  r = 24.3906185899, θ = π/2): min_margin exactly
  −0.009541050750214988, Type-I, diff 0.0.
- **C2 the kill-test cells** — 1140's interval-A r0 column (8
  cells): per cell, per leg, (sampled, B, certified) identical to
  `p1140_cellsA_r0.json` at diff 0.0, both legs, B = +inf comparing
  equal where banked.

The instrument that ran the full record is therefore 1140's
instrument, bit-for-bit on every control the charge named.

## 2. The band record (tier 1, complete: 1,152/1,152 cells)

Per interval: 96 cells (2 t-halves × 12 r-cells over
r ∈ [24.0, 24.6] at dr = 0.05 × 4 θ-cells). "Refuse" = the cell's
m leg does not certify. Classes: SAMPLED_NEGATIVE (a margin sample
< 0 inside the cell), UNDEFINED (a sample/stencil point is
non-Type-I, B = +inf), BOUND_ONLY (samples positive, bound too
large). Negative / non-Type-I point counts are deduplicated across
cells by exact (t, r, θ).

| interval | certify | refuse | classes (SN / UND / BO) | neg pts | non-Type-I pts | min sampled_m |
|---|---|---|---|---|---|---|
| 1 | 64 | 32 | 16 / 16 / 0 | 45 | 144 | −3.0032989568955233 |
| 2 | 64 | 32 | 16 / 16 / 0 | 45 | 144 | −9.08743 |
| 3 | 64 | 32 | 16 / 16 / 0 | 45 | 144 | −12.4371 |
| 4 | 64 | 32 | 16 / 16 / 0 | 45 | 172 | −16.0899 |
| 5 | 64 | 32 | 14 / 18 / 0 | 45 | 193 | −25.2516 |
| 6 | 64 | 32 | 12 / 20 / 0 | 45 | 197 | −33.19668152839854 |
| 7 | 64 | 32 | 12 / 20 / 0 | 45 | 197 | −35.3256 |
| 8 | 64 | 32 | 8 / 24 / 0 | 61 | 232 | −35.8689 |
| 9 | 64 | 32 | 4 / 28 / 0 | 65 | 295 | −35.8702 |
| 10 | 64 | 32 | 4 / 28 / 0 | 65 | 319 | −35.8711 |
| 11 | 48 | 48 | 4 / 44 / 0 | 81 | 580 | −35.85907216987016 |
| 12 | 24 | 72 | 4 / 64 / 4 | 117 | 968 | −35.86261865831765 |

(Full per-interval values in `p1142_verdict.json`; per-cell
records + anatomies in `p1142_band_I01.json` … `I12.json`.)

Band totals: **440 of 1,152 cells refuse; 704 deduplicated
negative-margin points; 3,585 deduplicated non-Type-I points;
only 4 BOUND_ONLY cells in the entire record** (all in interval
12). The refusals are the field, not the bound. Attaining-leg
census over the 704 negative points: **DEC 682, SEC 22** — the
breaks are overwhelmingly DEC breaks. The D leg's refusal lines
(72–81 per interval of 96 cells) are recorded per cell as
registered; they decide nothing.

## 3. The anatomy — where the locus rides

**Intervals 1–10 have an identical refusal footprint:** r-columns
r03–r06, i.e. r ∈ [24.15, 24.40], all four θ-cells, both t-halves —
32 cells. Interval 11 widens to r ∈ [24.10, 24.45] (48 cells);
interval 12 refuses across nearly the whole band (72 cells,
r ∈ [24.0, 24.55] touched).

**The core defect is a radial needle at r = 24.25.** In interval
1, all 45 negative points sit at exactly r = 24.25 — every sampled
θ (9 values), every sampled t-plane (5) — with margins
−0.303 … −3.003, DEC-attaining. The non-Type-I points form the
needle's shoulders at the stencil radii around it
(r ∈ {24.18125, 24.2125, 24.21875, 24.2375, 24.3125, 24.31875} in
interval 1): the field leaves the Type-I class in a shell around
r ≈ 24.2–24.3 and is Type-I-but-all-margins-negative at its core.
The needle deepens monotonically with β: deepest point per
interval −3.00 (β = 1.0066) → −9.09 → −12.44 → −16.09 → −25.25 →
−33.20 → −35.33 → −35.87, saturating near −35.87 through
interval 11, and interval 12's deepest point reaches
**−85.17292897772438** (t = 207.22020221838744 — the centre
t-plane of the interval's second half — r = 24.45, θ = 0, DEC;
all four margins negative: nec −39.42, wec −41.59, sec −39.42,
dec −85.17). The negative radii spread with β: r = 24.25 only
(intervals 1–7) → {24.25, 24.275, 24.30} (8) → {24.15 … 24.35}
(11) → {24.15 … 24.50} (12). The locus is a radial structure
centred on the write cluster at 24.24–24.27 that widens and
deepens as the morph ramps — it is present at **slice planes and
centre planes alike**; it is not a between-slices phenomenon in
t at all. It is a between-*radii* phenomenon: the Tier D audit
radii near the needle are 24.2406185899 and 24.250973929
(spacing ≈ 0.0104 / 0.0247 to the neighbouring ladder radii);
r = 24.25 is not an audit radius, and no slice read ever sampled
it.

**The needle is the path's own field — confirmed, and the
premise it corrects.** At t = 0 the schedule's jets are exactly
(β, β̇, β̈) = (1.0, 0, 0), so the flight's initial state can be
read three ways (`p1142_confirm.json`): the band run's flight
read at (24.25, π/2) gives min_margin −0.3032085733349221 (all
four margins negative: nec −0.1469, wec −0.1470, sec −0.1469,
dec −0.3032); a frozen-jets TD read on an independently built
table reproduces it at diff 0.0; **the steady route (987's
that_mp987, dps 50, an independent builder path) reads the
member CLEAN at the same point: +1.6339111831975653e-06.** The
routes disagree at the needle by 0.303 — and agree at
24.2656185899 to 2.2e-20 (1140's V3 bars), because the write
segment there, (b0, b1) = (1.0167, 1.0667), is inactive at
β = 1.0. The resolution is in the path's segments: the morph
writes near the needle (centres 24.2156185899, 24.2406185899,
24.250973929; width 0.006; large jets, |j1| up to ~2.9,
|j2| up to ~80) have segments (0.97, 1.02), (0.985, 1.035),
(0.995, 1.045) — at β = 1.0 they are already ramped to
amp ≈ 0.648 / 0.216 / 0.028. **The path's β = 1.0 state is not
982's member at these radii** — it is the member plus the
partially-ramped writes whose segments straddle 1.0. 1140's V3
premise ("at β = 1.0 the path state is 982's member") held at
its four validation radii and fails at the needle; that is a
scope correction to 1140's record, surfaced here, and it does
not touch 1140's kill-test verdict (its intervals were read on
the flight's own surface throughout). At their centres the
writes do their job — the path state's frozen margins at the
centres are +0.0416 (24.2406185899) and +0.00597 (24.250973929)
against the member's ~+1.6e-6 — but their flanks are unsolved:
frozen reads at θ = π/2 give non-Type-I at r = 24.245,
−1.0283707760935947 at r = 24.255, and −0.3032 at r = 24.25
itself. The path is a comb in r exactly as the member is a comb
in its certificate cells: solved at the points it was solved
at, broken between them.

**Answer to the charge's deciding question:** the last interval
is *not* the only dirty one, and the dirt is not local to it.
1129's flight carries a DEC needle at r ≈ 24.25 from its first
instant; the needle is invisible to the flight's own grid
because the grid's radii coincide with the write centres the
path was solved on. The 1140 catch on interval 12 (the
−0.00954 dip at 24.3906185899) is a separate, shallower feature
of the same record — the certificate's band cells also refuse
interval 12 on 72 of 96 cells, with the needle complex spread
across the full band width by then.

## 4. Tier 2 (off-band tranche, as registered)

379 of 3,168 registered cells ran before the cap guard stopped
the tranche at exactly 55,000 refined (guard stop before cell
T2_I03_r26.0000_q1): ring 1 (shoulders) complete — 240 cells,
238 certify, 2 refuse; ring 2 partial — 139 cells, 135 certify,
4 refuse; ring 3 (deep interior) not run. **All 6 tier-2
refusals are bound-only hairlines** (sampled_m > 0: the
r = 27.6 dust-class windows at sampled_m ≈ 7.29e-09 vs
B_m ≈ 7.45e-09, and the band-edge cells at r = 24.6 in
interval 12 at sampled_m ≈ 1.34e-06 vs B_m ≈ 1.49e-06) — no
proven off-band break in the tranche run. The 2,789 unrun cells
are listed by id in `p1142_verdict.json` — a stated gap. The
full tier-2 product reprices at ≈ 130,000 refined (at the
measured ≈ 35.6/cell tranche rate); the full-record form (band
+ tier 2) at ≈ 171,000 refined. Tier 2 decided nothing, as
registered.

## 5. Incidents (on the face of the record)

1. The needle-confirmation driver's first run died on the pj
   `radius_index` assert at r = 24.245 (not an S1 table radius)
   after charging 7 refined; no record was banked from that run.
   Fixed by adding the scan radii {24.245, 24.255} to the
   confirmation table (jets at a table radius are independent
   of the table's other radii); the rerun re-charged its evals
   (14) and the spend file counts both runs (confirm stage
   total 21 refined). The deciding reads are unaffected —
   the frozen value at (24.25, π/2) agrees with the band run's
   S1 read at diff 0.0 across the two independently built
   tables.
2. The spend plumbing difference vs p1140_lib (flock-ed
   last-line cumulative for the 4-worker parallel form) is
   declared in the registration §1 and in the lib's header;
   the deciding code is byte-identical to 1140's after the
   rename, verified at setup by diff.
3. Execution form: VM-parallel (4 workers), not the pool —
   the pool was reachable but its warp-pilot tree lacks every
   phase directory this instrument needs (verified by listing);
   the reasoning and the fallback are stated in registration
   §6. Wall time: band ≈ 37 min over 3 waves of 4; tier 2
   ≈ 25 min single-process.
4. 1140's V3 premise correction (§3) is this phase's
   finding about a prior record, filed here and in
   `p1142_confirm.json`; 1140's own verdicts do not depend
   on the premise beyond its four validation radii.

## 6. Deliverables

`p1142_registration.md` (pre-registered: decomposition,
controls, bars, verdicts, de-scope/gap terms),
`p1142_controls.json` (C3/C1/C2 at diff 0.0),
`p1142_band_I01.json` … `p1142_band_I12.json` (1,152 cell
records with per-refusal anatomies), `p1142_confirm.json`
(the three-route needle reads), `p1142_tier2.json` (the
tranche record), `p1142_verdict.json`, `p1142_spend.jsonl`
(one append-only file; genesis → controls → band →
confirmation → tier 2 → this verdict's mirror). Drivers in
`phase1142/work/` (p1142_lib.py — 1140's code path with the
declared plumbing difference; p1142_cells.py; p1142_surf.py;
p1142_stage0.py; p1142_band.py; p1142_tier2.py;
p1142_confirm.py; p1142_verdict.py). No ledger append made.
