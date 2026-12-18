# Phase 1028 — THE EOM-CONSISTENT TARGET — Memo

Charge (ledger entry 2094, from 1026's scoping disposition):
1026 read the doorway field system linearly infeasible at
every scale — window σ floors ~6.17 that travel to the span's
edge, and NO below-bar global floor at linear order (global
maxabs 0.7936, floored ratio 3687× the 1e-3 bar) — with σ
alone carrying the infeasibility, against a target (SS1)
that was PRESCRIBED as a smoothed envelope, never solved
from the field equations. The parent declined the global
chain (priced 1.2–4M screens) against that negative linear
prognosis and charged this phase: (1) build the analytic-
Jacobian instrument 1026 scoped, verified against its banked
Jacobians before any deciding use; (2) construct targets
FROM the EOM-consistent set (solve the σ target from the σ
EOM row at the load knots, other fields given) and re-read
the global floor for the re-posed family; (3) disposition
on the face.

**VERDICT: E1 — THE TARGET WAS THE OBSTRUCTION, in a
stronger form than the charge posed.** An EOM-consistent
target exists, is attained by an actual σ profile, and
admits a below-bar global floor — and so does EVERY state
of the family, including the warm-start control, once the
floor is read through the verified analytic Jacobian. The
deeper finding, measured three independent ways in §2: the
negative linear prognosis itself was an artefact of the
forward-finite-difference Jacobians the lineage has used
since 1009. At window scale those Jacobians are sound (the
window floors stand, verified twice over). At global width
their truncation error rotates the σ block's left-null
space enough to manufacture the 0.79 floor out of E0
components of size ~3e3. The binding obstruction was the
instrument, not the target and not the system. The global
chain is the named successor, repriced at ≈0.78M screens
against a POSITIVE linear prognosis (§5). It was NOT run.

All numbers below are this phase's own reads. Registration:
`p1028_registration.md`, filed before any deciding
computation (work/ original; copy in results/).

---

## §0 Entry controls (registration SS1) — ALL PASS

(a) State control (1026 stage-0 path, verbatim): assembly
checks maxdiff 0.0; smoothed table reproduced; knot 7's SS1
value exact (6.291626878682982); audit42 flagged 0 with
maxdiffs 0.0; off-knot family 45 bad of 230, bad set
identical, min non-vacuum margin −237255.60036712268 at
r = 4.2996795116125 (diff 0.0); worst-point mp margins
reproduced at maxdiff 0.0; carrying at the load knots in
band. Cost identical to 1026's stage 0 (3,028 screens +
1 refined).
(b) The (4,5,6,7) A9 read through this phase's copied code
reproduces `p1026_lin_4_5_6_7.json` FIELD-FOR-FIELD at max
float diff 0.0; joint σ floor 6.164887396166748 exactly.
(c) The global floor from 1026's banked system
(`p1026_global_jac.npz`) through 1026's own floor code:
σ floor maxabs 0.793557984567876, max floored ratio
3686.8640836786426 at r = 4.24579625945, φ floor
1.0822978424585017e-07, ψ floor 2.145297765417679e-24 —
ALL diffs vs the registered values 0.0.
Supplement (stage 0b, not a stop-rule item): the all-47-
knots EOM maxima of the entry state reproduce 1026 §7(iv):
φ 1.0000000000000002 at knot 32 (1026: 1.0), ψ
0.5084764187281282 at knot 32 (diff 0.0), σ
0.1139751663657835 at knot 34 (diff 0.0).

## §1 The instrument (SS2) — built, verified, banked

Sector decoupling is EXACT in the lineage's own
`eom_residuals` (read from the code, then verified by
evaluation): E_φ is affine in the point's φ jets only
(member base geometry; coefficients c = (c0, c1, c2)); E_ψ
is linear in the point's ψ jets only, with the SAME box
operator, so its coefficients are d = −(c1, c2) exactly;
E_σ depends on the point's σ jets only, through 954's
conformal wrap, in the closed form

  E_σ = e^{−2σ0} · [ A·σ1 + B·σ2 + 2C·σ1² ],

