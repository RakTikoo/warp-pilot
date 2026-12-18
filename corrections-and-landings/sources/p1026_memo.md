# Phase 1026 — THE TRAVELLING COUPLING — memo

Charged at ledger entry 2092 (phase 1024's named
successor, with the parent's read-first ordering).
Pose, rows, bounds, engine and acceptance
inherited verbatim from 1009 (A1–A10) through
1016, 1021 and 1024; the target is 1021's SS1
smoothed target, UNCHANGED. σ's EOM is judged
under Amendment 1 (entry 2081). Physics imported
through the same code path as 1009's, 1016's,
1021's and 1024's banked reads (p1026_lib →
p1009_lib → p1002_lib → p994; the engine and the
A9 read are 1024's, copied with only phase paths
changed). Registration: p1026_registration.md
(SS0–SS7), filed before any deciding computation.
Incidents are on the face (§8). No ledger append
was made.

THE BRANCH, STATED FIRST: the travelling pattern
CONFIRMED under the charge's branch rule (the
(4,5,6,7) joint σ floor stands, carried by knot
4's transmission — §2), so branch (2a) ran: THE
GLOBAL-SOLVE SCOPING (§4–§6). Branch (2b) (the
(4,5,6,7) nonlinear chain) did NOT run. One
registration refinement is on the face in §2(c):
this phase's SS2 leg (c) was registered stricter
than the charge's branch condition and was not
met as registered; the branch followed the
charge, and the full subset anatomy is reported
either way.

## 1. Entry controls — PASS, exact

(a) The state control (1024 stage-0 (a)) through
this phase's own lib: from 1009's banked 47-knot
record — audit42 0 flagged, every compared field
at diff 0.0 vs 1009's stage-3 record (min_margin,
scale, E_over_sc maxdiff all 0.0); the off-knot
family reads 45 bad of 230, the bad set
identical, worst −237255.60036712268 at
4.2996795116125, mp-reproduced at diff 0.0; the
carrying headline in band (ratios 1.00000005 /
1.00000200 / 0.99999998; margins 3.078 / 0.987 /
2.798); the SS1 table check passes (knot 7 =
6.291626878682982 exactly); the import chain is
clean (that_mp962 / that_mp980 never imported).
Cost: 3,028 screens + 1 refined — identical to
1024's stage 0.
(b) 1024's widened joint read, re-run through
p1026_lin.py 5,6,7: THE WHOLE RECORD REPRODUCES
1024's p1024_lin_5_6_7.json FIELD-FOR-FIELD AT
MAX DIFF 0.0 — σ floor 6.168037089972344.
(c) 1024's (5,6) control, through p1026_lin.py
5,6: FIELD-FOR-FIELD AT MAX DIFF 0.0 — σ floor
0.12499581439173113.
The charge's stop rule is not triggered: the A9
path reproduces both banked reads exactly, and
every comparison below runs through it.

## 2. The deciding read — window (4,5,6,7)

