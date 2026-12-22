# Phase 1211 — The ungated strong-tier attempt
# at 24.218 + the DEV-path diagnosis — K1p POSITIVE

Object: valley V2 centre knot 24.218 of
BRED3-HDN-4, supply genus (994 assemble-form)
at β = 0. Registration: p1211_registration.md
(filed before spend). Entry controls:
p1211_entry_controls.json. Diagnosis:
p1211_diagnosis.json. Attempts:
p1211_attempts.json. Stage-0 gate:
p1211_stage0.json. Verdict: p1211_verdict.json.

## Verdict in one paragraph

Both questions this phase was charged with
are answered. (1) The DEV-path diagnosis
identifies the wrong read exactly: the
deciding read of phases 1206/1210
(p994_lib.assemble / eom_residuals) builds
its σ sector on 994's OWN member-nosigma
(p994_lib.nosig_builder(), a module global),
while the target T0s and the solver's
internal eval use the transplant background
(BRED3-HDN-4's nosigma member). The whole
lib-vs-internal difference sits in the σ
sector; a patched assembly differing only
in that one builder reproduces the solver's
internal DEV and E_σ at diff exactly 0.0 at
both diagnosed knots. The solver's internal
read is the field's. (2) The ungated strong
tier at 24.218, read on the deciding (lib)
read as adopted under the registered rule,
closes the EOM clause 44× (0.24774 →
0.0056244) with DEV not worsening — the K1p
strong limb — and on the corrected read
(recorded, not adopted; see Adoption) the
same z has all three EOM ratios at bars and
DEV at 1.658e-03, 55× over its bar, with the
assembled SET pointwise-clean at the knot
(min-margin +26.38, SAMPLED, knot only).
K1 is not met on either read. Verdict:
K1p POSITIVE, on both limbs independently.

## Entry controls — ALL PASS

- EC-994A (STOP control): diff 0.0 on DEV
  and every EOM component at all three
  knots through stage 2's Hermite-jet path
  (z-path differences 8.674e-19 / 4.337e-19
  / 4.337e-19 recorded on the face, not a
  bar). 33 screens.
- EC-CELLS: the 8 deciding cells on
  BRED3-HDN-4 reproduce 1204's banked EC-1
  leg fields at diff 0.0 (146 refined).

## The diagnosis (stage 0, first; 92 screens)

D1 SECTOR TABLE (banked v5 z; iu diagonals
[0,4,7]; lib − internal):
  knot 24.218 (T_scale 39.70):
    xi    (+4.1e-56, 0, −2.0e-56)
    psi   (−2.9e-42, −2.9e-42, +2.9e-42)
    chi   (0, 0, 0) exactly
    sigma (−8.1e-06, −1.6e-04, −33.0136)
  knot 24.21725 (T_scale 3.68):
    xi/psi/chi at roundoff or exactly 0;
    sigma (+4.5e-04, −1.0e-03, −5.5407).
The total difference IS the σ difference at
both knots. The internal sector sum
reproduces make_eval's own diag at diff 0.0
(ev_total_matches_sectors), so the sector
replication itself is exact.

D2 ZERO-JET FINGERPRINT (24.218): the lib
assembly at z = 0 reads max|iu| =
33.01346321637084, diagonal (−0.0000,
−0.0001, −33.0135) — the σ mismatch tensor,
where a background-consistent assembly
reads exactly 0. This is the same number
1210 recorded without resting a bar on it.

D3 PATCHED TESTS (patched = lib assembly
with the σ wrap's base builder replaced by
the transplant nosigma builder; nothing
else changed):
  (i)   patched σ diagonal == internal
        d_sig: diff 0.0 at both knots. PASS
  (ii)  patched DEV == banked internal
        dev_rel (0.004757339436861002 at
        24.218; 0.7761684236959879 at
        24.21725): diff 0.0 at both. PASS
  (iii) (lib σ − internal σ) == lib σ at
        z = 0 componentwise: residual
        1.14e-04 (24.218) / 3.14e-03
        (24.21725) against the 1e-9 bar.
        FAIL — the HD wrap is not exactly
        affine in the base derivs: the
        zero-jet mismatch tensor (33.0135 /
        5.5376) accounts for the σ
        difference to 3.5e-6 / 5.7e-4
        relative, not exactly. The error's
        propagation is jet-dependent; its
        source is not in doubt (tests i, ii,
        iv are exact), but the additivity
        sub-hypothesis registered for (iii)
        was too strong.
  (iv)  patched E_σ raw value and scale ==
        internal ev's: diff 0.0 at both
        knots. PASS
D4 EOM TABLE: E_φ and E_ψ agree across all
three routes (internal / lib / patched) —
their paths never touch the σ background;
E_σ differs lib-vs-internal only through
box_w's background sensitivity (at the v5
z: 0.24774 vs 0.24767, a 7e-5 absolute
difference — small because box_w depends
on the wrapped metric's value and first
derivatives, while DEV is a second-
derivative (SET-level) read and carries
the full mismatch).
D5 SECTOR-FIDELITY PROBES: the φ sector's
polarised quadratic form is exact at
non-negligible jets (probe (0.3, 0.2, −0.5):
rel diff 3.6e-16); the ψ form s1²·W is
exact (probe s1 = 0.4: diff 0.0). The
internal eval is the field's eval in every
sector.

