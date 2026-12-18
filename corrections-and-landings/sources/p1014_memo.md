# Phase 1014 — THE AXIAL RE-AUDIT: MEMO

Charge: ledger entry 2073, on phase 1005's finding (2)
(incident I-1005-8). Discipline: phase 998's re-audit
discipline (entry 2057) — enumerate the exposed reads,
re-decide each in the corrected instrument, report moves
one by one. Member: 982's native-analytic HD member.
NO ledger append (absolute).

## VERDICT: R1 — NO MOVES

996's Family C conclusion (β > 0, test-field scope:
Killing-energy hypotheses verified, no growing σ
test-field modes) **stands re-decided**. Two independent
grounds, both established below: (i) by data-flow trace,
Family C's deciding route never consumed the axial
extraction at all; (ii) its banked reads, re-run verbatim
through 996's own stage-3 route, reproduce at diff 0.0.
No banked axial spectral value exists anywhere in 996's
record for the correction to move. The axial B1 leg
stays NOT DECIDED (side question, §5). T2, the B3 leg
and the member's audit-set standing were not re-opened
(per the charge) and are untouched.

## 1. The correction, verified on the radial master

`diff_expr` (996 stage 2d, copied verbatim into stage
2d2) computes `sp.diff(expr, r)` — which already
differentiates through the background functions f(r) and
their derivatives by the chain rule — and then adds the
jet chain terms a second time. The correction is
`diff_expr(expr, funcs) = sp.expand(sp.diff(expr, r))`.

Verification on the radial master (stage 1; the charge's
reproduction control — a control, not a decision):

- **Faithful rerun.** Stage 2d's radial elimination
  re-run with the banked (buggy) `diff_expr` reproduces
  the banked coefficient strings **exactly** (a2, a1,
  a_om, a_0 all string-identical to
  `p996_master_coeffs.json['radial']`).
- **The double count, symbolically.** The s″ coefficient
  of `sp.diff(be_expr, r)` alone is already
  B_1 = −c01[s′]/c01[β̂] (simplify-exact); the buggy
  `bep`'s s″ coefficient is exactly 2·B_1; the corrected
  `bep`'s is exactly B_1 (all three by symbolic
  simplify == 0).
- **1005's numbers, reproduced.** At
  r* = 4.2912685899000005: B_1 implied by the banked
  coefficients = **−0.11676333676215155** (1005's value
  to all digits); the corrected/direct value
  −c01_s1/c01_be = **−0.05838166838107577** (1005:
  −0.058381668381075766; agreement to 4e-18, float64
  evaluation roundoff — the symbolic identity above is
  exact). The full move of a2 at r* is the β̂′ channel:
  (a2_banked − a2_corrected)/cB_be1 = B_1 exactly, the
  α′′ channel contributing 0.0 (the box equation carries
  no α′′ jet for it to enter through). a2 at r* moves
  −1.024860410697547 → −0.013573645025648617; a1 moves
  −294.88333195528907 → −326.97345110637167.
- **The clean pair stays clean.** The corrected radial
  a_om and a_0 are string-identical to the banked ones
  (confirming 1005's "a_0/a_om are clean" from the
  corrected side). Corrected grid statistics: a2_min_abs
  = 0.0031054118388359475 (banked 0.0032384403621398272);
  the corrected a2 still has 234 zero crossings on the
  atlas grid — the anatomy that defeated the radial
  instruments is unchanged in character (Family A stays
  not-decided; 1005 closed the radial leg as
  undecidable-at-current-instruments, and nothing here
  re-opens it).

Corrected radial coefficients banked at
`work/p1014_radial_coeffs_corrected.json`.

Entry control EC-1014-1 (run first, before any deciding
work): 996 stage-2f's banked radial coefficient
statistics reproduced through stage 2e/2f's own evaluate
route at rel err 0.0 on all four values (a2_min_abs
0.0032384403621398272; a_om range
[−610.8651775884005, +804.0176970739228]; 234 sign
changes). The pipeline reads the same member.

## 2. The corrected axial extraction

**Stage 2d's axial master** (the only axial master ever
banked; `p996_master_coeffs.json['axial']`): the buggy
rerun reproduces the banked strings exactly, U and V
included. Under the correction, **a2 and a1 move**
(strings differ), **a_om and a_0 are string-identical**,
U/V identical — the same anatomy as the radial master
(the contamination enters only through h1p's h0′/h0′′
channels; the h0 coefficient's ω-split is untouched).
Corrected set banked at
`work/p1014_axial2d_coeffs_corrected.json`. The set was
VOID before any use (I-996-6: the (rφ, tφ) pair is the
Bianchi-dependent constraint, not the wave equation),
and the void is correction-independent: the eliminated
h0 coefficient's ω-power structure is {num 0,2,4,6 /
den 0,2,4,6} under **both** diff versions.

