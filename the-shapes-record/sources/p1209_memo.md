# Phase 1209 — The supply-genus valley realisation
# scoping at β = 0 — K2 FAIL (stopped at the entry control)

Object: valley V2 (24.2178685899) of BRED3-HDN-4,
supply genus (994 assemble-form) at β = 0.
Registration: p1209_registration.md (filed before
spend). Entry controls: p1209_entry_controls.json.
Verdict: p1209_verdict.json.

## Verdict in one paragraph

The phase never reached the valley. Its first
entry control, EC-994A — the registered STOP
control requiring the 994 assemble-form's banked
verification to reproduce at diff 0.0 — failed at
one component of one knot: DEV reproduces exactly
at all three control knots and the EOM ratios
reproduce exactly at two, but at R_NUC
(24.2156185899) the recomputed E_over_sc differs
from the field record's banked value by
2.524e-29 absolute. Per the charge and the
registration (§5, §8), the phase stopped at the
control: EC-TRANSPLANT and EC-CELLS did not run,
no knot was solved, and the verdict is K2 FAIL
on the stop-control limb. The supply-genus
question at V2 is therefore NOT decided — it is
not even posed yet at this address. The anatomy
below shows the failure is a record-path artefact
at the 1e-29 level, not evidence against the
assemble form; the remedy is a re-registration
decision for the parent, named at the end.

## The control, and what it found

EC-994A re-assembles at three banked 994 knots
(doorway 4.2906185899, band_left 12.5906185899,
R_NUC 24.2156185899) from
p994_field_record.json's jets, through
p994_lib.assemble / eom_residuals on 994's own
member, in p994_stage2.py's deciding form:

- doorway: dev diff 0.0, E diff 0.0 — PASS.
- band_left: dev diff 0.0, E diff 0.0 — PASS.
- R_NUC: dev diff 0.0, E diff 2.524e-29 — FAIL
  at the registered bar (diff 0.0).

## Anatomy of the 2.524e-29

Established by read-only inspection of the
banked records and code (no evaluations run):

1. The field record's z at R_NUC is bit-identical
   to phase994 stage-1's banked z (the strong+
   polish record), and its E_over_sc_stage2 is
   bit-identical to p994_stage2.json's E_over_sc
   at that radius. The banked record is
   self-consistent.
2. p994_stage2.py did NOT feed the raw stage-1 z
   to eom_residuals. It built the Hermite
   profiles from the stage-1 records and fed
   H.jets11_at(profs, r) — the interpolant's
   jets evaluated at the knot. In exact
   arithmetic those equal the raw jets; in
   floating point the quintic Hermite evaluation
   returns them with ulp-level differences.
3. E_sig at R_NUC is a cancellation residue
   (banked 1.172352460743617e-13). Two ulps of
   that component are 2.8e-29 — the observed
   2.524e-29 is exactly the path difference
   between evaluating the EOM at the raw jets
   and at the Hermite-evaluated jets. DEV, an
   O(1e-7–1e-11) quantity with no such
   cancellation, reproduces at 0.0 everywhere,
   as do both EOM vectors at the other two
   knots (whose residues are not cancelled to
   the same depth).

So the assemble form itself is verified in
every particular the control could reach: its
DEV clause — the clause that carries the
scoping question — reproduces bit-exactly at
all three knots through an independent
driver. What failed is the letter of a bar
set at diff 0.0 across two different
evaluation paths of the same record (raw jets
vs Hermite-evaluated jets), at a magnitude
fourteen orders below the EOM bar (1e-3) and
far below any deciding scale in the line.
994's own registration anticipated this class:
its EC-994-3 (mp achiever) was registered as
"a comparison at mp summation-order scale",
not diff 0.0, for exactly this reason.

The bar is NOT amended here. Registrations in
this programme are not relaxed after the
number is seen (the standing discipline,
applied e.g. at 1193's centre-value gate);
the coordinator reports the stop and the
parent adjudicates the re-registration.

## Spend

{0 audits / 33 screens / 0 refined} vs caps
{20 / 40,000 / 8,000}; stage-0 sub-cap
{6 / 15,000 / 4,000} — inside every axis.
The 33 screens are the EC-994A assemblies
(3 knots, harvested from p994_lib.CTR by
delta and charged through the phase guard).
No other evaluation of any kind was run.

## Incidents

- I-1209-1: the EC-994A bar miss above. The
  control did its job as registered; the
  phase stopped. No deciding read of this
  phase exists, so none is affected.
- I-1209-2: inherited p752 RuntimeWarning
  (standing; no deciding read affected).

## The anchor line's state, and what remains

Unchanged by this phase (nothing was read at
the valley): placed carriers decided in every
form (1181–1194, 1205), the centre-constrained
solve feasible at point strength and refused
at cell strength (1196/1197), the
hard-constrained form certified infeasible on
the unsplit background with the centre D leg
named as binder (1204 J3), the profile-genus
realisation closed at its knots (1206). BREP
stands; BRED3-HDN-4's recount/acceptance
guard remains UNREAD, as it has since 1186.

Priced, not run:

- PARENT'S ADJUDICATION (no spend): re-register
  EC-994A in one of two forms and re-run this
  phase's charge as written — (a) evaluate the
  control through stage 2's own path
  (H.jets11_at on profiles built from the
  stage-1 records), which is the same-path
  reproduction the bar intended; or (b) keep
  the raw-jet path and set the E-component bar
  at summation-order scale (≤ 1e-27 absolute,
  ~35× above the observed path difference),
  DEV staying at diff 0.0. Expected control
  cost on re-run: ~33 screens (EC-994A) +
  ~10 (EC-TRANSPLANT) + ~146 refined
  (EC-CELLS), then the assembly as registered
  (per-knot price basis in the registration
  §4: v5 1.3k–5.8k screens/knot measured in
  994, polish ~1k–3k, strong gated).
- LOGICAL (carried) — the DEV-constrained EOM
  trade curve at one profile-genus knot
  (~4k screens, 1206's pricing).
- LOGICAL (carried) — attribution on the
  split background (~0.7k refined, 1205 memo).
- WILD (carried) — angular D support
  (~0.5k refined scoping).
- WILD (carried) — council G3 through the
  supply genus (~2–5k screens scoping,
  entry 2334) — note this route also passes
  through the 994 assemble-form, so its
  scoping inherits the EC-994A
  re-registration above.
