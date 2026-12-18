# Phase 990 — THE SOURCE-IMAGE SCREEN — FINAL MEMO (completion)

Charge: ledger entry 2045 (the eliminative-screen rule, Intake 52).
Partial landing: S3 at entry 2049 (15 of 26 radii decided; the run
was killed by a runtime restart and closed as a partial). **This
memo is the completion, executed by the repaired route the parent
selected at entry 2049. It supersedes the S3 partial memo, which
stays on file as `p990_memo_s3partial.md` (verdict preserved as
`p990_verdict_s3partial.json`).** NO ledger append (the parent
writes the verdict).

Subject: 982's HD member at rest (β = 0), point pt = (r, 0, 0),
T_req := `that_mp987(build_member(), 0, pt)` at dps 50. Per radius,
in order: (a) span test per sector and combined; (b) staged solves
— ξ-scalar alone (analytic Jacobian), then the joint Tier-M solve
(85 variables); (c) residual anatomy + exact f(R) preimage.
Registered verdicts: **S1** IN IMAGE at all tested radii (scope
named) / **S2** OUT OF IMAGE (radii + missing directions named) /
**S3** INCOMPLETE (remainder priced). Registration:
`work/p990_registration.md` (amendments A-990-1/2/3 on its face —
the relative-first bar_in; the S2 span-concurrence clause).

## VERDICT: S1 — IN IMAGE AT ALL TESTED RADII

**All 26 registered radii are IN the Tier-M image, constructively.
Zero radii are OUT. The combined span test has rank 10 and
distance 0.0 at every one of the 26 radii — there is no missing
linear direction anywhere in the registered set.** Tier F (f(R))
was never needed for any verdict. Scope of the claim, exactly as
registered: *pointwise 1-jet image membership at β = 0* (see
Limits). Three radii are IN at reduced precision, named on the
face (below). Four radii — the two charged float64-unresolved
radii and two further radii that landed in the same class during
the completion — are decided at mp precision with exact floors on
the record (below). The ξ-scalar remains the workhorse (8 of the
partial run's 13 INs by ξ alone; the rung matters at band edges).

Nothing is eliminated by this screen. The source question for
982's member, at this screen's scope, is answered in the member's
favour at every registered radius.

## THE COMPLETION — what was done

The charge's three items, by the repaired route:

1. **The repaired instrument** (`work/p990_lib2.py`): (i) an
   **in-run cap guard** — the completion's spend is accounted
   separately in the same append-only `p990_spend.jsonl` (stage
   prefix `completion:`), totals are read from the cumulative
   FILE, and every stage projects banked + in-flight counters
   against the fresh caps (150 / 120,000 / 12,000) and raises
   before any over-cap work (the I-990-3 lesson, implemented as
   charged); (ii) the **analytic-Jacobian joint solve** — exact
   Jacobians from the already-computed quadratic tiles for the
   ξ / minimal-scalar / Proca / Dirac sectors, finite differences
   retained only for the two ΔT maps (χ, σ) whose Jacobians are
   not tile-exact. Per-radius joint cost fell from 44,779–62,345
   screens (as-run) to ~1,800–7,300. **Entry controls, all PASS**
   (`results/p990_completion_controls.json`): three banked floors
   of the partial run reproduced by the repaired instrument as
   SAME-PATH reproductions at **diff 0.0** — doorway:4.2906185899
   ξ-alone 3.3306690738754696e-16; band_left:12.5906185899 joint
   1.965384777667667e-14; thin_sec:2.5906185899 joint
   8.044490281608269e-16; tile exactness ~3e-16 relative across all
   six sector maps; analytic Jacobians vs FD ~6e-10 relative (the
   FD's own error scale); the cap-guard logic test passes (raises
   on a synthetic over-cap projection, spends nothing).
2. **The 11 untested radii decided** (stage R,
   `work/p990_stage_radii.py`, banked per radius in
   `results/p990_completion_partial.json`): 2 VACUUM (trivially
   IN), 5 IN by the joint solve, 1 IN by ξ alone, 3 IN at reduced
   precision (named), and 2 landing in the float64-stall class and
   passed to item 3's instrument (next item). One of the 2 charged
   unresolved radii (thin_sec:2.55) also fell to the repaired f64
   instrument directly (joint floor 6.70e-16 ≤ bar_in 1e-15) — and
   was still carried through the mp escalation as charged.
3. **The mp-precision escalation** (`work/p990_mp.py`,
   `work/p990_mp2.py`, `work/p990_stage_mp.py`; banked in
   `results/p990_mp_partial.json`, decompositions in
   `results/p990_mp_decomp.json`): dps-50 transcriptions of the
   four algebraic sector maps (exact tiles in mp), and of the two
   ΔT maps through an mp transcription of the sound route's own
   derivs/Einstein chain; hybrid Gauss–Newton (algebraic sectors
   exact via tiles; χ/σ through an affine model re-linearised
   between rounds); **the deciding read at every candidate is an
   EXACT mp evaluation of the full Tier-M map — never the affine
   model**; IN bar at exact floor ≤ 1e-28. Charged radii: 2.55
   and R_NUC. Extensions, named here on the face: the anchor
   neighbour 24.1656185899 and R_STAR (4.5156185899) landed in the
   identical float64-unresolved class in stage R (span rank 10 /
   dist 0.0, joint floors above their reduced bars) and were
   escalated on the same instrument, charged radii first, under
   the same 2,000-refined sub-cap. **Instrument verification
   (before any deciding use):** algebraic transcriptions vs their
   float64 sources, worst relative diff 2.2e-16; the derivs chain
   reproduces `that_mp987`'s T̂ at **diff 0.0** at all four
   escalated radii after the I-990-5 fix; the mp χ/σ maps vs their
   float64 definitions ~1e-20; shared radius-independent tiles
   (minimal scalar, Proca) vs direct evaluation at diff 0.0.
   Dirac tiles were never needed at any radius.

## THE FOUR MP DECISIONS (exact floors, dps 50)

| radius | variant (ξ, Proca m) | exact floor | rounds |
|---|---|---|---|
| thin_sec:2.55 | (1, 0.5) | 3.93e-29 | 1 |
| anchor:24.2156185899 (R_NUC) | (1/6, 0.5) | 5.99e-39 | 2 |
| spread:4.5156185899 (R_STAR) | (1/6, 0.5) | 4.52e-42 | 2 |
| anchor:24.1656185899 | (1/6, 0.5) | 4.49e-44 | 2 |

All four are **IN**. At all four achievers the **Proca and Dirac
jets are exactly zero** — the solutions are carried by the
ξ-scalar, the minimal scalar, χ and σ alone (decompositions in
`p990_mp_decomp.json`; the decomposition re-evaluations reproduce
the banked floors to summation order at mp scale). R_NUC's
float64 history is worth one line: the partial run stalled at
1.57e-14, the completion's stage R at 4.12e-14 (a different local
minimum), the incumbent regeneration at variant (1/6, 0.5) reached
4.64e-15 — still above bar_in — and the mp solve closed it at
6.0e-39. The stall was the float64 evaluation-noise scale of the
sector maps, exactly as the partial memo diagnosed; nothing about
the radius is out of the image.

