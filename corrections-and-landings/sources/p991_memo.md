# Phase 991 — DESIGN AT SPEED — memo

Charge: ledger entry 2048 (Intake 53). Verdict: **D3 INCOMPLETE**
(no member banks; the at-speed design is neither banked nor bounded —
jet-level feasibility at speed is proven, the realisation of a
consistent field at the anchor is the open obstruction, and five of
six zones were never attempted because the campaign's registered
order gates them on the anchor). DESK: NO DATA CONTACT.

## What was proven (banked, sound routes only)

**Stage 0 — entry controls, ALL PASS** (`p991_entry.json`):
982's uniform recount reproduced 0/0 over all 1,627 extended radii
through `exact_at_radius987`; 984's corrected front anatomy
reproduced exactly (41 decided bad at β=1.0625 over exactly 7 radii;
S-window debts 10/4/6 at mid:12.4906185899, lat:17.4656185899,
lat:17.6156185899; Tier M at β=1.25 reproduced −2.9478075406540407);
984's island pert verified feasible at R_NUC through the sound
route. Stage-0 spend 1 / 1,701 / 51.

**Stage 1 — front jet feasibility, ALL 18 ADDRESSES FEASIBLE AT
SPEED WITH THE FLOOR** (`p991_front_jets.json`): at every front
address in 984's anatomy order (7 anchor, 4 band_left, 4 cf_17p4,
1 band_right, 2 deep), a full-jet HD pert exists that is feasible
with margin ≥ F_T = 5e-08 at EVERY rung of the ladder
{0, 0.1363, 0.25, 0.5, 0.75, 0.9, 1.0, 1.0625, 1.125, 1.25},
verified scalar at all 26 directions. Worst rung margins are
O(0.1–20), not marginal. Every address succeeded at attempt 0
(inheritance from a neighbouring pert or one batched DE run).
**Feasible jets at speed exist at every front address. The
obstruction is not jet existence.**

## The anchor realisation fight (the campaign's centre of mass)

The anchor zone (span [23.6936, 25.1626], 78 sample radii) was
attacked with six constructions. All failed; each failure is an
anatomy, banked in `p991_design_anchor.json` (48 searched anchors,
all rounds) and the probe files.

