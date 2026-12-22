# Phase 1291 — Joining the outer block: do the constraint-solve's pointwise solutions form a field?

**Verdict: K2.** Under the joining rule stated before reading, the joined
field passes at all 10 block points but fails between them in both named
probe classes — the midpoint class fails at all 9 probes and the
quarter-point class fails at 9 of 18. The pointwise solutions of Phase 1284
do not join into a field by this construction, and the anatomy below shows
the obstruction is already present in the node data itself: each point's
solution has vanishing first radial jet at its own radius while its value
differs from its neighbours', so no C² interpolation through these jets can
stay near the constraint surface between nodes.

Basis: ledger entry 2518 (1284 BETWEEN BARS), charge entry 2519.
Scope: one radial stretch (r = 24.20375…24.20825) of one slice
(θ = π/2, β = 1.0) of the smooth host at sampled strength. The inner band,
∇ᵃT_ab = 0, other angles and betas were not posed. BREP and 982's member
remain NOT FTL-legal at every outcome; nothing here bears on them.

## Entry controls

- **EC-STACK: PASS** — python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  mpmath 1.3.0 / sympy 1.14.0, as expected.
- **EC-1284: PASS at all 10 block points** — each point's primary solve
  re-run through 1281's verbatim route (source = 1284's exact internal
  construction, ρ_src = adm ρ_dem + the point's 1271 certificate ρ_A;
  J_src = adm J_dem) reproduces the banked record at diff 0.0 on every
  compared field: converged flag, c strings (nstr-20) identical,
  residual_evals equal, final_residual, jac_cond_inf, the three distance
  fields, and all audit fields (typeI, D3n, min_margin, s, nec, wec, sec,
  dec, rho, im_over_scale, pass). One incident on the way (I-1291-1, below).
- **EC-JOIN: PASS at all 10 block points** — the joined-field builder fed
  the chosen member's node jets reproduces the verbatim builder's audit of
  that member: typeI and pass identical, |ΔD3n| ≤ 3.5e-18,
  |Δmin_margin| ≤ 1.4e-17, |Δs| ≤ 2.8e-17, all far under the stated 1e-9
  bar. The construction machinery is validated; what fails below is the
  joined field, not the instrument.

## The joining rule (as stated in p1291_plan.json, before any read)

Family parameter t = c_psi2 restricted to the five banked members per
point, t ∈ {−0.01, −0.005, 0, +0.005, +0.01}; no new solves. The joined
field is four radial fields (Ψ, W_1..W_3), each the unique quintic Hermite
polynomial per interval matching (value, 1st, 2nd radial derivative) at
both endpoints — C² on the block — with node jets exactly the chosen
members' jets. The per-point choices minimise the total roughness
R = Σ_fields Σ_intervals ∫(F‴)²dr by exact dynamic programming over the
5^10 chain. Reads: full audit (1281's route, θ = π/2, β = 1.0, dps 50;
pass = Type-I ∧ min_margin ≥ 0 ∧ D3n ≥ F = 1e-8) at the 10 block points
and at 27 probes (9 midpoints, 18 quarter points), probe radius
r_m = r_i + frac·(r_j − r_i) used consistently for host extraction and
Hermite evaluation.

## Choices and roughness

The DP optimum is **t = −0.01 at all ten points** — the boundary of the
banked family section everywhere; the family contains no interior
roughness minimum. R_opt = 352,095,387.29 against R = 370,337,436.73 for
the all-primary choice: the whole banked family buys only **4.93%**. The
roughness is ~97–98% carried by the Ψ field and concentrated in the inner
intervals (interval 0: 9.92e7 of the 3.52e8 total; minimum at interval 6,
1.03e6; rising again to 8.05e6 at interval 8). This is expected from the
node data: across the block the chosen members' ψ′′ runs from −1.139
(P44) to −2.387 (P51) (the primaries run −1.182 at P44 to −2.438 at P52),
while the entire banked family range at fixed radius moves ψ′′ by only
0.09–0.18. The roughness is the radius-dependence of the pointwise
solutions, not the family parameter.

## Reads

**Block points: 10/10 pass.** By construction the node jets are the chosen
members' jets, and EC-JOIN certifies the reads are those members' audits:
min_margin +0.0431 (P44) … +0.0931 (P50), D3n +0.00122 (P44) … +0.01566
(P48), all Type-I. The constraint-implied source at the nodes reproduces
the banked ρ_src to ≤ 8.7e-18.

**Probes: 9/27 pass.**

- *Midpoints (frac 0.5): 0/9.* Intervals 0–6 Type-I, failing on margin:
  min_margin −0.197, −0.230, −0.268, −0.303, −0.332, −0.355, −0.378
  (D3n +5.1e-4…+2.5e-3, above F — the D leg is not what fails here).
  Intervals 7–8 non-Type-I (D3n −1.16e-3, −3.92e-3).
- *Quarter points, frac 0.25: 2/9* (intervals 7, 8 pass). Intervals 0–5
  Type-I with min_margin −5.86, −5.76, −5.07, −4.04, −2.86, −1.63 and the
  block scale s inflated to 0.96–3.84 against node values 0.094–0.196.
  Interval 6 non-Type-I (D3n −0.0614).
