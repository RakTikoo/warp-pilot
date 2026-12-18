# PHASE 1062 — MEMO

THE MARGIN MOTION, RESUMED AT VALID RADII. Charged at
ledger entry 2132 (stage-0 kill-test, Intake-62
discipline). Verdict: **M3** — see `p1062_verdict.md`.
Spend 8,169 / 30,000. This memo carries the incidents
first, then the amendments, then the stage-0 measurements
and the ladder record in full. NO ledger append was made.

Records: `p1062_registration.md` (charge + Amendments
A0/A1/A2), `p1062_algebra.json`, `p1062_controls.json`,
`p1062_measure.json`, `p1062_motion.json` (the per-step
record), `p1062_spend.jsonl`, six persisted candidates
`p1062_cand_it1_{plain,step}_r*.npz`, dust model
`work/p1062_dustmodel.npz`.

---

## INCIDENTS

**I-1062-1 — 1060's candidates are mis-built; its trial-0
anatomy is withdrawn.** (Registered as Amendment A0
before any deciding read of this phase.) 1060's
`Z_of_state(Z, lp['dx'])` treats its second argument as
the window jets; 1060's driver passed the LP displacement
`dx`. On the persisted files, by pure algebra:
`max|Zfile[FREE] − dx| = 0.0` (both radii);
`max|Zfile[FREE] − (X + dx)| = 2.9579171468810994`;
outside-window rows identical to the banked Z. So 1060's
trial-0 sweep read the displacement-as-jets state. Its
reads stand as reads of that state; the anatomy drawn
from them (step-size story; margin over-delivery +4682.7
vs +3041.0; the scale "collapse" to 0.15–5.6%) is
withdrawn as evidence about the LP step. The correctly
constructed ρ = 0.25 candidate's point reads reverse the
anatomy (held errors ≤ 5.99e-3 relative; knot EOM at the
bar, 0.00094–0.001 — not 0.00458). The defect was
invisible at dust knots 30/35 because the banked dust
jets are exactly zero, so dx and X + dx coincide there —
1060's dust reads (0.0618/0.0617) are the correct
candidate's dust reads, and its knot-34 residual
(−0.44238) and margin (−3862.28) are not. 1060's M4 form
stands. This phase decided 1060's persisted t1 file as a
state on disk (rejected at the pre-filter on interval
EOM / knot EOM / held scales / dust; worst margin
−1782.4501819695429 at r = 4.699373941117792; held
ratio−1 {31: −0.99849, 32: −0.92093, 33: −0.97189,
34: −0.99494}; dust 0.048737/0.014194 — identical to the
correct ρ = 0.125 candidate's, per the zero-jets note).

**I-1062-2 — first motion run crashed on an over-strict
assertion; resumed with zero deciding reads lost.** The
driver's construction check demanded
`max|Z[FREE] − X − dx| == 0.0`; the float roundoff of the
subtraction is 1.1102230246251565e-16. The crash occurred
after the persisted-file decide was banked and mirrored,
in pure algebra before any further evaluation — no
screens were lost (the spend file's last line before the
crash is that decide's mirror). The check was re-posed at
roundoff tolerance (≤ 1e-12; a 1060-kind defect reads
~2.96) with every value recorded
(`construction_checks_max_abs` = 1.1102230246251565e-16
across all six candidates), the completed decide was
skipped on resume, and the ladder ran to completion in
the second process. The resumed process's first mirror
carries its import-lineage delta (143 vs the 27-screen
steady pre-check cost) — the I-1060-1 bookkeeping
pattern; no deciding read affected.

**I-1062-3 — algebra script run twice.** The stage-0
algebra script was re-run after patching its
candidate-diagnosis section; the spend file therefore
carries two 55-screen import-lineage lines for it
(cumulative algebra controls 110). The LP solves
themselves are CTR-free in both runs (delta 0, asserted).
Disclosed in `p1062_algebra.json`.

---

## AMENDMENTS (all registered before the first deciding
read they govern)

**A0** — candidate construction: candidates are `X + dx`
on the window rows; every candidate carries the
construction check; 1060's persisted files are decided
only as states. (Above.)

**A1** — the dust pose. The charge's alternative branch,
taken on stage-0 measurement: the linearised dust rows
cannot carry the dust scales at motion scale. Measured:
the gs row is the FD of a norm at its zero — a vector of
column norms, not a linear functional; its predictions
against true reads are 2.4622e-6 (at cap) vs true 0.0618
at ρ = 0.25, and **−0.0507 (negative)** vs true +0.0487
at ρ = 0.125. The step LP therefore drops the gs rows
and carries, per moving dust knot, the three exact
linear-annihilation equalities B_k dx_k = 0 (B_k = the
minscalar map's Jacobian at the current state, FD-stable
at rel dev 0.0 between h = 3e-6·WIDTH and 1e-6·WIDTH)
plus per-coordinate caps |dx_c| ≤ δ_k·shrink_k with
δ_k = sqrt((cap − s0)/(11·Qmax)) (δ_30 = 5.084e-4,
δ_35 = 5.330e-4; Qmax = 0.866 at both knots, carried by
the ψ1 coordinate direction — the minscalar stress is
quadratic in ψ1, its B column vanishes, growth in that
direction is pure quadratic). Every candidate is
dust-pre-checked on true point reads before its deciding
sweep; acceptance never relies on the model. The price
LP (the dual34 series) remains 1059's LP verbatim. In
the event, no candidate failed the pre-check in the A1
form (first round passed at both moving knots at every
radius), so the shrink ladder never fired.

**A2** — the sweep protocol. The deciding sweep runs as
a pre-filter (~762 screens: the 25-point span sweep +
knot point reads + sweep47's sampled layer) and, only
for pre-filter survivors, the located interval reads
(≤ 8,100 budgeted). A pre-filter failure is a true
rejection: its clause values are true reads, and for the
interval clause the located maximum is ≥ the ratio at
any sampled point of the interval (the two evaluation
paths agree bit-exactly, 1055), so a sampled interval
ratio over bar is a located failure. No candidate
survived to the located stage.

---

## STAGE-0 MEASUREMENTS (`p1062_measure.json`)

Correct candidates' knot reads (point strength;
`eval_full` and `point_read` paths agree at max diff
0.0 — the knot scale is exactly the own-jets function):
ρ = 0.25 held ratio−1 {31: +3.86e-4, 32: +1.01e-4,
33: +5.99e-3, 34: +6.93e-5}; ρ = 0.125 {31: +3.86e-4,
32: +1.60e-2, 33: +1.60e-3, 34: +6.93e-5}; max knot EOM
0.00094–0.001 at both radii. Block decomposition (knots
31/34, ρ = 0.25): the scale error is carried by the χ
block of the displacement alone — χ-only moves reproduce
the full scale move to ~1e-8 (knot 31: full
0.4346891522296338 vs χ-only 0.4346891454846277, base
0.43452143599374343; knot 34: full 0.4446634747218393 vs
χ-only 0.4446634639242844); φ/ψ/σ blocks ≤ 6e-9. Knot
31's plain-LP displacement is ρ-independent (norm
0.0668 at ρ = 0.25 and 0.125 — an interior,
equality-determined move), so its +3.86e-4 error does
not shrink with ρ in the plain genus either.

