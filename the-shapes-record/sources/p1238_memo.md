# Phase 1238 memo — THEOREM LINE (METHODS): THE SANDWICH TIGHTENING, STAGE-0 FORM

**VERDICT: K1p POSITIVE.** Two tightened forms are derived
and banked. (1) The entrywise-quartic (l4) sandwich — the
same single-polynomial form class as 1217's, with the
Frobenius norm replaced by the entrywise l4 sum — cuts the
threshold-ratio gap from 81 to 9 (9 proved sharp in that
class), passes the soundness battery on all 207 banked
blocks with zero violations, and decides 5 of the 10 named
hairline states correctly (3 of the 8 states in the old
gap), none wrongly. (2) The exact polynomial
characterisation — the D condition is exactly the
9-condition conjunction disc − F·m_ij⁴ ≥ 0 over the block
entries — has gap zero, passes the battery with zero
disagreements on all 207 blocks, and decides every
hairline state correctly (10/10 named, 8/8 in the old gap).
K1p's letter (a tightened bound passes the battery and
decides at least half the hairline states, all correctly)
is met by the exact characterisation under both readings
of the test set, and by the l4 pair under the named-set
reading. K2's alternative — that the sharp constant IS
1/81 for this block structure — is decided false. Spend
{0 audits / 0 screens / 207 refined} vs caps
{20 / 40,000 / 8,000}; charge table stated before running
(1 refined per banked block evaluated); no guard
softened; no pickle. Ledger not touched.

## Entry controls — all pass

- **EC-SANDWICH PASS.** 1217's necessary/sufficient pair
  re-evaluated in mp (100-digit) on the 9 banked 1179
  blocks reproduces p1217_stage1.json's banked nec_poly /
  suf_poly values at max relative difference 0.0 (the
  recomputation lands on the banked floats exactly), with
  all soundness signs agreeing. Cross-checks on the same
  blocks: disc from the entry polynomial vs disc from the
  banked eigenvalue gap product agree to ≤ 3.2e-29
  relative; D3n recomputed as disc/s⁴ from the banked
  block entries reproduces the banked D3n to ≤ 5.9e-17
  relative (the 1179 D3n values are float-banked; the
  slice-pool mp-string values reproduce to ≤ 1.0e-30,
  below).
- **EC-HAIRLINE PASS.** The named test set was confirmed
  before the tightened bounds touched it: the (0,0)
  states at L13 (both betas, π/2 and π/4), L14, L17, L18
  (both betas) and 1179's AMP8 — 10 states. Each state's
  true read, recomputed from its banked block entries
  (disc/s⁴ in mp), reproduces the banked D3n at relative
  difference ≤ 1.9e-17 (worst: AMP8, float-banked; the
  slice states ≤ 6.8e-30), and s recomputed as max|m_ij|
  reproduces the banked s (pool: exactly, rel diff 0.0).
  One finding falls out of the control itself: **the L13
  (0,0) states are NOT sandwich-undecided** — the old
  necessary side already reads them as fails
  (nec_old < 0, correctly), exactly as 1233 banked (the
  (0,0) fail at L13 is carried by P_D alone). The
  genuinely sandwich-undecided population is the 8-state
  old-gap set scored in §4.
- **EC-STACK.** sympy 1.14.0, mpmath 1.3.0, working
  precision 100 digits. The discriminant identity
  disc = e1²e2² − 4e2³ − 4e1³e3 − 27e3² + 18e1e2e3 was
  re-verified symbolically in sympy (simplifies to 0
  against sp.discriminant of the characteristic
  polynomial), as in 1217.

## 1. The derivation

