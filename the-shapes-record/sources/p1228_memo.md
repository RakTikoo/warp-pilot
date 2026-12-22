# Phase 1228 memo — THEOREM LINE: THE OFF-SLICE EXTENSION

**VERDICT: K1 PASS.** The 1222/1224 machinery
carries to all five new slices, complete on
every one. **The component structure transfers
exactly**: every That component is again
quadratic in θ on every new slice (worst mp
least-squares residual 5.08124e-12 across all
five — the same T00 float-jet rounding floor as
the original slice), at β = 0.5 and β = 0.75 on
both centres and, for slice B, off the π/2
plane at π/4. **The joint condition separates
completely on every new slice** (each slice's
pool: every pass satisfies every P_i, every
fail violates at least one, and P_sec alone is
violated at every fail), with per-slice
frame/spectrum gaps of 4.99e-6 … 1.73e-5 — at
or below the original slice's 3.13e-5 worst
case. **The carve decides all 80 boxes**: 48
EXCLUDED with independently verified Gram-28
certificates (worst Gram min eigenvalue
−2.25e-07 against the −1e-5 tolerance; worst
identity relative residual 1.90e-10 against
1e-4; every excluded box's centre read back
fresh as a true FAIL), and 32 NOT EXCLUDED,
every one with a named TRUE PASS obstruction
on true reads (22 banked-pool, 10
grid-confirmed) — no box carried on solver
outcomes, and Gram 45, though validated on the
machinery control, was never needed. The
angle-sensitivity control is clean: at L15,
β = 1.0, the π/4 slice is identical in kind to
the banked π/2 slice on every axis (see §3).
All certificates are solver-strength statements
about each slice's joint polynomial system,
never proofs. Spend {0 audits / 0 screens /
114 refined} vs caps {20 / 60,000 / 8,000} and
stage-0 sub-cap {6 / 20,000 / 2,000} — inside
on every axis; no guard softened; no pickle.
Ledger not touched.

## Entry controls — all pass