ADOPTION — APPLIED AS REGISTERED, NOT
AMENDED. The section-3 adoption rule
required D3(i)–(iv) at both knots AND D5.
(iii) failed, so the corrected read was
NOT adopted and the unpatched lib read
stood as this phase's deciding read for
the strong tier; the corrected read is
recorded beside every deciding quotation
(attempts file). No bar was amended after
the numbers were seen. The identification
itself — which read is wrong, and why —
is exact and complete on tests (i), (ii),
(iv), D1 and D5; the (iii) failure
refines the error's propagation law, it
does not bear on the identification. A
future registration may adopt the
corrected read on this evidence; that is
a registration decision, not this phase's
to take retroactively.

WHAT THE CORRECTION DOES AND DOES NOT DO.
It does NOT overturn 1210's verdict: on
the corrected read the v5 tier still
fails both bars at every knot (at 24.218:
DEV 0.004757 vs 3.0e-05 = 159×; E_σ
0.2477 vs 1e-3 = 248×; the other knots'
internal reads are banked in 1210's
assembly record). It changes the SIZE of
the DEV stall at the spike knots by
~176× and it changes what the strong
tier's result means (below). 1206's
profile-genus closure used a different
instrument (its own per-knot reads, not
this assembly) and is untouched by this
correction.

## The strong tier at 24.218 (ungated)

A1 — solve_strong verbatim from 1210's
banked v5 z, max_nfev = 250. The solve hit
the nfev cap (n_iter = 250; the floor
target was not reached). Cost 13,644
screens (see I-1211-1). A2 (seed start)
did not run: after A1's actual spend the
projection breached the stage-0 sub-cap.

A1's z on the three reads:
  solver record / internal read (identical,
  as they must be — the same eval):
    DEV 0.0016583700550520102
    E   [9.02e-06, 7.69e-05, −8.69e-05]
  corrected read (recorded):
    DEV 0.0016583700550520102
    E   [9.02e-06, 7.69e-05, 8.69e-05]
    → all EOM at bars; DEV 55.3× over bar.
  deciding (lib) read (adopted):
    DEV 0.8316673903919856
    E   [9.02e-06, 7.69e-05, 0.0056244]
    → the σ mismatch persists at this z
      (and E_σ now differs across
      backgrounds too: 0.0056244 lib vs
      8.69e-05 corrected — box_w's
      background sensitivity is
      jet-dependent, small at the v5 z,
      65× at this z).
Against the v5 z on the SAME (lib) read:
EOM max 0.24774 → 0.0056244 = 44.0×
closure; DEV 0.836269 → 0.831667 (not
worsening). The K1p strong limb is met on
the deciding read. On the corrected read
the same step is DEV 2.87× and EOM
2,849× (EOM crossing its bar).

ADJUDICATION (SAMPLED, knot radius only,
β = 0 slice only, f64-assembled tensor
with mp adjudication; NOT a certificate):
at A1's z the corrected tensor is Type-I
with margins nec +33.01, wec +33.01, sec
+26.38, dec +33.01 (min-margin +26.38,
D3n 31.68); the lib tensor at the same z
is Type-I with min-margin −39.65 (sec),
D3n 4.79e-05. Quoted at sampled strength
only: no variation bound exists for an
assembled SET, and between-knot behaviour
is unmeasured.

