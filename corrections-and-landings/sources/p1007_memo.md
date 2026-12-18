# Phase 1007 — THE TOR-HD CONSTRUCTION — Memo

**Verdict: D2 — THE CONSTRUCTION IS BOUNDED** in the registered build
family. No member banks. No ledger append (the parent ratifies).

Charge (entry 2065, from 1004's P verdict): build a toroidal HD member in
a jets-carrying form at a chosen q, under the continuum discipline, with
1004's three caveats as deciding lead questions: (i) the winning jets are
bound-pinned at the ±80 search-box edge; (ii) Φ = e^{2σ} boundedness on
the torus unexamined; (iii) the flat-jet allowance falls 57.2× short of
the required |S″| span.

## Registration (summary; full text in work/p1007_registration.md)

q = 2 (R_T = 8.5812371798, ρ_t = 4.2906185899; q=2/q=5 margins in 1004
were indistinguishable, the front-face algebra is q-independent, the
smaller ring is cheaper). h = Σ − ρ_t. Build form: profiles (a, ψ, S, σ)
as quintic Hermite jet splines — the representation's derivatives are the
profile's, exactly (980's discipline). Base = 943's member doorway
profiles transplanted via r = ρ_t + h; perturbations (A, P, D, σ)
supported in |h| ≤ 1.6. Audit: extended form adapted to the torus
(28 φ × h-lattice 0.05, midpoint and irrational-offset families, scopes
β ∈ {0.1363, 1.0}), certificate per E-1007-6. Caps: 180 audits /
85,000 screens / 5,000 refined + 15,500 cert governor. One append-only
spend file, guard first.

## Stage 0 — instrument validation: PASS (as amended)

- Profile engine vs 1004's independent engine at the HD_q2 jets, 28
  points, β ∈ {0, 1}: D3 relative error 1.34e-12, margins 3.05e-12.
- Torus frame construction validated against the frame-free route;
  per-read orthonormality asserted, max error 2.2e-16.
- Certificate soundness: base-host h = 0 cells refused 28/28 at β = 1;
  vacuum-profile cells certified 4/4; zero false certifications across
  all probes.
- On record from stage 0 probes: a σ-only conformal synthetic is
  genuinely bad (min margin −0.004, correctly refused); the spherical
  healthy-region (r = 14.05) transplant is bad on the torus (7/28 at
  h = 0); a profile carrying only the h = 0 jets is bad around h = 0
  (420/441 in its cell at β = 1) — a jet is not a profile. Hence the
  stage-2 solves.

## Stage 1 — lead question (i), the box boundary: RESOLVED, interior

1004's search re-run with |s2|, |da2| ≤ B, verified on all 28 points at
β ∈ {0, 1}: feasible jets at **every** B ∈ {80, 50, 35, 25, 15}. The
found jets sit near (s2, da2) ≈ (−B, +B) with min D3 shrinking as B
shrinks (6.35 → 0.367 → 0.0429 → 0.00535 → 0.000125). The B = 25 jet
(s1 = −2.3164, s2 = −24.9676, da2 = +24.6580, dpsi1 = 0.08409,
da1 = 0.03285) verifies at worst margin **+0.02909**, min D3
**+0.005349**. B = 15 remains feasible (worst margin +0.000293). The
±80 pinning was the D3-maximising objective's artefact, not a property
of the feasible set. This clause does not bind.

## Stage 2 — the pointwise record: feasible everywhere

Pointwise solves at all 19 interior knots, β ∈ {0.1363, 1.0}, 28 φ:

- **Unconstrained march**: 19/19 feasible, worst margins +0.26…+1.18.
  The solver returned essentially the SAME jet vector at 17/19 knots —
  feasible, fat, and nearly h-independent.
- **Φ-boxed march** (stage 2g; |σ′| ≤ 0.5, |σ″| ≤ 15 — the
  Φ-carryable box): 19/19 feasible, 18/19 fat (margin ≥ 0.05,
  D3 ≥ 0.01). Spot probes (2f): h = −0.8 fat-interior (margin +0.311,
  D3 +5272); h = +0.5 and +1.2 fat only at the target floor
  (0.051/0.0100, 0.050/0.0100) — the +h side is thinner under the box.