## FINAL PER-RADIUS TABLE (26 radii)

| radius | final verdict | floor / route |
|---|---|---|
| doorway:4.2906185899 | IN-M | ξ alone 3.3e-16 |
| doorway:4.300973929 | IN-M | ξ alone 4.4e-16 |
| doorway:4.6906185899 | IN-M | ξ alone 2.2e-16 |
| band_left:12.5906185899 | IN-M | joint 1.97e-14 |
| band_left:12.650973929 | IN-M | ξ alone 5.3e-16 |
| band_right:15.9406185899 | IN-M | ξ alone (ξ=1) 4.4e-15 |
| band_right:16.0406185899 | IN-M | joint 1.1e-14 |
| cf_17p4:17.4156185899 | IN-M | ξ alone 2.2e-16 |
| cf_17p4:17.6656185899 | IN-M | ξ alone 2.2e-16 |
| deep:1.950973929 | IN-M | ξ alone 4.4e-16 |
| thin_sec:2.5906185899 | IN-M | joint 8.0e-16 |
| thin_sec:2.60 | IN-M | joint 9.9e-16 |
| thin_sec:2.655765 | IN-M | joint 2.8e-16 |
| thin_sec:2.55 | IN-M (mp) | exact 3.93e-29 (f64 joint 6.7e-16) |
| anchor:24.2156185899 | IN-M (mp) | exact 5.99e-39 |
| anchor:24.1656185899 | IN-M (mp) | exact 4.49e-44 |
| anchor:24.2656185899 | IN-M AT REDUCED PRECISION (named) | joint 1.85e-15 vs bar 1e-15, reduced bar 5.48e-15 |
| spread:0.9906185899 | VACUUM (trivially IN) | — |
| spread:1.000973929 | VACUUM (trivially IN) | — |
| spread:4.5156185899 (R_STAR) | IN-M (mp) | exact 4.52e-42 |
| spread:7.0 | IN-M AT REDUCED PRECISION (named) | joint 8.13e-15 vs reduced bar 2.28e-14 |
| spread:10.25 | IN-M | joint 1.05e-14 |
| spread:13.75 | IN-M | ξ alone 1.4e-14 (rel. bar 2.6e-14) |
| spread:19.878048780487802 | IN-M | joint 5.98e-15 |
| spread:22.0 | IN-M AT REDUCED PRECISION (named) | joint 3.02e-15 vs reduced bar 2.15e-14 |
| spread:30.0 | IN-M | joint 3.4e-20 |