with A, B, C fixed by the no-σ base geometry at the point;
χ jets enter no EOM row. Coefficients were extracted at
all 185 points through the lineage's own map by unit-jet
evaluations (B = E_σ(0,0,1); A + 2C = E_σ(0,1,0);
2A + 8C = E_σ(0,2,0)). Extraction checks at every point:
E(0) = 0 exactly; cross-sector leakage exactly 0.0;
(d1, d2) + (c1, c2) = 0.0 exactly. The Hermite chain rule
was implemented from 994's quintic basis in matrix form
(M_L, M_R per point); the assembled J_an is 555×517 at the
warm start. The LM driver shell is 1009's engine form at
full width driven by the analytic Jacobian
(`p1028_lm.py`); it was exercised in §3 (μ = ∞ no-op
control = the warm start itself; first step of the μ = 0
solve accepted with merit decrease; bounds clip active on
every iterate).

Verification gates (registered before the build):
- **G1** closed forms vs `eom_residuals` at all 185 points
  × 4 jet samples (warm; warm with a seeded random σ
  triple; 2 seeded random full jets): max violation
  1.098e-08 of the registered tolerance 1e-7·(1+|map|),
  at point 28, σ row. PASS.
- **G2** chain rule vs `jets11_at`, 3 seeded random knot
  states, all 185 points: max abs diff 1.164e-10 ≤ 1e-9.
  PASS.
- **G3** point Jacobian vs central FD (h = 1e-6) of the
  map at the warm point jets, all points: max violation
  0.160 of the registered tolerance, at (point 104, E_φ
  row, φ1 column) — see §2 for that entry's anatomy
  (FD roundoff on |E_φ| = 164,878; at h = 1e-5 the FD
  reads −0.42549654608592385 against the analytic
  −0.42549655177207657, diff 5.7e-9). χ invariance exact
  (diff 0.0 under unit χ perturbations at every point).
  PASS.
- **G4** assembled J_an vs 1026's banked FD Jacobian,
  relative to block max |entry|: φ 7.01e-12 (gate 1e-3),
  ψ 4.74e-16 (gate 1e-5), σ 1.9208e-04 (gate 1e-2; max
  abs diff 35.96 on block max 187,230.46 — the forward-FD
  truncation scale, §2); banked χ columns exactly 0.0.
  PASS.

The instrument is banked either way as charged:
`p1028_coeffs.npz` (per-point c, d, A, B, C),
`p1028_jac_an.npz` (J_an at the warm start),
`p1028_instrument.json` (the gate record),
`p1028_jac.py` / `p1028_lm.py` (the code).

## §2 The triage: two Jacobians, one floor — the deciding anatomy

Read at the SAME state (the warm start) with the SAME E0
(the lineage read of E0 at the warm start equals 1026's
banked E0 at maxdiff 0.0 — `p1028_family.json`), the σ
floor is:

- through 1026's banked forward-FD Jacobian: maxabs
  **0.793557984567876**, max floored ratio
  **3686.8640836786426** (control (c), §0);
- through the verified analytic Jacobian: maxabs
  **5.88897819397971e-11**, max floored ratio
  **5.4569682106375694e-07** — below the 1e-3 bar by
  3.3 orders of magnitude.

The triage (`p1028_triage.json`, pure algebra on banked
arrays) localises the disagreement exactly:

**The window floors AGREE.** Restricting both Jacobians to
each banked window's points and free columns reproduces
the banked FD floors exactly from the FD matrix, and the
analytic matrix gives: (5,6): 0.12669639761852736 vs FD
0.12499581439173113 (Δ1.4%); (5,6,7): 6.157892628348677 vs
6.168037089972344 (Δ0.16%); (4,5,6,7): 6.1550265144576315
vs 6.164887396166748 (Δ0.16%). **The travelling coupling
of 1021/1024/1026 is real at window scale; the FD
Jacobians are sound there; those banked floors stand.**