- **EC-STACK PASS.** cvxpy 1.10.0 / scs 3.4.0 /
  clarabel 0.11.1 import in the phase venv; the
  native-route interfaces (p1224_sdp's
  solve_scs_native / solve_clarabel_native,
  p1224_carve_lib's verification) import-tested;
  SDPB absent (no binary on PATH).
- **EC-JOINT PASS.** 1222's joint condition
  re-verified on the original 44 banked states
  (exact rational coefficients, mp at dps 50):
  10 pass / 34 fail, non-vacuous, separating,
  P_sec violated at 34/34, zero violated-set
  mismatches; max relative difference against
  the banked values 4.58e-08 (the banked
  print-rounding scale, as in 1224).
- **EC-CARVE PASS.** The banked 1222 exclusion
  of L15 box 5 (β = 1.0) reproduced at Gram 28
  through the cvxpy route: the certificate
  verifies independently at the registered
  tolerances, and the fresh centre read through
  this phase's generalised read route
  reproduces 1222's banked FAIL at diff 0.0 on
  both min margin (−3.607697039802651) and D3n
  (0.441993085648). Charged 1 refined to the
  stage-0 sub-cap.
- **NATIVE-CONTROL PASS.** The same box-5
  exclusion reproduced through the native
  sparse route at Gram 28 by both solvers
  (SCS-native and Clarabel-native certificates
  independently verified) — the route required
  at Gram 45 (I-1224-2) was validated before
  any Gram-45 attempt, as registered. (No
  Gram-45 attempt was in the event needed.)

## 1. Stage 0 — the structure transfers; the pools

Per slice, 11 fresh full-That reads at the
registered slice points (55 refined in total),
which are also the slice's state pool — the
same construction that generated the original
pool (banked write sets and segment/ray states
at the 11 points), priced at 1222's rate of
1 refined per read and banked before any
carve. Quadratic adjudication by 1222's rule
(bar: max relative residual ≤ 1e-9): **all ten
components quadratic on all five slices**,
worst relative residual per slice 5.08122e-12
… 5.08124e-12 — in every case T00 at the
float-jet rounding floor, every other
component ≤ ~1e-15, the out-of-plane column
identically zero even at π/4 (the read point
stays in the z = 0 plane, so the decoupling is
the same symmetry, now verified off the
banked plane's angle). The structure is a
per-slice fact, and it held on all five.

Pool censuses (11 states per slice, the 1222
label rule): L15 β0.5: 2 PASS / 9 FAIL; L15
β0.75: 2/9; L16 β0.5: 3/8; L16 β0.75: 3/8; L15
β1.0 π/4: 2/9. The passes are the ray points
(1, 0) and (2, 0) on every slice, plus the
interior point (1.7, 0.35) on both L16 slices
— the same pass anatomy as the original
slices at β ∈ {1.0, 0.1363}. No pool is
one-sided.

## 2. Stage 1 — the joint condition on each slice

Assembled per slice by 1222's construction
unchanged (exact degree-12 discriminant P_D —
degree 12, 91 terms on every slice — and the
quadratic margin side), verified against the
slice's pool:

| slice | census | separation | P_sec at fails | max frame/spectrum gap |
|---|---|---|---|---|
| L15 β0.5 π/2 | 2P/9F | separates-completely | 9/9 | 4.99e-6 |
| L15 β0.75 π/2 | 2P/9F | separates-completely | 9/9 | 1.13e-5 |
| L16 β0.5 π/2 | 3P/8F | separates-completely | 8/8 | 7.58e-6 |
| L16 β0.75 π/2 | 3P/8F | separates-completely | 8/8 | 1.73e-5 |
| L15 β1.0 π/4 | 2P/9F | separates-completely | 9/9 | 1.00e-5 |

On every slice the joint condition is
non-vacuous and every failure violates at
least one condition; as on the original
slice, P_D alone separates nothing and the
margin side does the separating, with P_sec
violated at every fail. The frame/spectrum
gap — the margin side's largest disagreement
with the spectral margins on the pool — is
re-measured per slice (rightmost column) and
carried as the scope note: all five values
sit at or below the original slice's 3.13e-5
worst case. (The first stage-1 run evaluated
permuted fit coefficients and reported
does-not-separate with gaps of O(1–10); that
run was invalid, was caught by the
discrepancy measurement itself, and was
regenerated after the refit — incident
I-1228-1, below. No carve or verdict rested
on it.)

## 3. Slice B — the angle-sensitivity control

Slice B is L15 at β = 1.0 with the read point
at angle π/4 instead of the banked π/2 (the
angle was named on the stage-0 record before
the reads). Against the original L15 β = 1.0
π/2 slice it is **identical in kind on every
axis**: components exactly quadratic at the
same 5.08e-12 floor; pool labels identical
(passes at (1, 0), (2, 0) only); joint
condition separates completely (P_sec at 9/9
fails); frame/spectrum gap 1.00e-5, the same
scale as on-plane; carve pattern identical
(boxes 5–16 excluded at Gram 28, boxes 1–4
on the ray-pass obstructions); and the centre
read-backs agree with the π/2 reads to ~1e-7
relative (e.g. box 5 centre min margin
−3.6077 at both angles). The adapted-frame
margin side is therefore **not a π/2-plane
artefact** at this centre and β: the frame
the route builds rotates with the read point,
and its component conditions keep their
spectral agreement off the plane. One angle
at one centre/β is a control, not a survey —
the statement is scoped to it.

## 4. Stage 2 — the carve (80 boxes)

Decision order, stated on the carve record
before the run and resting on 1224's
established fact (a box containing, or whose
closure contains, a pass admits no sound
certificate at any degree): (1) banked-pool
obstruction; (2) grid obstruction — a 9×9
grid over the closed box, any all-conditions-
≥ 0 point confirmed in mp from the exact
rational coefficients, then classified by a
fresh true read; (3) Gram-28 attempts
(SCS-native, then Clarabel-native); (4)
Gram-45 attempts, native route only; (5)
centre-read fallback. Every Gram-28 exclusion
below was produced by SCS-native on the first
attempt and verified independently; solver
CPU per attempt is in the carve record
(0.7–41 s at Gram 28).

- **L15 slices (β0.5, β0.75, and β1.0 π/4) —
  12 EXCLUDED / 4 NOT EXCLUDED each**, the
  original L15 pattern exactly: boxes 5–16
  excluded at Gram 28 (all μ ≥ 0.25); boxes
  1–4 not excluded on the ray-pass
  obstructions ((1, 0) in the closures of
  boxes 1–2, (2, 0) in the closures of boxes
  3–4, banked true reads of this slice's
  pool).
- **L16 slices (β0.5, β0.75) — 6 EXCLUDED /
  10 NOT EXCLUDED each**: boxes 5, 9, 10, 13,
  14, 15 excluded at Gram 28 — the original
  L16 Gram-28 set. Boxes 1–4 on the ray-pass
  obstructions; box 7 on the pool's interior
  pass (1.7, 0.35). Boxes 6, 8, 11, 12, 16 on
  **grid-confirmed TRUE PASS obstructions** —
  fresh true reads at the named points pass
  the slice centre conditions (both betas;
  β = 0.5 values quoted, β = 0.75 in the
  carve record and in agreement at ~1e-7):
  box 6 at (1.5, 0.25), min margin +0.0274,
  D3n 0.0632; box 8 at (2.5, 0.34375),
  +1.1095, D3n 0.4258; box 11 at (2.0, 0.5),
  +0.0547, D3n 0.2527; box 12 at (2.5, 0.5),
  +0.7143, D3n 0.5073; box 16 at (2.5, 0.75),
  +0.0819, D3n 0.5684. At those points the mp
  polynomial values and the true spectral
  margins agree to ~1e-8 (e.g. box 11:
  P_sec +0.054690635 against the true sec
  margin +0.054690629).

Two cross-slice facts are worth banking.
First, **box 11's obstruction point (2.0, 0.5)
is the same true pass 1224 banked** at
β ∈ {1.0, 0.1363} (min margin +0.0546906
there, +0.05469063/+0.05469060 here) — the
pass is a β-stable feature of the L16 slice,
not a per-β accident. Second, **box 16
changes kind with β**: at β ∈ {1.0, 0.1363}
it was excludable (1224, at Gram 45), while
at β ∈ {0.5, 0.75} it contains the (2.5,
0.75) true pass and is unexcludable at any
degree — the feasible island reaches box 16
at the intermediate betas. The carve's
per-β statements stand separately, as
registered; nothing here averages them.

Totals: **48 boxes excluded with verified
certificates, 32 not excluded with named true
pass obstructions, 0 carried undecided.**
Centre read-backs: all 48 excluded boxes'
centres read back as true FAILs (shallowest
min margin −1.2236, L16 box 15, both new
betas — the same value as on the original
slices). The 58 stage-2 refined are exactly
48 read-backs + 10 confirming reads.

Scope, stated plainly (as registered): the
certificates are solver-strength statements
about each slice's joint polynomial system —
whose D side is the exact discriminant
condition and whose margin side is the
adapted-frame component system, verified to
agree in sign with the spectral margins at
every pool state of every new slice
(discrepancies in §2). They are not proofs,
not spectral-margin statements, and they live
on the (λ, μ) slices at the named centres,
betas and angles.

## 5. Verdict basis

K1 requires the extension complete on all
five new slices — per-slice joint condition
assembled and verified with separation stated
exactly, and every box of every new slice
decided (excluded with a verified
certificate, or a named pass obstruction).
All five slices are complete (§1–§2) and all
80 boxes are decided (§4), with the
not-excluded side decided in its strongest
form throughout: a banked or freshly read
TRUE pass inside the box or its closure,
named with its read values. K1p is subsumed.
**Verdict: K1 PASS.**

## 6. What remains

- **The map's extent.** The programme now
  holds decided 16-box carves on nine
  slice-instances: L15/L16 × β ∈ {0.1363,
  0.5, 0.75, 1.0} at π/2, plus L15 β = 1.0 at
  π/4. Still off the map: other centres (the
  deciding cells' full scope is a larger
  object, unpriced here), angles beyond the
  single π/4 control, and β outside the swept
  set. This phase's rates price a further
  4-slice set at 44 refined of reads plus
  solver CPU now measured at Gram 28 on the
  native route (0.7–41 s per box; no Gram-45
  attempts were needed here, so 1224's
  29–298 s/box Gram-45 measure stands as the
  escalation price).
- **The frame/spectrum gap** stands as a
  scope note, now measured on nine
  slice-instances (worst 3.13e-5, the
  original slice's S2 states; 4.99e-6 …
  1.73e-5 on the new slices, ~1e-8 at the
  grid-confirmed pass points). Closing it
  (an eigenframe-parametrised slice) or
  carrying it as a stated tolerance in the
  certificates remains open, as in 1222.
- **The SDPB route** is moot for these
  slices (Gram 28 sufficed everywhere;
  Gram 45 validated but unused) and remains
  unpriced.
- The pose-side analogue at the offset block
  (the registration's carried remainder) is
  untouched.
- The cert-side weight question: this phase
  banks slice certificates and new slice
  point passes on five slices; as in 1222
  and 1224, whether any of these are the
  passes that reopen it is the parent's
  call, flagged here, not claimed.
- BRED3-HDN-4's recount/acceptance guard
  remains UNREAD (carried open item since
  1186; this phase did not touch it).
- BREP stands; no successor candidate arises
  from this phase.

## Incidents

- I-1228-1: the stage-0 script's least-squares
  design enumerated the quadratic basis as
  [1, μ, μ², λ, λμ, λ²] against the declared
  [1, λ, μ, λ², λμ, μ²], so the banked fit
  coefficients were permuted relative to
  their basis labels. The fits themselves
  were correct (least-squares residuals are
  basis-order-invariant; the quadratic
  adjudication, the raw reads, the labels
  and the censuses were never affected).
  Stage 1's first run evaluated the permuted
  coefficients and reported does-not-separate
  with frame/spectrum gaps of O(1–10) —
  caught by that discrepancy measurement
  (the raw-read gaps are ≤ ~1e-5) before any
  carve or verdict rested on it. Repair: the
  fits were recomputed from the banked raw
  reads with 1222's basis order
  (p1228_refit.py, uncharged; residuals
  reproduce the recorded values exactly), the
  stage-0 script's design was corrected, and
  stage 1 was regenerated. The incident is
  recorded on both stage records.
- I-1228-2: inherited p752 RuntimeWarning in
  the reads (standing, as I-1222-2 /
  I-1224-3; no deciding read affected — the
  EC-CARVE centre read reproduced the banked
  values at diff 0.0 with the warning
  present).
- I-1228-3 (orchestration note): the first
  stage-2 launch's shell was terminated by
  its exec wrapper after the first slice's
  carve had completed and banked; the
  re-launch's resume logic skipped all 16
  decided boxes and no read was charged
  twice (the spend file's 114 refined
  decompose exactly as 1 EC + 55 stage-0 +
  48 read-backs + 10 confirming reads).

## Records

p1228_entry_controls.json (EC-STACK, EC-JOINT,
EC-CARVE, NATIVE-CONTROL) · p1228_stage0_
<slice>.json ×5 (adjudication rule stated
before the reads, all 55 full-That reads,
pool labels and censuses, per-component mp
fits and residuals, the I-1228-1 refit note)
· p1228_stage1_<slice>.json ×5 (closed-form
P_D and margin polynomials with rational
coefficients, the 11-state verification
tables, separation classifications,
frame-vs-spectrum discrepancies) ·
p1228_stage2_carve.json (certificate form and
tolerances, decision order, per-box attempts
with exact solver outcomes and CPU, the 48
banked Gram certificates, centre read-backs,
grid diagnostics with mp polynomial values
and confirming true reads) ·
p1228_spend.jsonl · p1228_verdict.json.
Work scripts: p1228_lib.py, p1228_mach.py,
p1228_ec.py, p1228_stage0.py, p1228_refit.py,
p1228_stage1.py, p1228_stage2.py,
p1228_verdict.py (phase1228/work/).