- *Quarter points, frac 0.75: 7/9* (intervals 0–6 pass, min_margin
  +0.017…+0.374, again with s inflated to 0.91–3.82). Intervals 7–8 fail
  (min_margin −0.993, −1.809).

The within-interval pattern over the inner two-thirds is a sawtooth —
catastrophic at frac 0.25, moderately failing at the midpoint, passing at
frac 0.75 — and it inverts over the last two intervals, where the node
second jet turns back (−2.387 → −2.348 → −2.266).

## Anatomy — why the joining fails

The failure is not a tuning gap and not an interpolation-implementation
error (EC-JOIN). It is in the node data:

1. **The pointwise solutions are not the trace of a C¹ field with their
   own jets.** At every node the first radial jet is exactly 0 (the
   pointwise ansatz centres each solve at its own radius), yet Ψ's value
   steps by ~2e-6 from node to node over h = 5e-4. A C² interpolant
   matching (value, 0, q) at both ends of such an interval must swing its
   second jet at the scale ΔΨ/h² ≈ 8; measured joined ψ′′ in interval 0
   is +46.65 at frac 0.25, +0.64 at the midpoint, −46.33 at frac 0.75,
   against node values −1.14 and −1.43. The audit between nodes is then
   auditing interpolation overshoot, at up to ~40× the nodes' stress
   scale.
2. **Between nodes the joined field solves the constraints for nothing
   like the priced source.** The constraint-implied density at interval 0
   is ρ_impl = −3.84 (frac 0.25) and +3.82 (frac 0.75) against a linearly
   interpolated source of ~+0.10; at midpoints ρ_impl = −0.053 against
   +0.106. The constraints were solved at the nodes only; the polynomial
   between them carries an implied source oscillating at ~40× the source
   scale, of alternating sign within each interval.
3. **The family choice cannot repair it.** The exact optimum over all
   5^10 choices is the boundary choice above and buys 4.93% roughness;
   the obstruction lives in the primary solutions' (value, first-jet)
   pattern, which is identical for every member of every point's family
   (the family direction holds the first jet at 0, moves Ψ's value by
   ≈ 0.75·t — 0.99251…1.00751 across the full banked range at P44 — and
   moves ψ′′ by only 0.09–0.18 across that whole range; it does not
   change the node-to-node structure that forces the overshoot).

So the joining wall at this address has a precise form: the York–
Lichnerowicz solve, posed pointwise with a centred profile at each
radius, returns data whose radial jets are those of ten separate centred
profiles, not of one field. Joining would have to be built into the pose —
a field-level solve along the block — not interpolated afterwards.

## Bars

- **K1p** (joined field passes at all 10 block points AND all 27 probes):
  **not met** — probes 9/27.
- **K2** (joined field fails at ≥5 of 10 block points, or at ≥1 probe of
  either named probe class): **MET**, by the probe clause, in both
  classes — midpoints 0/9 pass, quarter points 9/18 pass. Block failures
  0/10.
- Between-bars form (1–4 block failures, all probes passing): does not
  apply.

## Spend

{0 audits / 418 screens / 96 refined} against caps {40 / 120,000 / 6,000}.
The append-only file p1291_spend.jsonl was verified as this phase's own
before the first charge; the guard reads the cumulative file inside the
loop on every charge path. The total includes the charges of the failed
first EC-1284 attempt at P44 (I-1291-1), which remain on the record.

## Incidents

- **I-1291-1** (entry-control construction error, repaired; no deciding
  read affected). The first EC-1284 attempt at P44 reproduced the c
  strings, residual_evals, jac_cond, distances and all audit fields at
  diff 0.0 but differed in final_residual by 4.28e-50: the driver had
  taken the solve source from the banked nstr-20 ρ_src string (20
  significant digits) instead of 1284's exact internal source
  (ρ_dem + certificate ρ_A). Repaired by reconstructing the source
  exactly as 1284's construction, with an nstr-20 assert against the
  banked string at every point; all 10 points then reproduced at diff
  0.0 on every field including final_residual. The failed attempt is
  preserved in p1291_entry_controls.json under `prior_attempts`.

## What remains (named, not charged)

- A field-level pose: pose Ψ(r), W(r) as radial fields and solve the
  constraints along the block with the joining built in, avoiding the
  centred-profile first-jet pinning that this anatomy identifies as the
  obstruction.
- A different stated choice rule (e.g. choices optimised against probe
  audits directly) would be a different phase; the failure magnitudes
  here (probe min_margin to −5.86, implied source off by ~40×) indicate
  the gap is structural in the node data, not a rule-tuning gap.
- 1284's inner band (44 type-blocked points) untouched, as registered.

Records: p1291_plan.json (plan stated before reading), p1291_registration.md,
p1291_entry_controls.json, p1291_joining.json (choices and roughness banked
before the reads), p1291_reads.json, p1291_spend.jsonl,
p1291_verdict.json, this memo. No ledger append (coordinator rule).