STAGE 1 did not open: 24.218 is not at
bars on the deciding read (registration
section 6 gate).

## Spend

{0 audits / 13,835 screens / 148 refined}
vs caps {20 / 40,000 / 8,000}; stage-0
sub-cap {6 / 15,000 / 4,000} — inside
every axis, no guard softened, no
uncharged evaluation of any kind (entry
2322 kept). EC 33 screens + 146 refined;
diagnosis 92 screens; A1 13,644 screens +
reads/adjudication.

## Incidents

- I-1211-1: the registered per-attempt
  worst-case projection for solve_strong
  (28 screens × max_nfev + 60 = 7,060)
  UNDERCOUNTED A1's actual cost: 13,644
  screens ≈ 54.6 screens/nfev at
  max_nfev = 250 (scipy's trf evaluates
  the Jacobian and trial steps beyond the
  nfev-counted residuals). No cap was
  breached — the stage-0 cumulative
  closed at 13,835 ≤ 15,000, charges land
  after each attempt, and A2 was refused
  by the projection — but the projection
  basis is convicted by measurement:
  future registrations price solve_strong
  at ~55 screens/nfev (a full 250-nfev
  attempt ≈ 13.8k screens on this basis,
  consistent with 994's production strong
  basis of 12k–21k per knot, which this
  registration's tighter bound
  understated).
- I-1211-2: inherited p752 RuntimeWarning
  (standing; no deciding read affected).

## The realisation line's state at V2,
## and what remains (priced, not run)

State: placed carriers decided in every
form (1181–1205); the centre/cell
opposition certified on the unsplit
background (1204 J3) and re-formed on the
split background (1205); the profile-genus
realisation closed at its knots (1206);
the supply-genus registered form stalled
at v5 (1210) — NOW RESTATED on the
corrected read: the v5 stall at the spike
knots is DEV ~0.005 / E_σ ~0.25–0.31 (not
DEV 0.836), and one ungated strong attempt
at the centre knot has EOM at bars and
DEV 55× out on the corrected read, with
the knot's assembled SET pointwise-clean
at sampled strength. The deciding-read
defect that inflated 1210's DEV is
identified and exactly corrected; the
correction awaits adoption by a future
registration. BREP stands; BRED3-HDN-4's
recount/acceptance guard remains UNREAD
(carried open item since 1186). The
assembled profiles are kill-test objects,
not successor candidates.

Priced, not run:
- LOGICAL (new) — ADOPT-AND-RESTATED
  READS: a short registration adopting
  the corrected deciding read on this
  phase's evidence (tests i/ii/iv exact
  at two knots; D5 exact) and re-reading
  1210's five banked v5 z's on it
  (reads only, ~0.1k screens). This
  converts the internal reads of record
  into deciding reads of record for the
  whole K5 set.
- LOGICAL (new) — STRONG CONTINUATION
  at 24.218 on the corrected read: from
  A1's z (banked in p1211_attempts.json),
  max_nfev raised; measured basis ~55
  screens/nfev → a 500-nfev continuation
  ≈ 27k screens, 1,000 nfev ≈ 55k
  (the latter needs a raised cap or
  split attempts). Decides whether DEV's
  remaining 55× is a budget wall or a
  basin wall — A1 stopped at the nfev
  cap, not at a convergence floor.
  A2 (seed start, ~13.8k on the measured
  basis) is dominated by the v5-start
  basin on current evidence and is NOT
  priced as a priority.
- LOGICAL — FULL-VALLEY STRONG TIER on
  the corrected read: four remaining
  knots × ~13.8k ≈ 55k screens + ~0.2k
  refined, gated per knot, behind the
  adoption registration above.
- LOGICAL (carried) — the DEV-constrained
  EOM trade curve at one profile-genus
  knot (~4k screens, 1206's pricing).
- LOGICAL (carried) — attribution on the
  split background (~0.7k refined, 1205
  memo).
- WILD (carried) — angular D support
  (~0.5k refined scoping).
- WILD (carried) — council G3 through the
  supply genus (~2–5k screens scoping,
  entry 2334); it inherits this phase's
  corrected assembly and should pose
  where the E_σ/DEV anatomy is weakest,
  not at V2-class spike addresses.
