# Phase 1224 memo — THEOREM LINE: THE STUBBORN-BOX CARVE AT GRAM 45

**VERDICT: K1 PASS.** Every one of the six
box-instances left undecided by 1222 is now
DECIDED. **Box 16, at both betas, is EXCLUDED**
at Gram 45 — SCS certificates verified
independently of the solver (Gram min
eigenvalues −2.47e-07 / −2.46e-07 against the
−1e-5 tolerance; identity relative residuals
3.24e-10 / 3.65e-10 against 1e-4), both
re-verifying with τ_D := 0 exactly, and both
box centres read back fresh as true FAILs
(min margin −0.5640 at both betas). **Boxes 11
and 12, at both betas, are UNEXCLUDABLE, and
the obstruction is exhibited, not inferred:**
box 12's own centre (2.25, 0.625) is a banked
TRUE PASS of the slice centre conditions (min
margin +0.0683, D3n 0.3948, both betas), and
box 11's closure corner (2.0, 0.5) is a banked
TRUE PASS (min margin +0.0547, D3n 0.2527,
both betas) as well as a pass of the joint
polynomial system — no sound SOS/Farkas
certificate can exclude a box that contains
(or whose closure contains) a pass, at any
degree. NOT EXCLUDED is never reported as
feasible; boxes 11/12 are reported as
containing passes, the opposite claim, on
banked reads. With this phase, **the 64-box
carve of the 1222 slice is fully decided: 38
boxes excluded with verified certificates
(36 by 1222 at Gram 28, 2 here at Gram 45),
26 not excluded, every one carrying a named
pass obstruction on the record.** Spend
{0 audits / 0 screens / 9 refined} vs caps
{10 / 5,000 / 1,000} and stage-0 sub-cap
{4 / 2,000 / 400} — inside on every axis; no
guard softened; no pickle. Ledger not touched.

## Entry controls — all pass

- **EC-INSTALL PASS.** cvxpy 1.10.0 / scs
  3.4.0 / clarabel 0.11.1 import in the phase
  venv; SDPB absent (no binary on PATH), as
  in 1222.
- **EC-JOINT PASS.** 1222's joint condition
  re-verified on the 44 banked slice states
  (exact rational coefficients, mp at dps
  50): 10 pass / 34 fail, non-vacuous,
  separating, P_sec violated at 34/34, zero
  violated-set mismatches against the banked
  record; max relative difference against the
  banked (8-significant-digit) values
  4.58e-08, the banked print-rounding scale.
- **EC-CARVE PASS.** The banked 1222
  exclusion of L15 box 5 (β = 1.0) reproduced
  at Gram 28 with the installed stack: the
  certificate verifies independently at the
  registered tolerances, and the fresh centre
  read reproduces 1222's banked FAIL exactly
  (min margin −3.607697039802651 and D3n
  0.441993085648, both at diff 0.0).

## Machinery — the native route (I-1224-1/2)

The cvxpy front-end that drove 1222's carve
could not run Gram 45 in this cell: the first
carve run died with an environment restart
(I-1224-1), and the relaunched cvxpy route
was **OOM-killed** — confirmed by a
foreground probe (Linux OOM kill during the
first SCS solve; cvxpy's canonicalisation of
the thirteen PSD blocks exhausts the shared
memory limit). The carve was therefore
re-posed through the **native sparse
interfaces of the same solvers** (SCS 3.4.0,
Clarabel 0.11.1; `p1224_sdp.py` assembles the
identical certificate problem — same form,
same settings, same tolerances, same
independent verification — as a sparse conic
program). Two convention facts were pinned
empirically before the route was trusted:
SCS reads the PSD vector in lower-triangle
svec order and Clarabel in **upper-triangle**
order, both with √2 off-diagonal scaling
(`p1224_convention_test.py`); an early
Clarabel control failure (identity residual
5e-15 with Gram min eigenvalue −1.69) was
traced to permuting the problem's columns
into Clarabel's order but not its slack
rows, and fixed. The route was then
validated on a **machinery control**: the
Gram-28 L15 box-5 exclusion reproduces
through both native solvers with
independently verified certificates (SCS:
min eigenvalue −4.04e-08, rel residual
1.49e-11; Clarabel: −2.20e-09, 6.71e-10).
Only then did Gram-45 attempts run.