1. **v1 — sparse narrow writes (982's form).** Sampled acceptance
   PASS (thinnest ~2e-06), comb FAILED: 160 bad points, worst
   −16,692 at r=24.4686 at all claim rungs. 984's flank
   catastrophe reproduced: width-0.006 bumps sag between centres.
2. **v2 — dense centres (h=0.0125), exact jet fit.** Comb 9,254
   bad, worst −450,157 at r=25.0911; coefficients θ ~ 1e5–1e6,
   map sv_min ~ 1e-6. Root cause identified in (4) below.
3. **v3 — smooth pert field + overlapping bumps (w=4h) + ridge.**
   Assembled resid 7.8e-03 even at λ=0, comb 11,875 bad, worst
   −414,784 at r=23.8286, sample needy 9. The ridge ladder's
   resid-first pick criterion chose λ=0 (θ ~ 1e5 again).
4. **The target field is not a field (the v2/v3 root cause).**
   The per-radius DE perts are nearly constant across the span
   (da2 = 45.0310 and dm2 = 63.0143 identical at all 7 stage-1
   anchor radii; ds2 ∈ [124.39, 125.62]). Demanding jet offsets
   (ΔS, ΔS1, ΔS2) ≈ (0, ~1, +125) at EVERY radius is ODE-
   inconsistent: W″ = +125 sustained forces W and W′ to drift
   quadratically/linearly. No function has that jet field; the
   lstsq answered with cancelling coefficients. A constant pert
   verifies feasible at all 78 radii in JET space (worst margin
   0.5429–0.6112) — the island is fat — but that jet field is
   exactly the unrealisable one.
5. **Per-profile continuation diagnostic** (`p991_diag_quad2.py`):
   continuing the R_NUC pert as a consistent quadratic jet path,
   one profile at a time — **S threads the whole span** (feasible
   at d = ±0.2, ±0.466, margins 0.22–0.52); **a exits by margins**
   (fails at d = −0.2, ±0.466; D3 stays positive — a margin wall,
   not Type-I); **σ exits fastest** (fails at d = +0.2, margin
   −52; catastrophic at −0.466); **m goes singular** (NaN at
   |d| = 0.466, feasible at ±0.2). The jet path must be SHAPED
   (W‴ free), not continued.
6. **Field verification (decisive separation).** The piecewise-
   linear interpolation of the 48 searched anchor perts is
   feasible at ALL 78 sample radii on re-verification
   (`p991_diag_field.py`: 0 field-infeasible). The obstruction is
   purely realisation: no bump sum tried reproduces that field's
   jets closely enough in the sensitive components, at and
   between centres.
7. **v4/v6 — function-space TRF** (variables = bump coefficients
   on h=0.05, w=0.1; objective = true hinge residuals of the
   realised field over comb points × claim rungs; analytic
   Jacobian via population-batched pert finite differences).
   v4 never finished a round (28k-point Jacobians × 250
   iterations). v6 (coarser eval grid, max_nfev=30) round 0:
   cost 7.0e07, comb 10,670 bad, sample needy 58/78 — better than
   every fit, far from carrying; round 1 was killed to free the
   machine for the decisive probes.
8. **Fit probes** (`p991_fitprobe.json`, `p991_fitprobe2.json`):
   box-bounded smooth fits of the interpolated field at
   μ ∈ {0.3, 3, 30, 300}: sample needy 76–78/78 at every μ —
   the kinked target (48 branch-scattered anchors) cannot be
   tracked by smooth bumps in the S2/a2 components. Smoothing
   the field first (cubic splines, rel 0.002–0.02) breaks the
   FIELD itself at exactly 34 radii at every smoothing level:
   the anchor perts branch-hop between neighbouring radii, the
   island is threaded by the piecewise-linear path but every
   C² interpolant's overshoot exits it. The perts are scattered
   island samples, not samples of a smooth centre path.

**Net anchor anatomy:** feasible jets at speed exist everywhere
on the span and a (non-smooth) feasible jet path exists at the
sample; what does not yet exist is a SMOOTH jet path inside the
moving island (the island's centre moves on the inter-anchor
scale, ~0.03–0.05, in the a and σ components) together with its
bump realisation. That is a collocation/threading problem —
choose the path inside the island with W‴ control — not an
interpolation problem. It was not solved in this campaign.

## Zones not attempted

band_left, cf_17p4, doorway, band_right, deep — in the
registered order each zone's background includes the earlier
zones' accepted writes; the anchor never accepted, so the
campaign gates there (the charge's order: front addresses
first). Their stage-1 jet feasibility is banked (all feasible).
No certificates were run (no accepted zone state to certify);
no assembly, no recount of a new member, no Gate-70 arises.

## Machinery banked for the successor

- `p991_lib.py`: ladder/floor scoring, decided reads through
  `that_mp987`, batched screens and comb (equivalence-tested,
  max diff 0.0), the exact analytic bump map `_bump_map991`
  (verified against the builder map at 0.0/1e-16), dense and
  ridge solves, the pert-space analytic Jacobian.
- Speed patches all value-identical and equivalence-tested
  (`p991_batchtest.py` PASSED): jets memoisation, population-
  batched DE objective, batched ladder screen, batched comb.
- Driver generations v1–v6 + probes in `phase991/work/`, each
  failure mode documented above.

## Spend (caps 200 / 200,000 / 20,000 — WITHIN CAPS)

Sum of the per-stage spend files (process snapshots; the
append-only master is `p991_spend.jsonl`): **audits 1, screens
167,951, refined 51**. The zone_anchor stage alone is 159,585
screens (the optimiser rounds dominate). The certificate
governor (9,000 refined) was never drawn on.

## Incidents (on the face)

- Stage 1's first launch (scalar DE, ~38 min/address) was
  killed by the coordinator and relaunched with the batched
  objective (7 s/probe) — no banked state lost.
- A `pkill` pattern self-matched the coordinator's own shell
  twice (harmless; the pattern was bracket-fixed thereafter).
- VM/service restarts killed the v2 comb wait, the v4c first
  solve, and one monitoring shell; all design state was
  verified from disk and resumed — nothing decided was lost.
- The v1 zone driver crashed once on an attribute bug
  (`L.solve_cluster_scanned982` → `L.P.…`), fixed; banked
  searches made the relaunch skip to the solve.
- A sibling phase (990) shared the VM throughout; timings are
  ~2× pessimistic.

## What remains, priced (for the parent's successor charge)

1. **Jet-path threading at the anchor (the binding item).**
   Collocation: parametrise a C² jet path γ(r) per profile
   (knot spacing ~0.05), constrain γ(r) to the island by the
   batched instrument at collocation radii, with W‴ bounded;
   initialise from the piecewise-linear field (feasible at the
   sample) and project onto smooth paths segment by segment
   (segments of ±0.1 are proven threadable for S; a/σ need
   path-shaping inside the segment, margins not D3). Then one
   wide-bump fit of a genuinely smooth target. Est. 60–90k
   screens, one focused campaign.
2. **The five remaining zones** once the anchor carries:
   spans are 3–4× smaller; the same machinery applies;
   est. 40–60k screens total. Certificates ~9,000 refined
   (governor), assembly + recount ~15k screens.
3. **Alternative not tried:** pose the anchor writes against a
   REDESIGNED host pose at speed (984 reopening (ii)'s other
   half) — unpriced, posed only.

NO ledger append was made by this coordinator (absolute).
