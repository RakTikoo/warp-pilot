# Phase 1245 — Memo: the s0-windowed fit at 16.1009739290

**Verdict: K1p POSITIVE.** A representable in-window cure landed at the
deciding bars, and the realised-audit debt re-read on the updated record
copy is unchanged from 1241's banked debt (4, all inside the residue
family). The radius closes. Spend {1 audit / 16,480 screens / 862 refined}
against caps {20 / 200,000 / 4,000} — inside on every axis; guards hard
throughout; no pickle. The ledger was not touched; the verdict enters
through the parent.

## Entry controls

- **EC-STACK** banked: python 3.12.3 / mpmath 1.3.0 / numpy 2.5.5 /
  scipy 1.18.1; dps 40 iterate, dps 50 deciding; route = `p1231_mpfit`
  imported verbatim.
- **EC-BANKED PASS.** The barred same-path leg — replay of 1231 stage
  3b's GN (`fit_radius`, GN 60) from the banked field-record z —
  reproduced stage 3b's banked endpoint summaries at **diff 0.0**
  (iterate and dps-50 summaries). The reported cross-path leg: mp
  summary at the banked z vs the field record's f64 reads — dev diff
  2.2e-16; E diffs [8.9e-17, 2.4e-12, 1.01e-02], the E_sigma leg being
  the known f64/mp conditioning gap at this radius, exactly as 1241
  banked it.
- **EC-FIT not run**, per the registration's conditional: the route
  build is identical to 1241's (`p1231_mpfit` verbatim; the new element
  of this phase is the solver's bound, not the route). The disposition
  was banked on the EC record before any solve; EC-BANKED's replay leg
  exercises `fit_radius` verbatim in any case.

## The bound form (stated on the record before the first solve)

**Projection.** Every LM trial point is clamped component-8-wise into
[0.5, 8.0] *before* its rows are evaluated; acceptance (unweighted
max-row decrease) is applied to the projected point's rows; the Broyden
rank-1 update uses the actual step taken; the component-8 FD difference
is backward at the upper bound so the perturbation never leaves the
window. No evaluated point ever had s0 outside the window. The charge
table and this statement were banked in `p1245_entry_controls.json`
before the first charged evaluation of the phase.

## The fit

Two of the seven planned starts ran; the campaign stopped at the first
dps-50-confirmed cure (stage-0 discipline).

- **banked-z** (138 refined, 15 iterations, 21 projections): s0 ran to
  the upper bound and stayed there. The E rows nearly close
  (dps-50: E = [6.06e-04, 4.2e-14, 1.2e-08]) but **DEV binds at
  4.284e-02** — from the banked basin, the window alone does not close
  DEV at this radius.
- **cure-s0-8** (14 refined, 1 iteration, 1 projection): 1241's
  unbounded cured z with s0 set to 8.0. The projected start already read
  max_row 7.40e-08; one LM step landed the cure. **Deciding read
  (dps 50): DEV 8.69e-09; E = [8.3e-14, 3.7e-11, 6.5e-08]** — at the
  deciding bars and at acceptance strength. s0 at the cure: **8.0, the
  window's upper bound is the binding bound**.

The anatomy is the one entry 2424 measured: T_sig (and box_w) scale as
exp(−2·Δs0). At s0 = 43388 the E_sigma row was annihilated outright; at
s0 = 8 the suppression is e^{−16} ≈ 1.1e-7 against an sc_sig carried by
|s2| ≈ 4.62, giving E_sigma = 6.5e-08 — three orders under the bar —
while the DEV rows, which the unbounded cure had already closed in the
other components, move by ~1e-7 relative and stay closed. The untested
middle was real: the cure did not need the unbounded lever, only
s0 ≈ 8 of it.

Not run (named): cure-s0-4, cure-s0-2, banked-s0-8,
cure-perturbed-0.03, banked-perturbed-0.1.

## Representability

The cured z evaluates through the standard f64 route
(`p994_stage3.realised_that`, the 1241 audit route) with all entries
finite: exp(2·s0) = 8,886,110.5; the read is Type-I on the f64 screen
itself (not flagged for mp adjudication), margins nec/wec/dec
+1.9090658, sec +1.0031838, min_margin **+1.003183796915905**.

## Audit (registration step iii)

Route-reproduction sample on the unchanged record: PASS (diff 0.0,
1241's sample and bar). Probe cross-check: ok. Full re-read over all
1,636 radii on the record copy (1241's three representable cures + this
cure substituted): **debt 4, nonresidue 0 — the debt list is identical
to 1241's banked list** (2.55: −1.05e-10; 2.6: −6.88e-12; 2.655765:
−5.63e-11; 30.0: −5.39e-12; all Type-I, residue family). At
16.1009739290 the cured z reads bad = False, min_margin +1.0031838.
Debt unchanged → **the cure banks**.

## What remains

- The updated record's joined-profile clause standing at this radius is
  restated by the cure's deciding read above; a full 1242-form
  joined-profile re-read of the affected knots is the parent's to
  charge (the registration names it as a possible parent charge).
- Radii 2.6 and 2.7156185899 remain open, unchanged (1241's remainders;
  a successor there needs a different mechanism).
- Unchanged remainders: the divergence-constrained CONS construction
  (1231's named, unregistered successor) and the BREP variant (parent
  call).
- Log note (not an incident): the inherited p752 RuntimeWarning appears
  in the drivers' logs, as in every lineage phase; no deciding read is
  affected.

Scope held throughout: one radius of the realisation record; the CONS
joining-form disposition, the continuum refusal and Gate-69 clause (3)
untouched; **982's member and BREP remain NOT FTL-legal at every
outcome of this phase.**