## The six instances

Attempts per instance, in order: SCS (eps
1e-7, max_iters 50000 — 1222's settings);
Clarabel (defaults); SCS tightened (eps
1e-8, max_iters 100000). A box is EXCLUDED
only on an independently verified
certificate. Per-attempt records, with
solver statuses stated exactly, are in
`p1224_carve.json`.

**Box 16 (λ ∈ [2.0, 2.5], μ ∈ [0.75, 1.0]) —
EXCLUDED at both betas.** β = 1.0: the first
SCS attempt returned "solved (inaccurate —
reached max_iters)", and its Grams verify
(min eigenvalue −2.4658750475419966e-07,
identity rel residual 3.244763346899049e-10)
— the independent verification, not the
solver's status flag, is the standard, as
registered. β = 0.1363: SCS "solved" outright
(min eigenvalue −2.460839208480217e-07, rel
residual 3.6541691894598216e-10). Both
certificates have τ_D at zero to solver
precision (−9.27e-12 / −7.95e-11 returned)
and **re-verify with τ_D := 0 exactly** (rel
residuals 3.246e-10 / 3.668e-10): the
exclusion is carried by σ0 and the
margin/box multipliers alone, with no P_D
contribution. Required centre read-backs:
both centres (2.25, 0.875) read back as true
FAILs (min margin −0.5639919504421249 /
−0.5639918538765563, sec binding) — the
carve and the true reads agree.

**Box 12 (λ ∈ [2.0, 2.5], μ ∈ [0.5, 0.75]) —
NOT EXCLUDED; decided unexcludable.** All
three attempts failed to produce a verified
certificate at both betas (SCS "infeasible
(inaccurate — reached max_iters)" twice per
beta; Clarabel "InsufficientProgress", its
returned Grams failing verification:
min eigenvalues −8.81e-05 / −4.53e-02,
identity rel residuals 9.27e-04 / 4.49e-01).
The diagnostic centre read then showed why:
**the true state at the box's own centre
(2.25, 0.625) PASSES** — Type-I, min margin
+0.06831967495036112 (β = 1.0) /
+0.06831977097003337 (β = 0.1363), D3n
0.39477561734 / 0.394775625693. A box
containing a pass admits no sound exclusion
certificate at any degree; the solvers'
failure was the correct answer. (The
polynomial diagnostic concurs: max
normalised joint slack +0.1856 at the
corner (2.5, 0.5).)

**Box 11 (λ ∈ [1.5, 2.0], μ ∈ [0.5, 0.75]) —
NOT EXCLUDED; decided unexcludable.** All
three attempts failed at both betas (SCS
"infeasible (inaccurate)" twice per beta;
Clarabel "InsufficientProgress", Grams
failing verification: min eigenvalues
−1.78e-03 / −1.04e-04, rel residuals
3.24e-02 / 1.06e-03). The centre (1.75,
0.625) reads as a true FAIL (min margin
−0.5913, sec binding, both betas), but the
polynomial diagnostic found the joint
conditions **all positive at the box's
closure corner (2.0, 0.5)** (normalised
slack +0.01421; unnormalised P_D +4.1426,
P_sec +0.054691), and the charged true read
at that corner confirms it: **(2.0, 0.5) is
a TRUE PASS** — Type-I, min margin
+0.05469056120981737 (β = 1.0) /
+0.05469065021319107 (β = 0.1363), D3n
0.252687636533 / 0.252687643938. The
polynomial and spectral values at the
corner agree to ~1e-7 (P_sec +0.054691 vs
true sec margin +0.0546906), far inside
1222's 3.13e-5 worst-case frame/spectrum
gap. With a pass in the closure, the Farkas
SDP is infeasible at every SOS degree;
SCS's infeasible claims are consistent with
this account but are not its basis. No
degree escalation is priced for boxes 11
or 12: none can succeed.

**Corollary on the record (not a
re-decision):** (2.0, 0.5) and (2.5, 0.5)
also lie in the closure of L16 box 8, which
1222 left NOT EXCLUDED with the
bordering-pass anatomy; this phase's banked
passes strengthen box 8's account to a
closure pass. Box 8's outcome on 1222's
record is unchanged (NOT EXCLUDED).