**At global width they diverge, and the mechanism is
measured.** Both matrices have rank 141 and near-identical
genuine spectra (analytic: singular values in
[0.42041675580677107, 440393.9]; FD: genuine minimum
0.557742964494505) plus a 44-value null cluster at the
numerical noise floor (≤ 4.107e-11 analytic, ≤ 4.181e-11
FD — the "44 near-null directions" of the lineage's
language are the exact 44-dimensional left-null space of
the 185×141 σ block, returned by LAPACK at noise level;
see incident I-1028-3). The floor is the component of −E0
in the left-null space. E0's components reach 2990.87
(σ maxabs at the warm start). The FD matrix differs from
the true Jacobian by a systematic truncation perturbation
of relative size 1.92e-04 (G4), which rotates its
left-null space relative to the true one; a rotation of
that size acting on range-space components of size ~3e3
deposits an apparent null-space component of size ~0.8 —
the measured 0.79. At window scale the same relative
perturbation moves floors of size 0.125–6.17 by ≤1.4%
(measured), because there the floor is NOT a cancellation
quantity at the 1e-13 level of its inputs. At global
width the true floor (~6e-11) sits ~13 orders below the
E0 components that feed it, and the FD read cannot resolve
it. **1026's global floor — and with it the "negative
linear prognosis" of entry 2094 — is an artefact of the
forward-FD Jacobian's resolution in the null cluster. It
does not survive the verified instrument.**

Two independent corroborations, neither of which uses
J_an's floor:
(i) The σ-solve of §3, guided by the analytic Jacobian,
ATTANED E_σ ≤ 2.85e-08 maxabs at a real state through the
lineage path (`read_at`, an independent composition).
A Jacobian wrong in the deciding directions does not
steer a 141-variable LM to machine-zero residuals of the
true map from two different starting points (final merits
8.29e-21 and 8.09e-21, agreeing to 2.4%).
(ii) The per-state spot verifications (§3) re-check J_an's
σ block against central FD of the map at each solved
state: max violation ≤ 1.3e-05 of the G3 tolerance at
every state.

