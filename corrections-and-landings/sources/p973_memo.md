# Phase 973 — THE HD CONSTRUCTION, FULL-JET FORM — MEMO

**Verdict: D2 — THE JET PASS DOES NOT EXTEND TO A MEMBER (in this
construction).** Every charged item was executed and decided; the
assembled member does not bank. Spend 38/180 audits, 15,249/85,000
screens, 1,711/9,000 refined — well inside caps. No ledger append.
DESK: NO DATA CONTACT.

## What carried (962's faces, discharged)

- **The doorway carries at member level.** 972's Tier B writes, carried
  verbatim into the member spec, read decided **0 at both scopes in the
  full assembled recount** (settled 74/78). 962's face 1 (doorway value
  drift) is discharged: the j0-carrying full-jet form holds its values
  in the assembled member, not only in the isolated cluster.
- **Ramp co-design works.** band_right and cf_17p4, designed
  screen-first with every bad radius in the redesign window taken as a
  target (11 targets each, vs 962's 4/2 plateau-only), read **0/0 in
  the assembly** (settled 52/52 each). 962's face 3 (the 338-bad-per-zone
  ramp trade) does not recur at either zone.
- **F7 passes** (at R_STAR, β = 2.0: Type-I true, DEC min
  +4.898e-07 — the doorway threshold, as on 962's record).
- **F8 passes on the member** (Φ ∈ [0.9042, 1.0240] over the member,
  inside [0.25, 4.0]; σ finite throughout) — 962's face 2 (the fiber
  face) is discharged. 962's face 4 (the σ-spline tail breaking SEC at
  the doorway) does not appear: the doorway recount is 0.

## Entry controls (all PASS, banked p973_entry.json)

- EC-1: 954's HD doorway jet reproduces through 962 stage 0's EC4 path
  (min_d3_26 3.5589868290470505, worst margin 0.002315965378159923).
- EC-2: build973 at j0 = 0 reproduces build962's jets at diff 0.0, on
  the empty spec and on 962's final spec, at 19 radii.
- EC-3: 972's Tier B spec through build973 reproduces 972's realised
  jets to ≤ 8.41e-09 per component and its decided β1 reads (0 bad at
  all five cluster radii + the guard).

## Zone outcomes

- **doorway** — cleared (stage 1; decided 0/0; Φ over the span
  [0.99732, 1.00396]).
- **band_right** — cleared round 0 (11 targets; width 0.003 accepted,
  resid 9.60e-09, sv_min 4.48e-06; 44 writes).
- **cf_17p4** — cleared round 0 (11 targets; 44 writes). The width scan
  was NOT formally accepted at any width (residuals 1.16e-08…3.98e-08,
  just above the 1e-8 bar); the round used width 0.0008 (assembled
  resid 1.16e-08) and the decided read arbitrated: 0 bad. The
  shortfall is on this face.
- **band_left** — NOT cleared, in either of two passes.
  (i) No-redesign pass (4 rounds): decided 36 gate / 52 β1; the close
  pair 12.59 / 12.5906185899 (separation 0.0006185899) is **jet-level
  infeasible in the pert search form in every attempt** (round-0
  minD3(1.0) −30727 / −22850, worst margins −35.3 / −37.2; retries
  likewise), while the zone's other two targets are strongly feasible
  (+18.2 / +38.3). The solves were accurate (residuals ~2–4e-09).
  (ii) The registered contingency — the E-962-1 band_left S-redesign
  [12.45, 12.68] at shelf_bl's level, ramp 0.07, co-design form —
  cleared the plateau including the formerly infeasible pair, and
  ended at decided **26/26**, the sole failing radius the redesign's
  own ramp radius **12.650973929**, whose searches stay infeasible in
  the pert form under this background too. The assembly uses pass (ii)
  (26/26 < 36/52).
- **deep** — the 45 band targets ALL cleared (band decided 629/697 →
  26/26 in-zone). The remainder is the guard radius **2.6406185899**
  (26 bad at both scopes), broken by the writes at 2.64 / 2.6906185899.
  A dedicated pert resolve search was infeasible (worst −1447.83). A
  **guard-restoration round** (the radius entered as a full cluster
  target carrying its zone-background jet — settled clean on the host)
  also failed: the 51-target system is rank-deficient at the close
  triple (sv_min ~1e-12 at every width; assembled resid 5.5e-4,
  concentrated in the σ0/S0 value components). Assembly uses the zone
  driver's round-3 writes (204 writes).

## The assembled member (stage 5)

Uniform-form recount over all 1,627 extended radii, both scopes:
**gate 260 / β1 260** (settled host: 885/957; 962's assembled member:
1,409/1,548). By zone: doorway 0, band_right 0, cf_17p4 0, cluster 0,
oob 0, lattice 0 — and three named debts:

1. **band_left: 26** — radius 12.650973929 (both scopes), above.
2. **deep guard: 26** — radius 2.6406185899 (both scopes), above.
3. **deep inner apron: 208** — the eight radii r ∈ [1.7656185899,
   1.8906185899] just inside the band's inner edge, 26 bad each at
   both scopes (settled 0). The innermost band writes' tails break
   them. **These radii were in no zone sample** (the deep sample began
   at 1.9); only the full recount sees them. Guard (a) breaks: 20
   (= the 10 radii × 2 scopes above).

Floors: **F1 F** (β1 block DEC min −373.16; total 260), **F2 F**
(260/260), **F3 T** (lattice 0/0), **F4 F** (Tier M gate −1447.43,
β1 −373.16 — set at the apron radii), **F5 F**, **F6 F**, **F7 T**,
**F8 T**, guard_a F. Shell clause: gate +2.79e-07, β1 −0.0508.
The member does NOT bank; stage 6 (the acceleration path) was charged
only on a banked member and does not run.

**Instrument note (on the face):** at 7 of the 8 apron radii (per
scope) the exact classifier's root finder did not converge even with
its iteration cap raised to 5000 in-process (algorithm and precision
unchanged; no shared file touched). Those radii were decided by the
f64 screen (26/26 bad, margins large) and are flagged
`exact_failed` in p973_stage5_partial.json. No other radius used the
fallback; the lattice sets used the exact instrument throughout.

## Reopening conditions (per failing face)

- **band_left (12.650973929):** a joint-cluster target construction at
  that radius in the doorway's full-jet form, or a different redesign
  window/level. The pert-form search is decided-infeasible there under
  both S backgrounds tried (member S; redesigned S).
- **deep guard (2.6406185899):** a joint pose in which the band
  searches near 2.64 are constrained by the guard jet (the sequential
  resolve is rank-deficient at the close triple), or a builder grid
  finer than the 0.0006185899 separation under the triple.
- **deep inner apron:** include the r ∈ [1.74, 1.9] radii as
  targets/guards in the deep design sample (a sample extension; the
  cheapest of the three reopenings).
- **assembly level:** value components couple globally through the
  integrated profiles; a final all-zones joint re-solve is the posed
  successor form if the parent charges it.

## Bottom line

The full-jet form fixed what 962 broke at the doorway, in the ramps,
and on the fiber — three of 962's four faces are discharged, and the
assembled debt fell from 885/957 (host) to 260/260, all of it in three
named places, none of them the doorway. The HD jet pass still does not
extend to a member: what remains is one jet-infeasible ramp radius, one
rank-deficient guard restoration, and one unsampled apron. Not a bound
on the HD class.