**New banked passes.** (2.25, 0.625) and
(2.0, 0.5), at both betas, are true passes
of the slice centre conditions at points
not among the 44 banked states. They are
slice centre-point statements (true adapted
frame, θ = π/2), not member statements, and
are banked as such in `p1224_verdict.json`.

## Verdict basis

K1 requires every one of the six instances
DECIDED — excluded with an independently
verified certificate, or unexcludability
given a structural account on the record (a
banked pass inside or adjacent, named; or
the degree boundary stated with the next
degree priced). Box 16 meets the first form
at both betas; boxes 11 and 12 meet the
second form in its strongest version at
both betas — a banked TRUE pass inside
(box 12) or in the closure (box 11), named
with its read values. No instance is left
resting on a solver failure or a degree
boundary. K1p is subsumed. **Verdict:
K1 PASS.** All certificates remain
solver-strength statements about the joint
polynomial system (exact degree-12 D
discriminant; adapted-frame margin side),
on the (λ, μ) slice at L16, two betas,
θ = π/2 — not proofs, and not
spectral-margin statements (the frame/
spectrum gap ≤ 3.13e-5 measured by 1222
stands as the scope note; at this phase's
two new pass points the measured agreement
is ~1e-7).

## What remains

- **The stubborn-box question is closed.**
  No Gram-66 carve is priced: the only boxes
  it could have addressed are decided —
  box 16 excluded at Gram 45, boxes 11/12
  unexcludable at any degree. The SDPB route
  is likewise moot for this slice (it would
  only re-decide box 16 faster).
- **Off the slice** (unchanged remainder,
  repriced with this phase's rates): the
  joint condition and carve extend per
  4-slice set at 44 refined of reads (1222's
  rate) plus solver CPU now measured at
  Gram 45 — SCS attempts ran 29–298 s per
  box at this degree on this cell, and the
  native sparse route is required (the
  cvxpy front-end OOMs at Gram 45 here).
- **The frame/spectrum gap** on the margin
  side (1222's remainder) stands as a scope
  note; this phase adds two points where
  the agreement is ~1e-7, but the 3.13e-5
  S2 worst case is not closed.
- The pose-side analogue at the offset
  block (the registration's carried
  remainder) is untouched.
- The cert-side weight question is
  untouched by this phase (no new cert-side
  passes of states; the two new passes are
  slice centre-condition passes, flagged
  for the parent, not claimed as the
  reopening trigger).
- BRED3-HDN-4's recount/acceptance guard
  remains UNREAD (carried open item since
  1186; this phase did not touch it).
- BREP stands; no successor candidate
  arises from this phase.

## Incidents

- I-1224-1: the first carve run (cvxpy
  route) died with an environment restart
  before any solver attempt completed; its
  banked record held only the header and
  one box skeleton (0 attempts), and it
  made no charges.
- I-1224-2: the cvxpy front-end was
  OOM-killed at Gram 45 (foreground probe:
  Linux OOM kill during the first SCS
  solve). Route changed to the native
  sparse interfaces of the same solvers and
  validated on the Gram-28 machinery
  control; the Clarabel svec-order and
  slack-row permutation defects found and
  fixed on the way are recorded in the
  carve record's incident note.
- I-1224-3: inherited p752 RuntimeWarning
  in the true reads (standing, as
  I-1222-2; no deciding read affected).

## Records

p1224_entry_controls.json (EC-INSTALL,
EC-JOINT, EC-CARVE) · p1224_carve.json
(certificate form and solver route, per-box
attempts with exact solver outcomes, the
two banked Gram-45 certificates with Gram
matrices, centre reads, structural
diagnostics and accounts, τ_D-clip
re-verifications) · p1224_structural.json
(corner polynomial values and true reads,
τ_D-clip re-verifications) ·
p1224_spend.jsonl · p1224_verdict.json.
Work scripts: p1224_lib.py, p1224_ec.py,
p1224_carve_lib.py, p1224_sdp.py,
p1224_convention_test.py, p1224_control28.py,
p1224_carve45.py, p1224_structural.py,
p1224_verdict.py (phase1224/work/).