Corrected near-null anatomy (`p1028_anatomy.json`,
superseding the family record's SVD fields — I-1028-3):
at the warm start the weakest GENUINE direction
(σ = 0.42041675580677107) has its right vector on knots
{7: 0.170, 8: 0.146, 10: 0.138, 11: 0.137, 12: 0.136}
(the doorway span and its right neighbours) and its left
vector on interval-7 points {4.31196 (0.506), 4.30464
(0.492), 4.31063 (0.295), 4.30330 (0.289), 4.31336
(0.282)}. The left-null projector's mass concentrates on
the irrational-offset points (top: r = 4.698385094224999,
mass 0.5926 — cluster B, the C2-switch pocket's
neighbourhood; a near-uniform 0.59263 across the far
offset points — one constraint combination per interval,
as 1026's anatomy had it qualitatively).

## §3 The EOM-consistent target family (SS3)

Registered form (`p1028_registration.md` SS3): the solved
knots are σ's knot jets at ALL 47 knots, other fields
frozen at the warm start (the charge's "given the other
fields"); the solve is the SS2(iv) LM on the frozen-
denominator floored σ residuals ρ = E_σ/den (den from the
warm start), merit Φ_μ = Σρ² + μ·Σ((Δσ)/WIDTH_σ)², μ ∈
{1e2, 1e1, 1, 1e-1, 1e-2, 0} (μ = 0 also from the best
μ > 0 endpoint; μ = ∞ is the warm-start control). The
family's target at load knots {6, 8, 33} is the SOLVED
sourced scale T*_k = scale(Z*); at the smoothed knots
{5, 7, 31, 32, 34} it is DERIVED from the solved load
values by SS1's own envelope rule; elsewhere the member's
SREQ. Every LM iteration was mirrored to the spend file
with the cap guard inside the loop (185 screens per
iteration, the closed-form evaluation charged at the
`eom_residuals` unit).

Solve record (pure EOM merit Σρ² and max |ρ| at each
endpoint; iterations capped at 100):

| μ | iters | Σρ² end | max ρ end | end |
|---|-------|---------|-----------|-----|
| 1e2 | 100 (cap) | 0.7574886623563879 | 0.4071654410641638 | descending |
| 1e1 | 100 (cap) | 0.16632826379659796 | 0.2468009200725482 | descending |
| 1 | 100 (cap) | 0.0038020521705389443 | 0.03592271653631333 | descending |
| 1e-1 | 7 | 4.2587776134893134e-05 | 0.0037612156210515154 | stalled |
| 1e-2 | 7 | 4.3088352014436376e-07 | 0.00037790517535809615 | stalled |
| 0 (from warm) | 100 (cap) | 8.288352729292668e-21 | 4.73087236982021e-11 | converged in substance |
| 0 (from μ=1e-2) | 100 (cap) | 8.089485225630711e-21 | 4.6742745784301114e-11 | kept |

**The attained state** (μ = 0, kept endpoint), read
through the lineage path at all 185 points: E_σ maxabs
**2.852859829089993e-08**, max floored ratio **5.102e-09**
(at r = 4.313355865352521) — the σ EOM is satisfied
essentially exactly, with φ, ψ, χ frozen at the warm
start. E_φ maxabs is unchanged (373951.17504198436 — φ
was not solved; that is the chain's work, §5), E_ψ
2.0206590089652267e-09.

**The induced EOM-consistent targets.** Solved load
values T* = {6: 6.537619971127869, 8: 6.041364765906933,
33: 5.081681640585908} against the member's
{6.541074140495255, 6.051692417840266, 5.08353986569174}:
carrying ratios **{6: 0.9994719262779792, 8:
0.9982934274876749, 33: 0.9996344623717083}** — inside the
registered 2e-3 carrying band at all three load knots.
The envelope-derived targets at the smoothed knots,
{5: 6.537619971127869, 7: 6.284596005031781, 31:
5.138397736051676, 32: 5.109961001546097, 34:
5.081681640585908}, sit within 0.11% of SS1's prescribed
values at every smoothed knot (largest deviation at knot
7: 6.284596005031781 vs 6.291626878682982). The
EOM-consistent family nearly coincides with the prescribed
target in VALUE — what the prescribed target lacked was
never its values; it was a σ profile attaining them
on-equation. Disclosure, on the face: the solved state's
OWN sourced scales at the smoothed knots are near zero
({5: 4.8e-13, 7: 0.054, 31: 2.2e-15, 32: 0.119, 34:
0.119}) — the family's smoothed-knot targets are POSED
values derived by the registered rule, not attained
scales; sourcing them is scale-row work for the chain.
And the family states are not candidate members: at the
μ = 0 state the global verify reads 184 bad of 185
(dominated by φ's unsolved residuals and by margins;
min non-vacuum margin −183966.51). The σ floor question
is what was charged, and it is decided; the joint
question is §5's.

## §4 The deciding read: the global floor for the family

Floors in 1026's global A9 form (all 47 knots free,
per-sector lstsq through J_an at each state; E0 through
the lineage path), σ sector:

| state | floor maxabs | max floored ratio | below bar (≤1e-3) |
|-------|--------------|-------------------|-------------------|
| warm (μ=∞) | 5.88898e-11 | 5.45697e-07 | YES |
| μ=1e2 | 4.58048e-11 | 3.16991e-07 | YES |
| μ=1e1 | 4.79499e-11 | 1.29974e-07 | YES |
| μ=1 | 5.00062e-11 | 1.38684e-07 | YES |
| μ=1e-1 | 6.47257e-11 | 1.09212e-07 | YES |
| μ=1e-2 | 5.24584e-09 | 2.50493e-06 | YES |
| μ=0 | 1.48893e-21 | 5.90654e-18 | YES |

**A below-bar global σ floor exists for every target in
the family — and for the prescribed target's own state.**
Carriers at the warm control: largest floor residual
5.88897819397971e-11 at r = 4.306033534902521 (interval
point); largest floored ratio 5.4569682106375694e-07 at
r = 4.797773953235585. At the μ = 0 state all floor
residuals are ≤ 1.4889251025954498e-21 (top at
r = 4.299373941117793); its σ block has rank 140 (one
genuine direction, σ_min 0.002, has collapsed into the
null cluster at the solved state; null cluster 45).
The φ and ψ floors under J_an are below bar at every
state as well (φ maxabs 9.016e-10, ψ 2.506e-24, state-
independent as registered) — under the banked FD matrix
they read 1.08e-07 and 2.1e-24, same verdicts; only σ's
verdict flips between the two Jacobians, because only
σ's E0 carries ~3e3 components through the rotated
directions.

## §5 Disposition: E1, and the successor priced

**E1 — THE TARGET WAS THE OBSTRUCTION.** An EOM-consistent
target admits a below-bar global σ floor (§4); the target
is attained by an actual on-equation σ profile (§3); its
load values carry in band. In the stronger form the
evidence supports: the prescribed target was never the
binding constraint at linear order either — the binding
constraint was the FD instrument's resolution (§2). The
doorway field question on this host is therefore NOT
bounded at the system level; it is OPEN, with the linear
prognosis reversed from negative to positive.

**The named successor is the global chain** (1026 SS2's
form: joint 5, GN t1 5, GN t2 5 per chain, three chains,
the singles), now to be run with the analytic Jacobian.
It was NOT run here. Priced from this phase's measured
costs (`p1028_pricing.json`): one full-width residual
evaluation through the lineage path measures **2,035
screens**; an LM iteration with the analytic Jacobian
(Jacobian refresh is algebra on cached coefficients — 0
screens) costs ≈ **6,105 screens typical** (3 residual
evaluations) / 14,245 worst (7); one chain (15 iterations)
≈ **91,575**; the full SS2 programme ≈ **774,725 screens**
(three chains 274,725 + the +500,000 singles allowance
carried conservatively from 1026 §5 at its banded prices;
at analytic prices the singles re-price lower). The same
programme at banded-FD prices measures 2,418,620; 1026
priced it at 1.2–4M. The instrument cuts the price by
~3–5× AND reverses the prognosis it is bought against.
The chain's question is the joint nonlinear one the floor
read does not pose: all three EOM sectors simultaneously
(φ's interval-point residuals are still O(3.7e5) at every
family state), the scale rows at the posed targets
(including sourcing the smoothed-knot envelope values,
§3's disclosure), and the margins.

## §6 Scope: what stands, what falls, what is untouched

- FALLS: 1026's global σ floor (0.793557984567876 /
  3686.8640836786426) as a property of the doorway
  system, and the "negative linear prognosis" of entry
  2094 that rested on it. Both were properties of the
  forward-FD Jacobian at global width. (Ratification of
  the correction to the banked record is the parent's;
  the evidence is §§1–2.)
- STANDS: every window-scale floor of the field-first
  line — (5,6) 0.12499581439173113, (5,6,7)
  6.168037089972344, (4,5,6,7) 6.164887396166748, and the
  (6,7) frozen-neighbour floor 6.170 behind them —
  reproduced here through the FD path at diff 0.0 AND
  confirmed through the analytic Jacobian to ≤1.4%. The
  travelling coupling is a real window-scale anatomy:
  with neighbours frozen, σ is genuinely infeasible in
  every window; the deficiency travels to the span's
  edge because the cure always sits at the frozen
  boundary knot; at global width there is no frozen
  boundary, and the 44 global constraints are satisfied
  by the warm state's own E0 to 5.9e-11. The window
  chains' stalls (1009–1024) stand as search records;
  their searches were FD-guided, so their stalls are not
  evidence about the analytic-guided problem past window
  scale.
- UNTOUCHED: everything outside the σ/global-floor
  question — 982's standings, Gate-69, the pose, the
  Hermite line and its pocket, the one-piece bounds. The
  family states are target-construction states, not
  members; nothing here banks a configuration.

## §7 Final acceptance (SS5) — NOT PASSED, as registered

Final state = entry state under the E1 disposition (no
field banks; no `p1028_state.json` exists). From this
phase's own reads (`p1028_acceptance.json`): (i) the
(4,5,6,7) window verify at stall: 8 bad (7 EOM + scale),
worst margin −183518.16963158507 at 4.293207424675, max
EOM ratio 1.0; (ii) audit42 flagged 0, maxdiffs 0.0;
(iii) off-knot 45 bad of 230, bad set identical to the
reference; (iv) EOM at knots — audit42 form: φ
0.9431692278130661 (knot 9), ψ 0.5051446254901903
(knot 9), σ 0.09349824818967806 (knot 9); all-47-knots
form: φ 1.0000000000000002 (knot 32), ψ
0.5084764187281282 (knot 32), σ 0.1139751663657835
(knot 34) — the entry state fails the EOM-at-knots
clause in both forms, disclosed as in 1026 §7; (v) min
non-vacuum margin −237255.60036712268 at 4.2996795116125
vs the F = 1e-08 floor — not met; (vi) carrying headline
{6: 1.0000000512681733, 8: 1.000002007486437, 33:
0.9999999792665126}; (vii) redesign record (SS1 ratios
at the smoothed knots) {5: 0.0, 7: 0.009213752151946173,
31: 0.0, 32: 0.02363271228600593, 34:
0.023762313274094633} — 1026 §7(vii)'s values exactly.

## §8 Spend and incidents

Spend (one append-only file, `p1028_spend.jsonl`,
mirrored after every stage and inside the solve loop):
**127,785 screens / 1 refined / 0 audits** against caps
200,000 / 25,000 / 200. Stage split: entry controls
10,954; instrument 7,030 (soft budget 15,000); the family
solves 95,090 (514 LM iterations × 185) plus the seven
state reads and spot checks; triage ≈ 1.9k; stage-3
pricing measurement 2,035.

Incidents, on the face:
- **I-1028-1.** The stage-1 run's completion notice
  carried a garbled/mixed stdout and the instrument
  files were mid-write when first checked (reported
  missing, then present complete seconds later).
  Resolved by direct read of the files and the spend
  log; no re-run, no data loss, no deciding read
  affected.
- **I-1028-2.** The μ ∈ {1e2, 1e1, 1} solves and both
  μ = 0 solves reached the registered 100-iteration cap.
  The μ > 0 endpoints are truncations of still-
  descending Φ_μ paths (their role is the proximity
  path; their floors are read as they stand in §4). The
  μ = 0 endpoint is converged in substance: merit
  8.09e-21, two independent starts agreeing to 2.4%,
  attained residuals verified through the lineage path
  (§3).
- **I-1028-3.** The family record's SVD anatomy fields
  (`sv_min_positive`, `near_null_*`) were computed from
  the tail of the singular spectrum, which is the exact
  null cluster returned at LAPACK noise level
  (≤ 4.107e-11), not genuine small singular values: the
  genuine minimum is 0.42041675580677107 (warm). The
  tail right-"vectors" are arbitrary null-space
  completions and carry no anatomy. Corrected in
  `p1028_anatomy.json`; the floors and carriers in
  `p1028_family.json` never depended on the SVD block
  and are unaffected. The same mislabel exists in
  1026's record ("smallest positive 2.99e-12" is its
  matrix's noise floor; its genuine minimum, recomputed
  here, is 0.557742964494505) — noted for the parent;
  1026's "44 near-null directions" are, precisely, the
  44-dimensional exact left-null space in both matrices.
- **I-1028-4.** The stage-3 acceptance script's first
  run failed on a record-shape assumption in my own
  code (stage-0b's per-knot record is a list, not a
  dict) before writing any output; fixed and re-run.
  No deciding read affected; the failure preceded the
  pricing measurement, so nothing was double-charged.

## Files

results/: p1028_registration.md (filed pre-computation),
p1028_stage0.json, p1028_stage0b.json,
p1028_lin_4_5_6_7.json, p1028_ctrl_global.json,
p1028_instrument.json, p1028_coeffs.npz,
p1028_jac_an.npz, p1028_family.json, p1028_states.npz,
p1028_triage.json, p1028_anatomy.json,
p1028_acceptance.json, p1028_pricing.json,
p1028_spend.jsonl, p1028_memo.md, p1028_verdict.md.
work/: p1028_lib.py, p1028_engine.py, p1028_lin.py,
p1028_stage0.py, p1028_stage0b.py, p1028_ctrl_global.py,
p1028_jac.py, p1028_lm.py, p1028_family.py,
p1028_triage.py, p1028_anatomy.py, p1028_stage3.py,
p1028_registration.md. No ledger append was made.
