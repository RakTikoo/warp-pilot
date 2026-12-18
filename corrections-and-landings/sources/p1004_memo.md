# PHASE 1004 — NON-SPHERICAL POSABILITY: MEMO

Charged at ledger entry 2061 (Intake 55). 954-form scoping per class, jet-level at the
registered doorway-analogue addresses, every Type-I/D3 read in 993's TRUE adapted frame.
Scoping-form reads only: nothing here is a member, a defence, or a gate; the fixed-vector
standard and Gate-69 are untouched. Verdict file: `p1004_verdict.json`. Stage records:
`p1004_stage0.json`, `p1004_stage_sph.json`, `p1004_stage_tor.json`. Instrument:
`work/p1004_lib.py` (registration `work/p1004_registration.md`, E-1004-1..9). Entry
controls EC-1..EC-6 all pass, including the 954 MC doorway casualty reproduced as a
control (EC-3) — the frame discipline that casualty bought is load-bearing throughout.

## SPH — spheroidal shells: **P — POSABLE** (MC arm, prolate ε = +0.5)

The base race barely deforms. On the transplanted host, min D3(1) ≈ −4.5×10⁻⁵ at every
ε ∈ [−0.5, +1.0] (binding direction 19 in all eight cases; least negative at ε = −0.25),
and Type-I fails at β = 1 throughout: spheroidal deformation alone does not rescue the
spherical host, and the HOST arm at ε = 0 reproduces the spherical failure exactly in
transplant language (the control). The separation test at dir 0 shows HD's
flux-invisibility surviving exactly in the W2 channel (dW2/dσ₂ = 0), with a W1 coupling
that weakens ~4× from oblate to prolate; the capacity responses reproduce 954's banked
spherical values exactly at ε = 0 (dρ/dσ₂ = −0.079576 vs −2/8π; dρ/dχ₂ = −0.039788 vs
−1/8π) — a cross-validation of the whole SPH instrument against the spherical record.
HD's searches find ample D3 at every ε but its EC margins fail on the full 26-direction
set at every ε (at ε = 0 the search set read +0.0033 while the full set read −0.084 —
the failure is off-search-set). MC fails at ε ≤ 0 and verifies feasible at ε = +0.5:

- jet: (c0, c1, c2) = (−0.899779, −4.596737, −79.537969); perts dψ1 = +0.154269,
  da1 = −0.047256, da2 = +79.852608;
- verified on all 26 directions: min D3(1) = **157,981.34**, worst margin **+0.36154**
  (NEC, dir 19, β = 1); at β = 0 min D3 = 1.116×10⁸, worst margin +3.2653; Type-I
  everywhere; no β\* on [0, 2]. Reproduced exactly by the parent's independent
  re-verification.

On its face: c0 sits essentially on the registered box face (1 + χ0 ≈ 0.1002, near the
tangential-regularity cap) and da2 near its bound; and the flat-S allowance FAILS at
this setting — the feasible jet carries the member's unflattened S-jet, so an S-profile
realisation is a named cost of construction, not a dissolved one.

## TOR — toroidal shells: **P — POSABLE** (HD arm, q = 2 and q = 5)

The torus lifts the spherical tangential degeneracy one-sidedly: at the front face
p_in = 4.5411×10⁻¹¹ (exactly the spherical tangential pressure) while p_az = 2.4828×10⁻⁷
≈ 0.925ρ. The base host is not Type-I at any q; min D3(1) binds at φ = 0 and barely
moves with q (−4.546×10⁻⁵ at q = 1.5 → −4.529×10⁻⁵ at q = 10, ~0.4% relief,
saturating), while the worst margin (φ = π, β = 0) heals ~19× with q. The front face's
local algebra is EXACTLY q-independent (the ring-direction curvature vanishes there),
and the separation test there is the spherical one in deformed form: capacity couplings
exactly spherical, W2-invisibility exact for both sectors, one new shared W1 flux
coupling (HD −0.14578; MC exactly half). MC is bounded at this scoping depth — D3 is
enormous but an EC margin fails (−1.16 at q = 2, −1.13 at q = 5) with its jets pinned
at the cap face. HD verifies feasible in the PRIMARY arm at both q:

- q = 2: (s1, s2) = (−5.299, −79.999), da2 = +79.77 — min D3(1) = **6.410**, worst
  margin **+0.003757**, Type-I ok on all 28 points at β ∈ {0, 1};
- q = 5: (s1, s2) = (−5.381, −79.985), da2 = +79.98 — min D3(1) = **6.741**, worst
  margin **+0.003796**. Both reproduced exactly by the parent's independent
  re-verification.

The extended arm at q = 5 reaches min D3 12.814 but with a hairline worst margin
(+9.7×10⁻¹²; β\* = 1.3992 measured there) — the P rests on the primary arm. On its
face: the HD jets are bound-pinned (s2, da2 ≈ ±80), and the flat-jet allowance at the
extended setting spans only 177.1 of the required |S″| span 10,136.58 — a 57.2×
shortfall. The S-profile realisation problem is not dissolved by the torus either.

## Incidents

- **I-1004-1** — EC-1's deciding form amended at stage 0 on the record: 954's anatomy
  quotes are rounded displays; the bar became agreement with the lineage route on
  identical inputs (worst D3 relative agreement 3.29×10⁻¹¹). Registration amended.
- **I-1004-2** — EC-6's first TOR d2 read (~5×10²⁹³) was a per-block normalisation
  artefact (division by identically-zero blocks); global normalisation gives 3.6×10⁻⁸.
  No deciding read affected.
- **I-1004-3** — the SPH worker's first run was killed by a service restart mid-search;
  its unmirrored charges (~10³ screens) are not in the spend file. The re-run
  reproduced HOST/HD exactly (deterministic seed); the banked JSON is from the
  completed run.
- **I-1004-4** — the TOR worker's first run was SIGTERM'd at the exec limit before
  banking; its charges (~10³ screens, unrecoverable) are not in the spend file. The
  stage was restructured into checkpointed chunks with per-chunk mirroring; all
  reported numbers come from that run.

Spend: banked 2,122 screens / 9 refined / 0 audits; with both disclosed losses counted
in full, ~4,000 screens — far under the caps (100 / 80,000 / 8,000) under any accounting.

## Construction charges (E-1004-7 (ii)/(iii), completed by the coordinator)

Both classes meet clause (i). Construction specification: profiles built on the class's
Σ-surfaces carrying the winning sector on the Σ-foliation (SPH: ε = +0.5 spheroids with
the MC χ sector; TOR: q ∈ {2, 5} tori with the HD σ sector), host jets slaved to the
registered doorway transplant, audited in the extended form under the continuum
discipline (983/985). Lead questions: SPH-MC — the profile-level areal cone at
1 + χ ≈ 0.10 (961's fold is the warning) and the flat-S allowance failure; TOR-HD —
Φ-boundedness under the fiber gradient (962's question) and carrying box-boundary jets
at profile level, plus the 57× S2 shortfall. Prices, mirroring 954's per-class
envelope: **180 audits / 85,000 screens / 5,000 refined each**.

**Closing line: both non-spherical classes earn a construction charge — TOR-HD first
(two shape settings, non-hairline margins, the programme's standing sector), SPH-MC
second (the fattest margin of the phase, bought at the χ regularity face).** The
spherical obstructions deform but do not vanish: in both classes the race is won by a
sector, not by the shape — and in both, the S-profile realisation debt (the allowance)
survives the change of shape intact.