Dust map: D(z) via p994_lib.assemble on the evaluator's
bases path; D0 reproduces the assembly's s0 at diff 0.0
(s0: knot 30 = 5.057161530476546e-16, knot 35 =
5.557376834596078e-16; caps 2.4621969218459916e-06 /
2.705736903201525e-06; knot 29 s0 =
4.957865976206851e-16, cap 2.4138557767447943e-06, never
moves — not in FREE). |B|op = 0.1289 (30) / 0.1287 (35).
Growth scans along the LP directions — knot 30,
ρ = 0.25 direction (|d| = 1.5034): linear part
||B d|| = 0.0112, quadratic coefficient 0.0234, true
0.0618; λ-scan 0.06185 / 0.01425 / 0.004593 / 0.001806 /
0.000797 / 0.000374 at λ = 1…1/32 (small-λ behaviour
linear, ~λ × 0.012). Knot 30, ρ = 0.125 direction
(|d| = 0.9877): linear 0.0502, quadratic 0.0059, true
0.0487. Knot 35 similar (ρ = 0.25: lin 0.0111, quad
0.0235, true 0.0617; its ρ = 0.125 displacement is the
ρ = 0.25 one halved). Even with the linear part killed
exactly, allowable own-norm dust motion is ~0.010–0.020
along LP-like directions and 0.0017 against the worst
probed direction.

## THE LADDER RECORD (from `p1062_motion.json`)

Start: margin −8544.959101912798 at r =
4.697444362855157; price LP at the start reproduces
1059's (t* −5503.98220612782; dual34 +10734.829772525549
abs / +4773.05592090318 rel).

Plain candidates: ρ = 0.125 decided in full (the
corrected trial record): worst margin −6885.401308382556
at r = 4.697444362855157 (sweep47 agrees; n_bad 20,
eom_bad 10, scale_bad True); sampled interval max
1.4565323781760592e-3 (all sectors); max knot EOM
9.999786702545542e-4 (passes, at the bar); held as in
the verdict table; dust fails. ρ = 0.0625 / 0.03125
rejected at the dust pre-check (0.02844335/0.00456371;
0.01340863/0.00179097).

A1 step candidates (one round per radius; dust
pre-check passed at shrink 1.0 every time; true dust
2.06e-10/2.28e-10): displacements at knots 30/35 are
0.000522/0.000547 (the δ caps bind); at knots 31/32/34
identical across radii (0.042107/0.060853/0.050349);
knot 33 halves with ρ (0.976740/0.488370/0.244185). LP
t* = −8532.460318419644 at every radius. True reads:
worst margin −8532.458864560336 (ρ = 0.125) /
−8532.458864560333 (0.0625, 0.03125) — the step delivers
its promised +12.50 essentially exactly; max knot EOM
9.999999997942599e-4; scale_bad False; held and interval
values as in the verdict table. Rejected on interval
EOM (sampled) + held scales at all three radii.

Knot 34: true residual +6.930283260109249e-05 relative
(+3.08e-5 absolute) in the plain candidates,
+6.930283245165647e-05 in every step candidate —
identical across radii and genera; price constant at
the start's dual (no re-assembly was earned).

## WHAT THIS DOES NOT DECIDE

Successively-relinearised motion with re-assembly after
an acceptance (none occurred); corrector-carried scale
rows; other starts/genera/levels. The re-assembly price
(3,616) and the post-acceptance dust re-measure (~800)
were never spent. Unspent budget: 21,831 screens —
returned, not reallocated (the kill-test's question was
answered at every radius).

## FILE INVENTORY

results/: p1062_registration.md, p1062_algebra.json,
p1062_controls.json, p1062_measure.json,
p1062_motion.json, p1062_spend.jsonl, six candidate
npz (all BANKED=False), p1062_verdict.md, this memo.
work/: p1062_lib.py (per-evaluation guard patch),
p1062_algebra.py, p1062_controls.py, p1062_measure.py,
p1062_motion.py, p1062_dustmodel.npz, run logs.