- **Regularised march** (stage 2h; continuation pulls on
  (σ0, σ″, da2, dp2, ds2)): 19/19 feasible, 9/19 fat.

Posability at jet level is not in doubt at any address, under any of
the three disciplines. The class is posable. What fails is the
realisation.

## The realisation: three builds, three failures at ~90%

Each march's jet field was built into a candidate profile (jet-spline
fit on the pert knots) and dense-audited at dh = 0.025 over |h| ≤ 1.6
(midpoints included — the addresses no solve ever saw):

| candidate | build | bad @ β=0.1363 | bad @ β=1 | min margin | min D3 | Φ range | built |S″| max |
|---|---|---|---|---|---|---|---|
| 1 | unconstrained fit | 3278/3612 | 3287/3612 | −681 | −6.7e11 | [0.369, 2.381] | 401.5 |
| 4 | Φ-boxed fit | 3121/3612 | 3233/3612 | −1719 | −7.6e11 | [0.158, 1.0] | 269.1 |
| 5 | regularised fit | 3083/3612 | 3177/3612 | −874 | −7.6e11 | [0.137, 1.0] | 311.7 |

Two further function-space attempts, in which consistency is automatic
by construction, stalled in the hinge landscape from the zero warm
start: stage 2c (Gaussian-basis coefficients, 72 unknowns; cost
6.08e4 → 5.20e4 in 23 evaluations, xtol exit, first-order optimality
2.7e12) and stage 2d (knot-values cubic splines, 76 unknowns; nfev 22,
cost essentially unmoved; its near-zero candidate reproduces the
unperturbed base host's own failure, 2100/3612 and 2063/3612).

## The anatomy — which lead question binds

**(iii) binds, in its generalised form: the realisation/threading step
itself.** The feasible jet field does not integrate. Its (σ, a)
components are nearly constant across h, but its curvature components —
the ψ″ and S″ perturbations (dp2, ds2) — are near-flat directions of
the pointwise problem: at each address the solver picks their signs
almost freely (dp2 flips −78.8 → +62.5 → −48.5 between adjacent
knots), and the measured consistency defects of the marched fields are
large in exactly those components (P slope defect 75.9–78.8, D slope
defect 103.0, against σ's 19.1–25.7). Every Hermite interpolation of
such data oscillates at full amplitude between knots and crosses the
Type-I boundary there — margins to −1719, D3 to −7.6e11, at ~90% of
dense addresses, while every knot itself is feasible. This is 991/997's
threading obstruction appearing in the TOR-HD class: pointwise fat,
functionally a knife edge — here carried by the curvature components'
sign freedom rather than by branch structure.

**(ii) Φ binds jointly, through the integral.** Even in the Φ-carryable
box, the feasible σ′ field has near-constant mean ≈ −0.45 at every
knot; integrated across the span it drives σ to ≈ −0.99, i.e.
Φ_min = 0.137, below the healthy floor 0.25 (candidates 4 and 5).
Candidate 1's Φ stayed inside [0.25, 4] — Φ alone did not kill it; the
audit did. No single jet violates Φ; the demanded slope field's
integral does.

**(i) does not bind** (stage 1, above).

**(iii) in its narrow S-form is measured, not first-binding.** Built
|S″| maxima (269–401) sit between the flat-jet allowance (177.14) and
the required span (10136.58), and the dense failures are global in
(h, φ), not localised at S″ extremes. The S-debt is present in this
class, as 1004 warned; it is not the face that binds first.

## Clauses E-1007-5, final state

(a) extended audit — NOT REACHED (no candidate passed the dense
audit; the stage-3 audit and path spot check were never run; 0 audits
charged). (b) path — NOT REACHED. (c) certificate — instrument
validated at stage 0; never run on a candidate. (d) Φ — BINDS JOINTLY
(table above). (e) box boundary — RESOLVED, interior. (f)
S-realisation — MEASURED (table above); binds only as generalised
above.

## Reopening condition (structural closure)

A native function-space construction for TOR-HD: collocation on the
(h, φ) grid with jet consistency imposed as equations (the 999/1001
machinery carried to the torus), or an h-continuation integrating the
feasible jet as an ODE with the dense audit inside the loop. Priced at
roughly 2–3× this phase's spend (est. 60,000–85,000 screens), from
997/1001's recorded costs. The standing evidence for the reopening: fat
pointwise feasibility at every address, including under the Φ box.

## Spend

Final: 2,875,287 points = **28,753 screens**; cert_refined 2,535;
audits 0; refined 0. Caps (180 / 85,000 / 5,000 / 15,500) respected.
Audit rounds used: 4 of 4 registered (2b, 2d, 2g, 2h). The spend
file's final line was reconciled against the elementwise maximum over
all 82 lines — equal; no undercount survives (see I-1007-2).

## Incidents (on the face)

- **I-1007-1**: the first stage-2 run was SIGTERM'd at 742 s before its
  first spend mirror; its in-memory charges were lost. A reconstruction
  estimate of 150,000 points was charged with its basis stated on the
  spend line (wall time at measured batch throughput; immaterial
  against the cap under any plausible value).
- **I-1007-2**: stage 2b was launched while the stage-2 process was
  still finishing (the spend lib loads counts at import; two charging
  processes overlapped briefly). Final reconciliation (above) shows no
  corruption in the totals.
- **I-1007-3**: stage 2e's first launch crashed instantly on a wrong
  module interface (it referenced a helper that does not exist in
  p1007_stage2); rewritten against solve_at with patched bounds and
  relaunched.
- **I-1007-4**: stage 2c's first launch was killed by my own decision
  within minutes (max_nfev = 18 was smaller than one 73-evaluation
  Jacobian); relaunched with a corrected budget and sample. The
  corrected run's xtol stall is a result and is reported as such.
- **I-1007-5**: a pkill pattern matched my own shell once (the exec
  session took the SIGTERM; the target was confirmed stopped
  separately). A service restart later killed stage 2h mid-march;
  per-knot checkpointing limited the loss to the in-flight knot, and
  the march resumed from banked solves.
- **I-1007-6**: stage 2h's try-selection kept the FATTEST jet at each
  knot, which at several knots reselected the incoherent 2g jet over
  the pulled one (the D-slope consistency defect is bit-identical to
  2g's, 103.03). The regularisation test is therefore weaker than
  designed; it is reported as run, not as intended.
- **I-1007-7** (stage 0): EC-A/EC-D's first "failures" were tolerance
  artefacts (an absolute 1e-9 bar against 1004's relative form; NaN
  margins at non-Type-I points) and passed on the NaN-aware re-read at
  ~1e-12; compose_from_jets initially returned an undefined variable
  (fixed; the jets-route regression then passed at 1.9e-55). The
  member builder's RuntimeWarning about log of negative values comes
  from phase752's lib — pre-existing lineage noise, not a 1007 defect.

## Files

- work/p1007_registration.md — the registration (E-1007-1..7) and its
  amendments.
- work/p1007_lib.py, p1007_cert.py — the instrument.
- work/p1007_stage1.py … p1007_stage2h.py — stage scripts.
- results/p1007_stage0_summary.json, p1007_stage1.json,
  p1007_stage2_solves.json, p1007_stage2e.json, p1007_stage2f.json,
  p1007_stage2g_solves.json, p1007_stage2g.json,
  p1007_stage2h_solves.json, p1007_stage2h.json — stage records.
- results/p1007_member_candidate{,2,3,4,5}.json — the five built
  candidates, all failed; retained as the realisation record.
- results/p1007_spend.jsonl — the append-only spend file (82 lines +
  closure line).
- results/p1007_verdict.json — the verdict record.