As-built σ diagnostic (partial run, standing): the member's own σ
sector carries the entire SET at the doorway, band_left centre,
both cf radii and the deep radius; it is exactly zero at the zone
edges, the whole thin-SEC family and the anchor.

## SPEND

Partial run (on its own memo's face): 15 audits / 388,954 screens
/ 52 refined — screens over the 120,000 cap (I-990-3).
**Completion (this memo): 13 audits / 80,400 screens / 940 refined
against fresh caps 150 / 120,000 / 12,000 — all inside.** The mp
escalation proper used **896 refined of its 2,000 sub-cap**; the
decomposition record-repair added 44. Per-stage lines are in
`p990_spend.jsonl` under the `completion:` prefix; the file's
completion totals read back exactly {13, 80400, 940}. One
accounting disclosure: the aborted first mp-stage run (I-990-5)
spent ≈30 refined and a few hundred screens on verification
before its assert stopped it; that process ended before its first
mirror line, so those amounts are disclosed here rather than in
the file. No deciding read in either run was truncated by a cap.

## INCIDENTS

I-990-1..I-990-4 stand as recorded on the partial memo (the
banked thin-SEC Tier-M value not reproducible at the 1.7e-15
level — EC-990-1 re-posed as a comparison, no deciding fact
moved; the f64 cross-route divergences the mp route decides;
the as-run overspend; the p633 import collision).

**I-990-5 (completion; the verification stage earning its
keep).** The completion's first mp-stage run was stopped by its
own verification assert before any deciding use: the mp χ/σ maps
disagreed with their float64 definitions at R_NUC (2.6e-4 /
3.8e-4 vs the 1e-9 bar), and the derivs chain differed from
`that_mp987` by 1.2e-2 there (agreement at 2.55 was 1.1e-12 —
the slip is invisible where the jets vanish). Root cause: a
parenthesisation slip in my mp transcription of the direction-
tensor derivative dT in `p990_mp2.mp_derivs` — the /r division
bound only to the second numerator term. Localised by exposing
the reference's own dg/d2 in a diagnostic copy and diffing
entrywise (6 dg and 20 d2 mismatches, all in psi-weighted
entries; the mismatch arithmetic matched the slip exactly).
Fixed, and the repaired chain re-verified at **diff 0.0** against
the reference derivs and T̂ at three radii before the stage was
relaunched. The float64 sector maps were never affected (they
run through the lineage's own `metric_jets980`). Spend of the
aborted run: see Spend.

**I-990-6 (completion; a label, corrected on the face).** Stage
R's records for the three float64-stall radii (R_NUC,
24.1656185899, R_STAR) carry the stage-1 script's form label
'OUT-M (solves + span anatomy)'. Under the registration's S2
clause an OUT requires span concurrence; the span test at all
three has rank 10 and distance 0.0, so **no OUT was ever decided
at those radii** — they were float64-UNRESOLVED, and all three
are now decided IN by the mp escalation. The labels stand in the
banked stage records for auditability; the final verdicts in
`p990_screen.json` (`final_verdict` per radius) govern.

## LIMITS (unchanged from the registration)

IN at a radius is pointwise 1-jet image membership at β = 0. It
does not produce a global field configuration, does not check
that the pointwise supplies satisfy their own field equations or
conservation law across radii, and does not ask whether one f(R)
germ serves all radii (839's refusal face — moot here, Tier F
unneeded). The Dirac sector enters Tier M in free-jet
(auxiliary) form; strengthening the partial record on this point:
at the four hardest radii the banked achievers use no Dirac (and
no Proca) at all, and no radius in the screen is IN by Dirac
alone. The screen eliminates nothing; per the entry-2045 rule it
banks as the member's screen record and re-runs cheaply on any
successor member.

## FILES

Final: `results/p990_screen.json` (all 26 radii, merged records,
mp overlays, completion section), `results/p990_verdict.json`
(S1). Preserved partials: `p990_screen_partial.json`,
`p990_memo_s3partial.md`, `p990_verdict_s3partial.json`.
Completion records: `p990_completion_controls.json`,
`p990_completion_partial.json`, `p990_mp_partial.json`,
`p990_mp_decomp.json`, `p990_spend.jsonl`, stage logs.
Instruments: `work/p990_lib2.py` (cap guard + analytic-Jacobian
solve), `work/p990_mp.py` / `work/p990_mp2.py` (mp sector maps
and the derivs/Einstein chain, I-990-5 fixed),
`work/p990_stage_radii.py`, `work/p990_stage_mp.py`,
`work/p990_mp_decomp.py`, `work/p990_assemble.py`.
Sound routes only throughout (`that_mp987` / the p900
instrument); the retired routes were used nowhere.

DESK: NO DATA CONTACT.