Setup (1217's, restated): M is the spatial block at a
point (a real 3×3 matrix, the mixed spatial block of the
adapted-frame SET), s = max_ij |m_ij|, disc(M) the cubic
discriminant of its characteristic polynomial, and the D
condition at the point is

    D3n ≥ F   ⟺   disc(M) ≥ F·s⁴,        F = 1e-8.

1217's sandwich bounds s⁴ by the Frobenius norm:
s⁴ ≤ ||M||_F⁴ ≤ 81·s⁴, giving the necessary condition
disc ≥ F·||M||_F⁴/81 and the sufficient condition
disc ≥ F·||M||_F⁴ — a threshold-ratio gap of 81.

**The l4 tightening.** Let L4(M) = Σ_ij m_ij⁴, the
entrywise l4 sum (a degree-4 polynomial in the entries).
Two counting bounds, each elementary:

- s⁴ ≤ L4 ≤ 9·s⁴: L4 is a sum of 9 terms, each ≤ s⁴,
  and the largest term is s⁴.
- L4 ≤ ||M||_F⁴ ≤ 9·L4: ||M||_F⁴ = (Σ m_ij²)² ≥ Σ m_ij⁴
  = L4, and (Σx_i)² ≤ 9·Σx_i² for x_i = m_ij²
  (Cauchy–Schwarz) gives ||M||_F⁴ ≤ 9·L4.

Hence the tightened pair

    P_nec2(M) = disc(M) − F·L4(M)/9 ≥ 0   (necessary),
    P_suf2(M) = disc(M) − F·L4(M)   ≥ 0   (sufficient),

sound for every real 3×3 block: D3n ≥ F ⇒ disc ≥ F·s⁴ ≥
F·L4/9, and disc ≥ F·L4 ≥ F·s⁴ ⇒ D3n ≥ F. The
threshold-ratio gap is 9, and the new undecided band is
strictly inside the old on every block (the sufficient
threshold falls, F·L4 ≤ F·||M||_F⁴; the necessary
threshold rises, F·L4/9 ≥ F·||M||_F⁴/81). **9 is sharp
in the entrywise-quartic single-Q class**: for any pair
built from Q = Σ c_ij·m_ij⁴ (c_ij ≥ 0) with sufficient
side disc ≥ F·Q and necessary side disc ≥ F·Q/K,
soundness on the single-entry matrices forces c_ij ≥ 1
for every (i,j), and the all-equal matrix forces
K ≥ Σc_ij ≥ 9; c ≡ 1 attains K = 9. So within the form
class of a single disc-vs-quartic pair, the gap cannot
go below 9 — and 1/81 was never the sharp constant.

**The exact characterisation.** The remaining gap is an
artefact of forcing s⁴ into a single norm polynomial.
s⁴ is a finite max of polynomials: s⁴ = max_ij m_ij⁴.
Therefore

    disc(M) ≥ F·s⁴   ⟺   disc(M) − F·m_ij⁴ ≥ 0
                          for all 9 entries (i,j),

a conjunction of 9 polynomial inequalities (degree 6
and degree 4 in the entries), each of the same
disc-vs-a-polynomial form. Necessary and sufficient
coincide; the gap is exactly zero. In the slice's θ
coordinates (block entries exactly quadratic in θ,
1222 stage 0), the conjunction members are polynomials
in θ of degree ≤ 12 (disc) and 8 (m_ij⁴): **the D
condition on a slice is exactly a finite polynomial
system — no sandwich is needed at all.** For an SOS
carve this replaces the single necessary P_D with 9
exact D-conditions, each carrying its own τ multiplier.

**Measured gap.** Threshold ratios: 81 (1217) → 9 (l4)
→ 1 (exact; band width zero). On the 207 banked blocks
the realised norm ratios are far inside the worst
cases: ||M||_F⁴/s⁴ ∈ [1.0000000020, 3.5592] and
L4/s⁴ ∈ [1.0, 1.7860]. The undecided population over
the battery falls 8 (old) → 5 (l4) → 0 (exact).

## 2. The soundness battery (before the hairline test)

All banked blocks from the decided slices: the 1217
nine plus every distinct pool state banked in the
stage-0 raw reads of 1222–1234 (198 states; duplicates
across phases deduped by (centre, beta, angle, θ)) —
207 blocks, each evaluated in mp from its banked
mp-string entries, truth = the banked deciding read
(D3n ≥ F). Results:

- Old sandwich: 0 necessary-side violations, 0
  sufficient-side violations (1217's soundness
  reproduced at full-pool scope); 8 blocks in its gap.
- l4 sandwich: **0 violations on both sides**; 5 blocks
  remain in its (narrower) gap.
- Exact conjunction: **0 disagreements** with the
  banked truth on all 207 blocks.
- Record consistency: D3n recomputed from block entries
  reproduces the banked D3n to ≤ 1.0e-30 relative on
  all 198 pool blocks and ≤ 5.9e-17 on the 9
  float-banked 1179 blocks; no block's sign-vs-F is
  anywhere near the reproduction error.

No candidate bound was killed; both derived forms pass.

## 3. The hairline test

Two scorings, both against the banked true D reads.
(a) The registered named set (10 states: the (0,0)
states at L13/L14/L17/L18 incl. L13 π/4, plus AMP8):
old sandwich decides 3 correctly / 7 in gap; **l4
decides 5 correctly / 5 in gap / 0 wrongly; the exact
conjunction decides 10/10 correctly.** (b) The
old-gap set — every battery block the 1217 sandwich
cannot decide (8 states: AMP8; the (0,0) states at L14
and L17 and L18, both betas; and the L15 β = 1.0 ray
state θ = (1.0, 0.0), the S2 hairline of 1222, a true
D-pass at D3n = 1.214e-8): **l4 decides 3 correctly
(the two L17 (0,0) fails on the necessary side, the L15
ray pass on the sufficient side) / 5 still in gap / 0
wrongly; the exact conjunction decides 8/8 correctly.**
The 5 states the l4 pair leaves are exactly the
single-entry-dominated blocks (L4/s⁴ ∈ [1.0001, 1.0265],
where the l4 band in D3n units is [F·L4/(9s⁴), F·L4/s⁴)
≈ [F/9, F) and the states sit at D3n/F ∈ [0.135, 0.298])
— the anatomy is on the hairline record, state by
state, with each state's deciding conjunct named by
its conj_min value.

## 4. Verdict basis

K1p's letter: a tightened bound passes the soundness
battery AND decides at least half the banked hairline
states, all correctly. The exact characterisation —
an admitted derivation form under the charge ("an
exact polynomial characterisation if one exists at
this block size") — passes the battery with zero
disagreements on 207 blocks and decides 10/10 named
and 8/8 old-gap hairline states, all correctly. The
l4 pair independently passes the battery and meets
the half bar on the named set (5/10), falling short
on the old-gap set (3/8); it is banked as a strict
improvement of the single-polynomial form class with
its sharp constant proved. K2 does not fire: bounds
passing the battery and deciding hairline states
correctly exist, and the sharp constant is 9, not
1/81 — and at the level of the condition itself there
is no gap at all. There is no K1 at stage-0 depth.

## 5. What remains

- **The methods campaign the K1p bar names (priced,
  not charged):** re-run the separations of the slices
  whose class was set by the (0,0) hairline under the
  exact D system — L14 both betas (does-not-separate →
  the (0,0) fail now violates the max-entry conjunct),
  L17 both betas (separates-weakly → completely), L18
  both betas (the D-side uncaught fail now caught). The
  joint condition's D side becomes the 9-member
  conjunction; stage-1 assembly is a re-run of the
  1229/1232/1233 stage-1 machinery per slice at that
  scale (each such phase spent ≈ 3.2k refined, most of
  it construction reads this campaign does not need —
  the fits are banked; the assembly + verification is
  the 1222 stage-1 operation, ~10 refined of reads per
  slice by that phase's accounting). Whether the carve
  certificates strengthen with 9 exact D-conditions in
  place of the one necessary P_D is that campaign's
  question, not this phase's.
- The (0,0) hairline as a point-read matter (the D3n
  sign at mp) is superseded at these centres by the
  exact system, pending the campaign above; the
  frame/spectrum gap on the margin side is untouched
  by this phase and remains as banked.
- BREP stands; no successor candidate arises; the
  cert-side weight trigger is untouched (this is a
  sampled-side D-condition result; it certifies no
  state and defends no member).

## Incidents

- I-1238-1 (record-keeping only): two throwaway
  inspection snippets errored during pre-driver record
  inspection (a TypeError and a KeyError in structure
  walks). Both ran before the charged driver existed,
  carried no charges, and produced nothing the driver
  consumed; the driver was written from the completed
  inspection and ran clean in one pass. No deciding
  read affected.

## Records

p1238_entry_controls.json (EC-SANDWICH rows vs 1217's
banked values, EC-HAIRLINE named-state reproductions,
EC-STACK) · p1238_battery.json (all 207 block rows:
banked vs recomputed s and D3n, both sandwiches'
values, conjunction minimum, gap and violation flags,
norm-ratio columns) · p1238_hairline.json (old-gap and
named-set scores for the old pair, the l4 pair and the
exact conjunction, state by state) · p1238_spend.jsonl
(2 charge lines: 9 + 198 refined).