Free knots {4, 5, 6, 7} (44 jet columns), span
knots {3, 4, 5, 6, 7}, intervals {3, 4, 5, 6},
17 window points. KNOT 3 IS THE FROZEN SPAN
BOUNDARY (its jets are never perturbed; its
point is a span point) — stated on the face, per
the charge; knot 8 lies outside the span and
enters no read. Start verify (SS1 target): bad
8, eom_bad 7, scale_bad, worst margin
−183518.16963158507 at 4.293207424675 (interval
6's midpoint — the span's bad points are the
same interval-4/5/6 points as (5,6,7)'s start);
ratios {3: 0.0, 4: 0.0, 5: 0.0, 6:
1.0000000512681733, 7: 0.009213752151946173}.

THE A9 READ (p1026_lin_4_5_6_7.json). Per-sector
floors of the ABSOLUTE EOM residuals over the 17
points:

  φ   floor 1.3934425169281894e-07 (rank 12/17)
  ψ   floor 6.203854594147708e-25 (rank 8/17)
  σ   floor 6.164887396166748 (rms
      1.9401810509301358, rank 12/17)

(a) THE JOINT σ FLOOR STANDS. 6.164887396166748
against 6.168037089972344 at (5,6,7) — a 0.051%
move, deep inside the registered "unmoved" band
(≥ 3.084018544986172, SS2). Widening the span a
second time did not move the joint floor.
The combined lstsq step, applied and re-read:
φ → 2.4584186210037167e-07, ψ →
1.8067528191627937e-11, σ → 83.57042185314837;
verify bad 16 / eom_bad 16 / scale_bad; worst
margin −1152.3930696343384 at 4.292266693305158;
ratios {3: 0.0, 4: 18170.663847657714, 5:
0.001413037628429358, 6: 0.32021462558948766,
7: 0.014008976038568864} — knot 6 unloaded to
0.320 of target, the same ratio as every frozen
and widened read before it (0.320 / 0.327 /
0.320); knot 4's sourced scale is thrown to
18,171× its dust cap by the step (the newly
freed knot is where the step spends); the
carrying gate failed. The load trade survives
the second widening intact. The joint step is
itself modest (per-knot max |ΔZ|/WIDTH: knot 4
0.034, knot 5 0.031, knot 6 0.305, knot 7 0.144
— the floor is not a step-size artefact).

(b) THE CARRIER — THE TRANSMISSION HAS MOVED TO
KNOT 4. The detail read (p1026_lin_4_5_6_7_
detail.json; its full floors reproduce §2's at
diff 0.0 — the internal same-path check) reads:
the joint-optimum σ residual profile is carried
by the same load row as at (5,6,7) — interval
6's midpoint (r = 4.293207424675)
+6.164887396166748, its offsets −3.5995695971896566
(4.292266693305158) and −3.5211512372661673
(4.294196271567793), knot 6 +0.5321000029679105,
knot 7 +0.5156480511544772, interval 5's midpoint
+0.16751138543913946, every interval-3/4 row
≤ 0.096 — BUT the σ block's near-null LEFT space
has relocated to the span's new left edge. The
block (17 rows × 44 columns) has rank 12 with
FIVE near-null singular values (6.239e-12,
3.549e-12, 1.294e-12, 6.512e-13, 6.306e-30 —
against (5,6,7)'s four), and their left vectors
load: sv 6.5e-13 → interval 3's midpoint
(4.2582962594, loading 0.7075) with interval 5;
sv 1.3e-12 → interval 5's midpoint (0.667) with
interval 3's offset (0.299) and interval 6's
midpoint (−0.210); sv 3.5e-12 → interval 4;
sv 6.2e-12 → interval 6. The 6.3e-30 vector is
knot 3's own row exactly (loading 1.0, residual
0.0): the frozen boundary knot's row is a zero
row of the free system — a knot point's EOM
read is taken from its LEFT interval, so the
span's leftmost knot never enters its own span's
system (the same structure as knot 4's row at
(5,6,7), SV 2.16e-28). THE READING: the
knot-4 motion that now compensates interval 4
(the motion that dissolved the old floors, (c)
below) is the motion interval 3's rows forbid —
knot 4 is interval 3's right endpoint. The
deficiency's forbidding edge travelled from
knot 5 to knot 4, exactly as 1024's anatomy
predicted; the carrier row stays at interval
6's midpoint because that is the load row the
whole compensation chain must serve.

(c) THE SUBSET SPLIT — AND THE REGISTRATION
REFINEMENT, ON THE FACE. Subset floors of the σ
residuals, same Jacobian, free {4, 5, 6, 7}
(the knot-4-frozen internal check on rows567
reproduces 6.168037089972344 EXACTLY, rms
identical — the subset machinery is validated):
- THE (5,6) ROWS (intervals 4, 5 + knots 4, 5,
  6), from the saved Jacobian (p1026_supp56.
  json): σ floor 1.4210854715202004e-12, rank 9
  of 9, smallest singular value 0.1015 — FULLY
  CONSISTENT. **Freeing knot 4 collapses the
  (5,6) window's 0.12499581439173113 floor
  completely — the exact mirror of freeing
  knot 5 collapsing the (6,7) rows in 1024.**
  The (5,6) floor was a knot-4-frozen artefact.
- THE INTERVAL-6 ROWS (interval 6 + knot 7):
  σ floor 1.3642420526593924e-11, rank 4 of 4 —
  consistent.
- THE (5,6,7) ROWS (intervals 4, 5, 6 + knots
  4, 5, 6, 7): σ floor 0.1870989335962463, rank
  12 of 13 — a 33× drop from 6.168037089972344,
  NOT a collapse to the ~1e-11 scale. The
  residue is the JOINT coupling of the two
  separately-consistent subsets: the motions
  that serve the (5,6) rows and the motions
  that serve the interval-6 rows conflict at
  the 0.187 level through the shared knots
  5, 6 (with knot 4's own point row, read from
  frozen interval 3, in the set). It is a
  distinct, weaker coupling — not the
  transmitted 6.17.
- THE (4,5,6) ROWS (intervals 3, 4, 5 + knots
  3, 4, 5, 6): σ floor 0.12499491168411936, rank
  9 of 13 — the coupling transmitted through
  knot 4 into interval 3, at the (5,6)
  magnitude, exactly as 1024 §5 predicted for
  the (4,5,6) window ("its joint floor would be
  carried by the coupling transmitted through
  knot 4 into interval 3"). It does not include
  interval 6, so it never sees the 6.17 scale.
φ on the subsets: rows567 5.820766091346741e-11
(the (6,7)-row value of 1024, reproduced),
rows456 1.7157361753561418e-08. ψ is ~1e-24
everywhere.
THE REFINEMENT, STATED PLAINLY: this phase's
registration SS2 registered leg (c) as
"rows567 ≤ 0.0125" — STRICTER than the charge's
branch condition, which turns on (a) + (b)
alone. Leg (c) as registered is NOT met
(0.1870989335962463 > 0.0125). The branch
followed the CHARGE (floor stands, carried by
knot 4 — both met), and the subset anatomy
above is the measured refinement of the
prediction: the travelling mechanism is
confirmed on every subset that isolates it
(the (5,6) collapse is total), and the
(5,6,7)-row residue is a second, weaker
coupling the prediction did not name. No
reading in this memo depends on the stricter
leg.

## 3. The pattern, as it now stands

Three widenings, one mechanism. At every finite
span the joint σ system is infeasible at linear
order; freeing the span's leftmost shared knot
dissolves the previous span's floor on its own
rows ((6,7): 6.170 → 1.4e-11; (5,6): 0.125 →
1.4e-12; (5,6,7)-joint on its rows: 6.168 →
0.187, the residue a weaker interior coupling)
and the joint floor re-forms at full magnitude
(6.165) with its near-null space loading the
new left edge. The deficiency is a travelling
span coupling transmitted by the shared knots.
1024's registered alternative — that the system
is consistent only as a GLOBAL problem — is
what §4 tests.

## 4. Branch (2a) — the global read

THE SYSTEM: ALL 47 KNOTS FREE (517 jet columns),
no frozen neighbours. THE OUTER BOUNDARY,
STATED EXACTLY (registration SS3): nothing
replaces the frozen endpoints — there are none.
The 47-form is the whole domain of the
construction (994's assembly on [RADII[0],
RADII[46]]); knots 0 and 46 are free like every
other knot, their jets entering only their own
points' rows and their single adjacent
interval's rows. Points: the lineage's 185 (46
intervals × (midpoint + the two irrational
offsets) + 47 knots). Rows: the ABSOLUTE EOM
residuals, 3 × 185. Warm-start maxima: φ
373951.17504198436, ψ 2.0206590089652267e-09, σ
2990.8670247405194 (all attained in the doorway
span, as in every window read).

THE INSTRUMENT — BANDED ASSEMBLY, VERIFIED
EXACTLY (p1026_global.json). A knot's jets enter
only its two adjacent intervals' points and the
two knot points those intervals serve (band
sizes: knot 0 → 5 points, interior knots → 8,
knot 46 → 4; 4,059 point-reads against the dense
95,645). Verification, before any deciding use:
(i) knot 6, all 11 columns, FULL-profile reads
at all 185 points: max off-band |entry| = 0.0
EXACTLY; max in-band diff vs the banded assembly
= 0.0. (ii) Edge knots 0 and 46: every column's
far-point entries = 0.0 exactly (11 far points
each). (iii) The banded entries for knots
{4, 5, 6, 7} on the (4,5,6,7)-window rows
reproduce the dense-FD window Jacobian saved by
the detail read at max diff 0.0. The banded
global Jacobian is bit-identical to the dense
one on every checked entry; the scoping's reads
are the A9 reads.

THE GLOBAL FLOORS (per-sector lstsq, the
lineage's rcond convention):

  φ   floor 1.0822978424585017e-07 (rms
      1.82e-08, rank 141/185); max A3-floored
      ratio of the optimal residual 3.9e-05 —
      BELOW ITS BAR.
  ψ   floor 2.145297765417679e-24 (rank 94/185)
      — a null sector in practice, as at every
      window.
  σ   floor 0.793557984567876 (rms
      0.1710970540969827, rank 141/185);
      max A3-floored ratio of the optimal
      residual 3686.8640836786426 at r =
      4.24579625945 — THREE ORDERS ABOVE THE
      1e-3 BAR, IN THE WRONG DIRECTION.

**NO BELOW-BAR GLOBAL σ FLOOR EXISTS AT LINEAR
ORDER.** Freeing every knot does not cure the
σ system. The floor's anatomy (p1026_global_
supp.json, from the saved Jacobian): the
maxabs attains at interval 34's midpoint
(r = 4.693207424675, residual −0.793557984567876)
— CLUSTER B's load interval, not the doorway
(the doorway-span rows' max is 0.3540565224243153;
the second carrier is interval 7's midpoint,
−0.5303061973757828 at 4.311957424675). Below
the carriers, the optimal residual is a smooth
distributed misfit of O(0.1–0.5) across the
whole span (the floored-ratio ladder: ~0.37 /
3.7e3 at 4.24579625945 descending smoothly
through the dust spans — at those points the
σ scale is ~0 and the A3 floor 1e-4·(1+scale)
sets the ratio, so the honest read is the
absolute residual: O(0.1–0.4) of σ-EOM residual
that no jet motion at any knot can remove).
One artefact, named and discharged: the max
UNfloored knot ratio printed 7.05e+298 at knot
4.700973929 — that knot has E0_σ = 0.0,
E_scale_σ = 0.0, scale = 0.0 exactly (a vacuum
knot with an identically zero σ scale); the
ratio is a 0/0 division artefact, not a read.
Its absolute optimal residual is −0.0705. (The
lineage's A3 lesson, again: floored scales are
the honest read.)

RANK / NEAR-NULL ANATOMY. The σ block (185 ×
517): rank 141 of 185; FORTY-FOUR singular
values below 1e-9 (smallest positive
2.9895957314144335e-12; the tail runs 4.6e-11 …
3.0e-12) — a 44-dimensional near-null LEFT
space. The φ block has the same count (rank
141, 44 below 1e-9, smallest 1.3598938901735396e-12)
with a negligible floor; the ψ block rank 94
(91 below 1e-9). The near-null RIGHT vectors
(the jet directions the EOM system can barely
see) load on the left-edge knots {0, 1, 2, 4}
and the doorway knots {6, 7, 8, 9, 12}. THE
READING: globally, the deficiency is NOT one
travelling combination — it is a distributed
family of ~44 weak row combinations, roughly
one per interval, each servable only by jet
motions amplified ~1e9–1e12×. The travelling
coupling of the windows was the boundary
shadow of this distributed near-nullity: every
finite span truncates the family at its edge,
and the truncation is what travelled.

THE APPLIED STEP (A9 form): the combined lstsq
step (rank 376 of 517; max |ΔZ|/WIDTH 0.603)
applied and re-read: φ → 2.8356907805422544e-07,
ψ → 4.508946397382524e-10, σ → 324.2314064861684
(from 2990.867 — the step does buy a 9× σ
reduction); the stepped state's 185-point verify
reads BAD 185 OF 185 (worst margin
−1464.7289238324245, max EOM ratio
0.8330074682032795) with carrying ratios {6:
0.32609426679265135, 8: 0.22405233430989266, 33:
0.3868293299967566} — the global load trade:
the step unloads ALL THREE load knots and
destroys the margins everywhere. The linear
step is a diagnostic, not a seed — as in every
window of the lineage, now at global width.

## 5. The global chain — price and instrument needs

Measured prices this phase (screens per
point-read ≈ 9–11 across all reads; the banded
global Jacobian cost 36,531 screens for its
4,059 point-reads, measured). Lineage per-
iteration anchors: a two-knot window iteration
≈ 3,200 screens (1021 A1); the (5,6,7) chain
112,004 screens total (1024); ~8,500 screens
per joint/GN iteration at 44 columns (1024 §8).
A global iteration in the engine's form = one
Jacobian + up to six LM trials (each trial =
one rows evaluation + one verify = 370
point-reads ≈ 3,700 screens):

- DENSE FD: the Jacobian alone is 517 × 185 =
  95,645 point-reads ≈ 0.9–1.0M screens PER
  ITERATION; a 15-iteration chain ≈ 14M. Not
  viable at any registered cap. (1024 §8's
  judgement, now measured.)
- BANDED FD (the instrument built here): the
  Jacobian is 36.5k measured; trials ≈ 22k;
  ≈ 55–60k PER ITERATION. One SS2-form chain
  (joint 5 + GN t1 5 + GN t2 5) ≈ 0.85–0.9M
  screens; the singles at global width (one
  knot's banded Jacobian ≈ 0.8k + full-width
  trials ≈ 10–12k per iteration; ~6 implicated
  knots × 2 tiers × 4 iterations) ≈ 0.5M. The
  full SS2 programme (up to three chains,
  merit-gated, + a Gauss-Seidel sweep) prices
  at ≈ 2.5–4M SCREENS — 13–20 phase caps of
  200,000. A single-chain probe is one
  ~1M-screen charge.
- ANALYTIC JACOBIAN (if built, §6): the
  Jacobian line falls to ≈ 8k per iteration
  (1011's counting: ~2 screen-equivalents per
  direction-point against FD's ~9–11 per
  point-read, over the same 4,059
  direction-points); iterations ≈ 30k; chains
  ≈ 0.45M; the programme ≈ 1.2–2M screens.
THE CONDITIONING CAVEAT, PART OF THE PRICE: the
chain would iterate against a linearisation
whose σ block has singular values to 3.0e-12
and a 0.79 absolute floor (floored ratio
~3.7e3 against a 1e-3 bar). Solver strength
buys iterations; the scoping's linear evidence
predicts the chain stalls on the σ floor at
the SS1 target, as every window chain stalled
on its local shadow of it. The global solve
remains the named successor — it is the only
instrument that can decide whether the
NONLINEAR system has a solution its
linearisation hides — but it should be charged
with this prognosis on its face, not as a
formality.

## 6. 1011's analytic-Jacobian Newton — transfer assessment

From 1011's banked record (registration SS1;
entry 2080): the analytic Jacobian of the
PER-RADIUS reduced system (variables W, 9–10;
rows: 3 DEV + box + 11 REG) — its six FD columns
(χ c0–c2, σ g0–g2 of the DEV rows + the box
row's σ columns) computed by differentiating the
sector maps in closed form; verified against
central FD at ≤ 1e-6 relative (worst
1.042e-07) at control radii in every rate class;
counted at 12 screens per Jacobian against the
FD stencil's 48; its Newton cut raw batched
solves 3.24×, but production only 1.147× —
because in THAT system the dominant cost was
994's scalar fallback chain, which no Jacobian
touches.
WHAT TRANSFERS to the doorway system:
(i) The linearised-Einstein machinery —
  differentiating _einstein_from_derivs and the
  adapted frame (δThat through δgamma_inv,
  δbeta_up, δalpha, δB) — as a sub-step: the
  doorway EOM residuals are built from the
  profiles' derivative triples through the same
  Einstein-map family (994's assembly via
  1002's point_read).
(ii) The χ sector's linearisation FORM
  (apply_chi affine in its coefficients on the
  derivative triple) and the σ wrap's product-
  rule structure (derivs_hd in Φ = e^{2g0},
  D1(g1), H(g1, g2)) — as derivations to be
  re-pointed at the EOM rows.
(iii) The verification-gate discipline
  verbatim: analytic columns vs FD at control
  points, ≤ 1e-6 relative, before any deciding
  use; and the screen-counting honesty (an
  analytic Jacobian is charged by construction,
  not by hope).
WHAT MUST BE BUILT:
(i) The EOM-row linearisations themselves.
  1011's rows are DEV/box/REG of a per-radius
  SET fit; this system's rows are the FIELD
  equations E_φ (ξ-NMC, ξ = 1/6, m_φ = 0.5),
  E_ψ (minimal), E_σ of the joined profile.
  The φ and ψ sector linearisations have NO
  1011 counterpart (its ξ column was the
  quadratic-tile Jacobian of the realisation's
  tile parametrisation — a different object);
  the σ EOM row is not 1011's box row. All
  three are new derivations against 994's
  assembly.
(ii) The Hermite chain rule — the one cheap
  piece: a profile's derivative triple at a
  point is a LINEAR function of the two
  endpoint knots' jets, so δtriple per point is
  a fixed sparse matrix; no approximation, no
  FD anywhere in that link.
(iii) The solver shell. 1011's Newton is a
  per-radius LM on ≤ 10 unknowns; nothing of
  its shell transfers. The global driver must
  be written: the doorway engine's _lm_solve
  structure at full width (185-point rows,
  freeze/verify at global width), with the
  analytic Jacobian wired in and banded
  normal-equation solves (517 × 517, banded —
  the linear algebra is seconds; the cost is
  physics evaluations, as everywhere in this
  programme).
(iv) Re-verification at global width: the
  banded FD Jacobian banked HERE is the natural
  control — analytic columns checked against it
  at diff ~1e-6 relative over a knot sample,
  exactly 1011's gate in this system's form.
PRICE OF THE BUILD: one instrument phase of
the order of 1011's stages A–B (derivation +
verification; 1011's whole phase, calibration
included, spent 631,952 screens, the build the
smaller share). NOTE THE ASYMMETRY WITH 1011:
there the Jacobian was ~⅓ of iteration cost
and the fallback chain dominated, capping the
production cut at 1.147×; HERE there is no
fallback chain in the engine — the Jacobian
is ~⅔ of a banded iteration's cost — so the
analytic build's leverage is real (~2× per
iteration, ~2× on the programme). It does not
touch the conditioning (§5's caveat).

## 7. Final acceptance (SS4) on the final state

The final state is the entry state (branch (2a)
banked no field; no p1026_state.json exists —
verified in stage 2, the loaded state is the
warm start bit-for-bit). The acceptance
(p1026_acceptance.json):
(i) the (4,5,6,7) window clean — FAIL (bad 8,
    eom_bad 7, scale_bad; ratios {3: 0.0, 4:
    0.0, 5: 0.0, 6: 1.0000000512681733, 7:
    0.009213752151946173});
(ii) the extended-form audit at the 42 radii —
    PASS (0 flagged, every field at diff 0.0 vs
    1009's record, stage 0);
(iii) the off-knot family — FAIL (45 of 230,
    the bad set identical to 1009's record,
    worst −237255.60036712268 at
    4.2996795116125, mp-decided at diff 0.0);
(iv) EOM clauses: in the audit42 form — PASS
    (maxima φ 7.6936273870723e-08, ψ
    2.966835761461807e-05, σ
    3.3429276380284105e-05 over the 42 radii,
    1024's stage-0 values reproduced at diff
    0.0). IN THE ALL-47-KNOTS FORM — FAIL AT
    THE INSERTED MIDPOINT KNOTS: maxima φ 1.0
    (knots 32 and 34, E_φ = scale_φ exactly),
    ψ 0.5084764187281282, σ 0.1139751663657835,
    attained at the inserted knots {32, 34, 9,
    7}. The inserted knots were never in the
    audit42 set; their O(1) ratios are part of
    the entry state's window bad counts
    throughout the lineage ((31,32) verify here:
    bad 5, max EOM ratio 1.0; (33,34): bad 8,
    max 1.0 — computed fresh in this phase's
    stage-2 diagnostics). Stated here because
    the global programme (§5) would start from
    this state: its warm start is clean at the
    42 radii and O(1)-dirty at the inserted
    knots, both on the record now.
(v) minimum non-vacuum margin
    −237255.60036712268 against F = 1e-08 — not
    met (the un-joined warm start between knots,
    as banked by 1009);
(vi) the carrying headline — PASS (ratios
    1.00000005 / 1.00000200 / 0.99999998; margins
    3.078 / 0.987 / 2.798);
(vii) the redesign record at the final state:
    the smoothed knots source ratios {5: 0.0,
    7: 0.009213752151946173, 31: 0.0, 32:
    0.02363271228600593, 34: 0.023762313274094633}
    of their SS1 targets — the warm start's
    answer to the envelope, unchanged by this
    phase.
Neighbour re-verifies on the final state
(stage 2): (5,6,7) bad 8 / worst
−183518.16963158507; (4,5,6) bad 4 / worst
−25136.38192779118 (identical to 1024 §5's
banked baseline for that window); (5,6) bad 4;
(6,7) bad 8; (7,8) bad 7 / worst
−183973.62616022385 — all identical to 1021's
and 1024's records on the same state through
the same path.
ACCEPTANCE: NOT PASSED. No joined-field record
is delivered. What remains is §9.

## 8. Incidents

- I-1026-1. No incident in the lineage's sense
  (no restart, no cap event, no repair) touched
  a deciding read. Two items are recorded for
  the face: (a) the registration refinement of
  §2(c) — SS2's leg (c) was registered stricter
  than the charge's branch condition and was
  not met as registered; the branch followed
  the charge and the anatomy is reported in
  full — a registration drafting note, not a
  data event; (b) the stage-2 acceptance's
  first draft read clause (iv) only in the
  audit42 form; the all-47-knots read was added
  after a diagnostic showed the inserted knots'
  O(1) ratios, and the acceptance record was
  regenerated with both forms stated (§7(iv)).
  Stage 2 therefore ran twice; its total spend
  (2,498 screens, both runs) is in the spend
  file's stage-2 lines.

## 9. Spend and the named successor

Spend (append-only file p1026_spend.jsonl,
mirrored after every stage and every Jacobian
block; the SS7 in-loop guard never fired):
audits 0 / 200; screens 88,811 / 200,000;
refined 1 / 25,000. By stage: entry controls
9,569 (stage 0 (a) 3,028 + the (5,6) control
2,155 + the (5,6,7) control 4,386); the
deciding read 7,409; the detail read 6,919;
the supplementary subset analysis 0 (saved
Jacobian, pure linear algebra); the global
scoping 62,416 (E0 2,035; banded Jacobian
36,531; verifications (i) 18,315 + (ii) 2,178
+ (iii) 0; the applied step and the stepped
verify 3,357; the floors are pure linear
algebra on the saved system, 0 screens); stage
2 acceptance 2,498 (stage 2 ran twice — the
regeneration of I-1026-1(b); both runs'
mirrors are in the file).

THE NAMED SUCCESSOR — THE GLOBAL SOLVE, now
scoped: the doorway field system at the SS1
target is inconsistent at linear order even
with all 47 knots free (σ floor 0.79 absolute,
floored ratio ~3.7e3, a 44-dimensional near-null
family), so the successor is charged — if the
parent charges it — as a NONLINEAR question
against a negative linear prognosis, priced at
≈ 2.5–4M screens with the banded instrument
built here (≈ 1.2–2M with the analytic Jacobian
of §6 built first), NOT as the formality 1024
§8 imagined. The un-run windows (7,8) and
cluster B remain re-posed behind the global
question (entry 2089/2092) — and §4 adds a
measured note to their file: the global floor
is carried by cluster B's load interval, so
cluster B is not a bystander in the global
system. The certificate-for-fields instrument
remains the registered named gap (1009).

## 10. Verdict

**T1 — THE COUPLING TRAVELS.** The (4,5,6,7)
joint σ floor stands at 6.164887396166748
against (5,6,7)'s 6.168037089972344 (a 0.051%
move), carried by interval 6's midpoint row
through the transmission that now runs through
knot 4 into interval 3 — and freeing knot 4
dissolves both predecessor floors on their own
rows ((5,6): 0.125 → 1.4e-12, total; (5,6,7)
on its rows: 6.168 → 0.187, the residue a
weaker interior coupling). No finite span
cures the system. The global-solve scoping
then answers the global question at linear
order: NO below-bar global σ floor exists
(0.79 absolute; floored ratio ~3.7e3; rank
141/185 with 44 near-null directions) — the
doorway field system is inconsistent at linear
order even as a global problem, σ carrying it,
φ and ψ clean. The global chain is priced
(§5) with its instrument needs (§6: 1011's
Jacobian transfers as machinery and discipline,
not as a solver; the EOM-row linearisations
and the global driver must be built). The
global solve is the named successor, with the
negative linear prognosis on its face. No
joined field banks; the banked state is
unchanged from 1009's record.