**Stage 2d2's redo** (the θφ master): its output file
`p996_axial_coeffs.json` **was never banked** — absent
on disk, no spend line, no memo use (I-1014-1). Rerun
as banked, it does not complete under **either** diff
version (I-1014-3): eq_(2,3)/X is not θ-free (its own
printed check fails), and its `split_poly` quadratic
assert fires on the eliminated h0 coefficient, whose
ω powers are the odd set {1, 3, 5, 7}; under a
non-asserting split, a2 and a1 still carry ω and every
coefficient still carries θ. No wave-equation master
exists at the end of that code path, with or without
the bug — the failure is structural and identical under
the correction, so the double count is not its cause.
(The absence of the output file is consistent with
this; that is stated as consistency, not as a claim
about 996's runtime history.)

## 3. Enumeration — every banked read that consumed the axial extraction

Contaminated objects: **O1** = stage-2d radial master
{a2, a1}; **O2** = stage-2d axial master {a2, a1};
**O3** = stage-2d2's axial master (never banked, §2).

| # | Banked read | Consumed | Disposition |
|---|---|---|---|
| E1 | Family C deciding reads (996 stage 3; verdict key `familyC_sigma_test_field_beta_gt0`, status decided_clean_test_field_scope): g_tt_max = −0.2834052340971331 at β ∈ {1.0, 1.0625, 1.25}; g_invtt_max = −0.003499273304870261 / −0.0034992192304799104 / −0.003499037356158418; g_invtt_max_range [−0.003499692847827172, −0.003499037356158418]; both sign flags true | **nothing** — stage 3 loads the member spec, p996_lib jets and the rsigma0 reference only; no symbolic coefficient file | NOT EXPOSED by data flow; re-decided anyway (§4): **NO MOVE** |
| E2 | Axial spectral values quoted in 996's record (memo §4, verdict `axial_B1_beta0`) | — | **None exist.** The verdict entry quotes only the stage-2m pencil's shift-pinning; the memo quotes no axial master value. The pencil's coefficients come from stage 2l's jet extraction (`p996_axial_coefs.json`) via coeffs_of — no diff_expr in that chain |
| E3 | O2 itself (stage-2d axial coefficients) | — | VOID pre-use (I-996-6); the only stages that open `p996_master_coeffs.json` (2e, 2f) take `['radial']` only. No consumer exists |
| E4 | (Completeness, radial side) stage-2e SL route; stage-2f master pencil | O1 | Both non-deciding: the SL route is void (I-996-7), the pencil's eigenvalues decided nothing (Family A not-decided). The correction moves O1's values (§1) but no banked decision rested on them |

## 4. Re-decision of Family C (E1)

996's stage 3 was re-run **verbatim** (only its outputs
redirected to this phase; its spend charges routed to
this phase's guarded spend file). Every compared value
reproduces at **diff 0.0**: all four β rows' sup_abs_Rσ,
sup_ratio, argmax locators, g_tt_max, g_tt argmax and
g_invtt_max, and the familyC block (both flags true;
note string identical). In particular the deciding
reads at β ∈ {1.0, 1.0625, 1.25} stand exactly as
banked, on a route that never touched the corrected
coefficients. **Family C's conclusion stands
re-decided: no growing σ test-field modes at β > 0
(test-field scope), on the verified Killing-energy
hypotheses.**

## 5. Side question — the axial B1 leg (ℓ = 2, β = 0)

**Status unchanged: NOT DECIDED.** Two independent
reasons. (i) B1's own deciding route — stage 2l's
unreduced jet extraction plus stage 2m's companion
pencil — never used `diff_expr`, so the correction
cannot move its outcome (shift-pinned at all nine
Arnoldi shifts) through that route. (ii) The corrected
axial master route does not plainly decide it either:
stage 2d's master is the void constraint pair under
both diff versions (§2), and stage 2d2's θφ extraction
does not complete as banked under either version
(I-1014-3), so there is no corrected master spectrum
to decide with. Building one would be a new extraction,
outside this re-audit's bound.

## 6. Incidents

- **I-1014-1:** stage 2d2's output file was never
  banked in 996 (absent on disk; no spend line; no memo
  use). Disposition: the re-audit compares against
  stage 2d's banked axial set (the only one in
  existence) and records stage 2d2's rerun behaviour
  (I-1014-3).
- **I-1014-2:** this phase's stage-3 comparator first
  flagged the argmax locators at diff "1.0" — an
  artefact of comparing in-memory tuples against JSON
  lists. The JSON-to-JSON comparison shows all 24
  compared values identical, locators included. No
  read affected.
- **I-1014-3:** stage 2d2, rerun as banked, does not
  complete under either diff version (θ not eliminated
  from eq_(2,3); split_poly's quadratic assert fires
  on odd ω powers {1,3,5,7}). Structural, not
  bug-caused; identical under the correction.
- **I-1014-4:** stage 2's Part C (grid evaluation of
  the void stage-2d axial a2/a1) was ill-posed and
  abandoned: those coefficients are ω-bearing formal
  expressions, not grid functions, so no numeric move
  exists to report — and none is needed (void,
  unconsumed). Its spend charge never fired. Stage 2's
  results JSON is transcribed from the run's own
  banked log.

## 7. Spend

0 / 100 audits, 42,216 / 80,000 screens, 0 / 8,000
refined — inside caps. One append-only spend file
(`results/p1014_spend.jsonl`), mirrored after every
stage; the cap guard was implemented first and never
fired.

## 8. What this means for the record

The screen programme's state after this re-audit: 989
H1, 988 X1, 990 S1, 995 C1 clean; 996 T2 standing
(never rested on any master spectrum); the σ test-field
leg decided clean at β = 0 (B3, re-verified exactly by
1005) **and at β > 0 (Family C, re-decided here)**; the
radial leg closed-undecidable (1005); axial B1
not-decided, its status now shown to be independent of
the diff_expr defect on both of its routes. The
corrected radial and axial coefficient sets are banked
in this phase's work directory for any successor that
starts from the symbolic coefficients.
