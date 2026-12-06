# PHASE 669 — REGISTRATION
## GATE-67: THE FORMAL GATE ON THE DEFENDED
## CANDIDATE, WITH THE RED-TEAM PACKAGE

Charge: ledger entry 1665. Filed BEFORE any
deciding computation (the only prior runs are
the non-deciding timing probe
work/p669_probe.py and byte copies into
data/, sha256-verified below). Fence: 48 h
from the first deciding read (EC-669-1's
launch, unix stamp banked in
results/p669_wall_start.txt at launch).
VM only. NO ledger append; NO publication,
NO push, NO external contact. Other phases'
files read-only (byte copies, sha256).

## SS0 THE SUBJECT

Phase 668's defended candidate, quoted by its
BANKED object (A-656-1):
data/p668_defended_candidate.json, byte copy
of phase668/results/p668_defended_candidate.json,
sha256 77fe178fff435332dbe81d1b7f528214b8
cf62e4b7253cb2ac5edebe6bcbc117 (verified
identical at filing). The F2 STEP family's
s = 1 wide-pose object: y (30,), beta =
0.1363, pose (R_in, R_out, R1, R2) = (1.0,
29.0, 8.265634783213315, 21.734365216786685),
win (0.8656185899326059, 27.5), polish bank
idx 98. Audit-grade figures of record (668):
exact dense Tier M +1.983661020217134e-07;
full-audit worst/floor ratios
21.246553857256412 (h = 0.0375) /
21.775934927312612 (h = 0.01875);
legal_full_common_bars True at both spacings
on the audit path; set worst (DEC)
+2.608630160420141e-07 @ r 27.0; anatomy:
binding DEC at the outer radii (r ~ 27), the
floor priced by the inner r ~ 3 shells.
Disclosure carried from 668: y[0] sits at
-2.680746e11 along a direction the built
metric is insensitive to (a flat
parametrisation direction); the gate reads
the built metric, as the audits did.

## SS0.1 LINEAGE MAPPING (judgement calls,
## flagged for ratification)

J-669-1 (the gate path instantiated on the
candidate's own instruments).
confirm_gate67 (663) is written against the
599-lineage assembly interface (x126 ->
G.assembly -> read_radii) and cannot consume
an F2 candidate; no honest adapter exists,
because the two lineages' metrics,
assemblies and audit sets are different
objects. Gate-67 for this candidate is
therefore the gate's SCOPE AND STANDARDS
instantiated on the candidate's own
instrument family — p417_lib (full_audit,
summarise, legality), wa_auditor (the
2nd-order path), p503_lib.audit4 (the
4th-order second path), p664_dense (the
continuum read) — the instruments that
produced every F2 deciding read — with the
gate's own constants and definitions
imported verbatim where they are
lineage-free: the EXTENDED_SPANS span set
(p663_auditset), the gate density step
W_CELL/16 with W_CELL = (29.0 - 1.0)/41 =
0.6829268292682927 from p619_lib (the 599
gate's POSE is (1.0, 29.0) — this
candidate's own pose), DIRS162 directions,
the 50-digit mpmath standard, and the
REPAIRED classifier (p663_mp.
margins_mp_repaired). The 599 machinery
itself is controlled in its registered form
(SS1, EC-669-2/3) so the gate path of
record stands verified alongside.

J-669-2 ("defended at gate scope", F2 form).
The 599 gate's `defended` scaffold triple
(joint / worst_null / adversary_depth) is a
property of the SET-244 levelling scaffold
and has no F2 analogue. The F2 form of a
defended completed set is the legality
block (661's clause form, 668's deciding
form): typeI_frac == 1.0, per-EC minima
> 0, worst/floor >= 3.0, shell sampled NEC
min > 0, second-path per-EC > 0, at both
spacings — evaluated in SS2 on the
GATE-SCOPE point set, together with the
dense continuum classification
CONTINUUM-LEGAL (EC-669-1). That is the
defence this gate requires.

J-669-3 (gate-scope radial coverage).
The deciding radial set is the five
extended spans on their registered grids
(arange from each span's left edge at the
gate step; 471 radii) PLUS the inner band
[1.0, 4.8) (90 radii from 1.0) and the
outer band (24.8, 30.0] (122 radii from
24.8) on grids at the same step, PLUS the
anatomy radii {2.5, 2.75, 3.0, 3.25, 27.0,
27.25, 27.5, 29.0} inserted exactly: 690
radii x DIRS162 = 111,780 points per
spacing. (Amendment A-669-1, filed at
registration time before computing: the
count above corrects an arithmetic slip
in the first draft of this section —
471 + 90 + 122 + 8 = 691, not 689; the
set itself is unchanged. Amendment
A-669-4, filed after the EC-669-5 dry
run constructed the set: the built set
is 690 radii / 111,780 points — the
anatomy radius 2.75 already lies
exactly on the inner band's grid
(1.0 + 41 x step = 2.75), so only 7
anatomy radii are inserted. The set's
definition is unchanged; only the
count is corrected, here and in SS2 /
SS8(2).) Rationale, on the face: Gate-66's
own scope covered its subject's outer
radii through the extent read, the DEC
guard [26.5, 29] and the r = 29 shell
points; a Gate-67 that never read this
candidate's binding radius (27.0), its
shell edge (29.0) or its floor-pricing
shells (r ~ 3) would not be the gate. The
five spans remain the registered core;
the bands are the extent/guard/shell
coverage in this lineage's form.

## SS1 ENTRY CONTROLS (all must PASS before
## any gate read is believed)

EC-669-1 (candidate identity + reproduction;
668's read path). Subject byte copy sha256
== the banked file's (above). Rebuild via
p664_common.build(y, 1.0); (a) the dense
gate (p668_gate's form: p664_dense.
dense_read with win and the banked set
worst 2.608630160420141e-07) reproduces
tier_M_exact +1.983661020217134e-07 and
dense_worst +1.983661020217134e-07 at diff
0.0, classification CONTINUUM-LEGAL;
(b) p417_lib.full_audit reproduces
legal_full_common_bars True and the full
clause block of p668_anatomy_idx98.json —
ratios 21.246553857256412 / 21.7759349273
12612 and every clause value — at diff 0.0.
EC-669-2 (gate-machinery faithfulness;
EC-663-4 verbatim). A byte-derived copy of
phase663/work/p663_ec4.py with only RES
and the output filename repointed:
confirm_gate67(seed, extended=False,
repaired=False, with_mp=False) must
reproduce p619_lib.confirm_gate(seed,
with_mp=False) at diff 0.0 over the full
record (721 fields expected, 0 diffs).
EC-669-3 (repaired-classifier controls;
CB-1..CB-5 verbatim). A byte-derived copy
of phase663/work/p663_cb.py, repointed
identically: CB-1..CB-5 all PASS (the
decided points reproduce at diff 0.0; the
three teeth return their flags, no
raises).
EC-669-4 (span-reader control). The
phase's gate-scope reader (SS2's code),
restricted to full_audit's control radii
(pts_1020_control) with DIRS26 in place of
DIRS162, reproduces full_audit's per-h
all_sig per-channel minima at diff 0.0
(same points, same auditor, same summary
code). (Amendment A-669-2, filed after
the control's first run: batched FD
reads are chunk/order-sensitive at the
1e-14 level — FD roundoff amplified by
1/h^2 — so the control feeds the reader
the control set's EXACT point array in
the instrument's own order at the
instrument's chunk size (200), and the
diff-0.0 bar stands on that feeding.
The first run's diffs are preserved in
results/p669_ec4_run1.json: nec/wec
~1e-21, dec 2.3e-14 / 9.6e-14 — the
chunking signature, 7 orders below the
deciding margins. SS2's own read is
self-consistent on its own point set;
the wobble binds no deciding value.)
EC-669-5 (dry run). The assembled SS2+SS3
procedure executed end-to-end on a
NON-deciding subject — 664's s = 1 parent
object (data/p664_quote_s5.json, sha256
2caec5e1a4eaeae284885d8b7c0021d4fe59a757
85b750d7696a576a2476e9d1, byte-verified) —
with the gap-map polish cap reduced to 8
starts. The full record schema must be
present and non-null. Its clause outcomes
are recorded; they are not a verdict on
any object. (The parent object was NOT
defended at its own audit; the dry run
tests the machinery, not the subject.)

## SS2 THE GATE-SCOPE READ (deciding)

Point set per J-669-3 (690 radii x
DIRS162; A-669-1, A-669-4). At each of h in {0.0375,
0.01875}: wa.audit over the set (the
2nd-order path), p503.audit4 over the set
(the second path). Summaries by
p417_lib.summarise verbatim; the legality
block by p417_lib.legality in 661's
clause form (typeI_frac_eq_1,
per_ec_min_gt_0, worst_over_floor_ge_3,
shell_sampled_nec_min_gt_0,
second_path_per_ec_gt_0) with every
clause input stored; second_path_signs
per h. Per-band records (the seven bands:
the five spans + inner + outer) in
p663_auditset.h2_read's schema: per
channel {min, argmin_r, argmin_dir,
argmin_typeI, typeI_min, typeI_argmin_r,
typeI_argmin_dir} + n_radii, computed
from the same reads. The floor's anatomy
(the radii pricing the nonsignificant
median) is stored.
GATE-SCOPE WORST (float64 arm) = min over
both h of the per-EC Type-I significant
minima of the gate-scope summaries.

## SS3 THE FRESH GAP MAP (606's form,
## with 656's seeding rider)

Bands: SS2's seven. Starts: (i) every
band x channel Type-I argmin of SS2 (28
starts); (ii) ADDED SEEDS (656's rider —
seeds at the anatomy, not only at the
audit's faces): (27.0, DEC) and (27.0,
SEC) at 668's audit DEC argmin direction;
(29.0, DEC) and (29.0, SEC) at
DIRS162[68]; (29.0, NEC) at the +x point;
(3.0, NEC) and (3.0, DEC) at SS2's
floor-argmin direction; (2.5, NEC) and
(3.25, NEC) at the same direction; the
EC-669-1 dense-worst point for its worst
channel (DEC). 38 starts <= cap 64.
Polish form (the gate's H4 form):
Nelder-Mead over (r, theta, phi),
maxiter 400, xatol 1e-5, fatol 1e-10;
objective = the channel's wa margin at
h = 0.0375 (single-point read; NaN or
r outside [1.0, 30.0] -> 1.0). Endpoints
re-read at both h (wa) and audit4 at
h = 0.0375; only Type-I endpoints count
as bottoms. (Amendment A-669-3, filed
after the EC-669-5 dry run: a bottom
counts toward SS9(b) only at a
SIGNIFICANT endpoint — max|That| above
SS2's h = 0.0375 significance threshold
— the instrument's own significance
definition, applied uniformly to SS3's
bottoms and to SS6's break rule.
Grounds, on the face: in the cavity and
exterior vacuum the exact margins
vanish identically and the FD reads
return the ~1e-13 noise floor, which a
minimising polish will always find —
the dry run's reduced map bottomed at
-9.75e-14 at an inner-band
near-vacuum endpoint. Nonsignificant
endpoints are recorded with their
scale; the gate's defence, like the
audit's legality, is a statement about
the significant set. SS8(2) carries
this as a stated coverage limit.) The map's record: the ten
deepest distinct Type-I bottoms ranked
(606's W-form) + reserves, each with its
start, endpoint, and both-h values.

## SS4 THE MP PANEL (gate precision)

Eight points, 606's SS5 categories
instantiated at this candidate's anatomy:
MP1 the SS2 DEC Type-I argmin point
(binding); MP2 the SS2 SEC Type-I argmin
point; MP3 the SS3 map's deepest polished
point (if it differs from MP1/MP2,
else the SS2 NEC argmin point); MP4 the
EC-669-1 dense-worst point; MP5 the shell
point r = 29.0 x DIRS162[68]; MP6 the
shell point r = 29.0 on the +x axis; MP7
the inner-shell point r = 3.0 at SS2's
floor-argmin direction; MP8 the SS6
attack's deepest confirmed endpoint (if
distinct from MP1..MP7, else 668's audit
DEC argmin point at r = 27.0). Cap 12
points (up to 4 added deciding points if
SS2/SS3/SS6 move the anatomy; any added
point is named on the record before its
read is believed).
At each point: float64 reads (wa at both
h; audit4 at h = 0.0375) and the MP read:
the profile cubics of the builder's three
splines (_a, _m, _S) extracted from the
scipy coefficient arrays and converted
exactly to mpf (control: the mp cubics
reproduce the float64 splines' values
and first/second derivatives at the
interval endpoints and midpoint to
<= 1e-25 absolute — the same polynomial,
so any larger gap is an extraction
error and stops the panel) (Amendment
A-669-5, filed before the panel runs:
the 1e-25 bound is unachievable as
stated — the float64 comparison
evaluation carries its own ~1e-16
rounding, so mp-vs-float64 agreement
is checkable only at float64 rounding
scale. The control as run: the mp
evaluation of the exactly-converted
coefficients against float64 Horner
evaluation of the same coefficients
at each panel radius, deviation
recorded per point; expected scale
~1e-15 relative. The extraction —
coefficients and interval read from
the spline object, converted exactly —
is unaffected); the closed-
form Eulerian That of SS5(ii) evaluated
in mpmath at dps = 50; margins ONLY by
p663_mp.margins_mp_repaired (its
repair_diag stored). Concurrence (663's
A3 form): per channel, sign agreement
between the mp margins and the float64
wa (h = 0.0375) margins, |mp - f64|
recorded with the ratio |mp| / |mp - f64|.
A point CONCURS iff the mp read returns
typeI True, every mp margin >= 0, and
signs agree on every channel with
|f64 margin| > 1e-9. A point whose every
|margin| (both paths) lies within the
pair's discrepancy scale is recorded
UNDECIDED AT GATE PRECISION (606's rule)
and is not deciding; no deciding point
of this candidate is expected within
100x of that scale (its margins are
~2.6e-07 against a ~1e-9 discrepancy
scale).
(Amendment A-669-6, filed during SS5:
the panel's mp evaluation route. The
SS5(ii) formulas are unchanged; their
evaluation is factored at the Ricci
stage — per point, the point's
coordinates and profile jets are
substituted into the banked Ricci /
metric / inverse expressions and the
tetrad contraction is carried out on
the resulting numbers — instead of
code-generating the contracted That
forms. Grounds (incident I-669-2):
the contracted forms are ~1e7+ nodes;
lambdify codegen over them died
silently on this VM under fleet
memory pressure, and cse / together
probes did not finish. The factored
route is algebraically identical —
the same derivation, evaluated at an
earlier factorisation — and each
point's substitution is O(Ricci
size), not O(That size).)

## SS5 R2 — THE SYMBOLIC THIRD PATH

Scoped to what is decidable symbolically
(g66_sym's precedent), in three arms:
(i) THE MARGIN REDUCTION: with SymPy, for
a generic diagonal orthonormal That =
diag(rho, p1, p2, p3), the mixed tensor
eta*That's characteristic polynomial is
(lam + rho)(lam - p1)(lam - p2)(lam - p3);
the repaired classifier's margin
formulas (nec = min(rho + p_i), wec =
min(rho, nec), sec = min(nec, rho +
sum p_i), dec = min(rho, rho - max|p_i|))
are exactly the Hawking-Ellis Type-I
condition set. Verified symbolically.
(ii) THE ANSATZ DERIVATION: the Einstein
tensor of the F2 ansatz — ds^2 =
-e^{2A(r)} dt^2 - 2 beta S(r) dt dx +
dx^2 + dy^2 + dz^2 + (B(r) - 1)
(x dx + y dy + z dz)^2 / r^2, r =
sqrt(x^2+y^2+z^2) — computed with SymPy
in Cartesian coordinates (the inverse
metric supplied in closed form and
VERIFIED by g . g^{-1} = I symbolically);
the Eulerian That components extracted
as formulas in the point, beta, and the
profiles' values and first/second
r-derivatives at the point's radius.
The formulas are evaluated (a) in
float64 at 20 significant points drawn
from SS2's set: agreement with wa.audit
(h = 0.0375) margins within 5e-9
absolute (the dense ladder's own spread
at the worst point is 1.3e-9 across
h in [0.0046875, 0.0375]; the band
carries ~4x headroom) (Amendment
A-669-7, filed after the check's
r = 4.800 points landed: the band as
registered is EXCEEDED at the
span_node6 argmin point — formula vs
wa = 5.354e-09 on all four channels.
The discrimination read
(results/p669_discrim.json) decides
the cause: at that point formula vs
audit4 = 1.774e-10 while wa vs
audit4 = 5.265e-09 — the gap is wa's
second-order truncation at the shell
edge, not a formula error; the band
was calibrated on the deciding
point's smooth-tail ladder and is
tighter than wa's truncation scale
at the shell edge (the standing
bar-calibration family). The band as
applied: per point, |formula - wa|
<= max(5e-9, 2 x |wa - audit4|) AND
|formula - audit4| <= 5e-9, with the
original 5e-9 figure and its
exceedance preserved on this face.
The deciding points (r ~ 27) sit at
~1.1e-09, inside the original band.),
and (b) in
mpmath at the SS4 panel points — this
evaluation IS the panel's mp read.
Float64-formula vs mp agreement at the
panel points <= 1e-9 absolute (the same
algebra at two precisions); a larger
gap is an instrument discrepancy
(SS9's INCOMPLETE path), not a
candidate fact.
(iii) THE STATIC IDENTITIES: at beta =
0 the symbolic That reduces to the
spherical form; under the construction's
relations (m' = 4 pi r^2 rho, a' =
m / (r (r - 2m)), B = 1 / (1 - 2m/r))
its eigenvalues are {-rho, 0, r rho a'/2,
r rho a'/2} — the builder's
exact_static_T identities, including
G^t_t = -2 m' / r^2 — verified
symbolically.
FALLBACK (registered in advance): if
arm (ii)'s derivation does not close
within its 6 h wall sub-budget, SS4's
mp read falls back to mpmath finite
differences (wa's scheme transcribed to
mpmath at h in {0.0375, 0.01875}, the
Richardson pair reported) and R2 closes
on arms (i) + (iii) + the fallback
panel; the substitution and its reason
are stated on the memo's face and
flagged for ratification, and SS9(f)
reads on the fallback form.

## SS6 R1 — THE ADVERSARIAL POINT-HUNT

An attack, not a confirmation. Objectives
(per channel c in {nec, wec, sec, dec})
f_c(r, theta, phi) = the wa margin at
h = 0.0375 (NaN -> 1.0), and f_nec_s =
sampled_nec (162 dirs, defined at every
point). Arms: (1) a Latin-hypercube sweep
of 1,000 points over r in [1.0, 30.0] x
the sphere (seed 669001), each point read
once for all five objectives; (2) per
objective, Nelder-Mead polishes (H4 form)
from its 8 deepest LHS points and from
8 anatomy seeds (r in {3.0, 27.0, 27.25,
29.0} x the SS2 argmin direction and
DIRS162[68]). Caps: 35,000 objective
evaluations; 80 polishes per objective;
3 h wall. Any endpoint with a Type-I
margin < 0, or sampled_nec < 0 at a
significant point (|That| scale > the
SS2 threshold), is CONFIRMED by re-read
(wa both h, audit4 h = 0.0375, and —
if it stands — an SS4-form mp read)
before it is called a break. A confirmed
break is a gate fact (SS9). A confirmed
significant NON-Type-I point (any
objective) is likewise a gate fact: the
completed set is not defended there.

## SS7 R3 — OBSERVER COMPLETENESS

(a) The Type-I premise at gate scope:
typeI_frac == 1.0 over the significant
points of SS2 at both h, and over SS6's
confirmed endpoints.
(b) Uniqueness at the deciding points:
SS4's repair_diag at the 8 panel points
shows exactly one timelike root and no
null root at each.
(c) Sampled-NEC completeness at the
panel points: from each point's float64
That (wa, h = 0.0375), the sampled NEC
minimum over 162 / 642 / 2570 Fibonacci
directions vs the analytic (eigenvalue)
NEC margin at the same tensor: require
sampled(2570) >= analytic - 1e-10 and
sampled(162) >= analytic - 1e-12 (the
subset property, to roundoff); the gaps
and the 162-direction headroom
(sampled(162) - analytic) are reported
per point — the audit's own sampled
statistic's incompleteness at the
deciding points, quantified.
(Amendment A-669-8, filed after the
panel landed: the subset-property
premise above is FALSE as stated, and
the run record shows it. The sampled
minimum is taken over null directions
normalised k0 = 1 in the EULERIAN
frame; the eigenvalue margin is the
same quadratic form normalised in the
EIGENframe. Where That has momentum
components (T_0i != 0 — this candidate
has T_01 = -1.378e-07 at its deciding
point), the two normalisations differ
by the eigenframe boost factor
kappa = min over null directions of
(k0_eig)^2 in (0, 1], so sampled =
kappa x analytic at the minimum, NOT
>= analytic. Measured at MP1: ratio
0.463. The sampled NEC remains an
exact SIGN test (sign(sampled) =
sign(analytic) always), which is the
only form the lineage's legality
clauses ever used it in. SS7(c) as
applied: (i) the sampled sequence
converges as the direction count
grows (162 -> 642 -> 2570); (ii) sign
agreement with the analytic margin at
every panel point; (iii) the ratio
sampled(2570)/analytic in (0, 1]
wherever the analytic margin is
nonzero. The registered form's
failure is preserved in the R3
record.)
(d) The reduction statement: for Type-I
tensors the all-observer conditions are
the eigenvalue margins (SS5(i)); R3's
record assembles (a) + (b) + (c).

## SS8 R4 — THE VERIFICATION APPENDIX

A standalone document (results/
p669_R4_appendix.md) stating plainly:
(1) the gate verifies an existence-layer
snapshot — the four conditions for the
constructed metric's total stress at
gate scope; formation (ladder layer 2),
motion and stability (layer 3) and
causality (layer 4) are NOT addressed;
(2) coverage: the deciding sets are
finite (111,780 points per spacing, the
polish/attack budgets of SS3/SS6, the
dense window [0.8656185899326059, 27.5]);
between-grid behaviour is bounded by
the h-ladders and Richardson reads of
record, not proven;
(3) the metric is defined by float64
spline tables (the construction's own
definition); the mp panel verifies the
deciding points against those same
tables at 50 digits — it does not
verify an analytic profile;
(4) the y[0] flat-direction disclosure
(SS0): the verified object is the built
metric; the parametrisation carries a
coordinate the metric is insensitive
to;
(5) the stress tensor is the Einstein
tensor / 8 pi of the constructed
metric; the gate certifies the four
conditions for that total stress. It
does not exhibit a matter model or
Lagrangian realising the profile, and
the decomposition question belongs to
the supply/mating leg, not this gate;
(6) beta = 0.1363: the configuration is
subluminal; no superluminal, formation,
or traversability claim is made or
implied;
(7) the mass parameter as constructed
(M_target = 6.11288573784887775 in the
construction's units; the builder's
banked M) with no feasibility claim;
(8) any coverage note arising from
SS2-SS7 (recorded, never deciding
items: N1-form flags, undecided panel
points, non-Type-I nonsignificant
points if any).

## SS9 THE VERDICT RULE (exactly one)

GATE-67 PASSES iff ALL of:
(a) EC-669-1..5 pass;
(b) the gate-scope worst >= 0, where the
gate-scope worst = min(SS2's float64
arm, SS3's Type-I polished bottoms,
SS6's confirmed Type-I endpoints);
(c) the completed set is defended at
gate scope (J-669-2): SS2's legality
block legal at both spacings (every
clause, inputs stored) AND the dense
classification CONTINUUM-LEGAL
(EC-669-1);
(d) SS4's panel concurs at every
deciding point (no deciding point
undecided at gate precision, none
discordant);
(e) SS6 finds no confirmed break and no
confirmed significant non-Type-I point;
(f) SS5 closes (or its registered
fallback closes) with its agreement
bands met, and SS7's completeness
record holds (a)-(c);
(g) SS8's appendix is written.
On PASS: assemble the v1.57.0
publication bundle in
results/bundle_v1.57.0/ in gate60's
bundle form (GATE67.md, RESULTS.md,
RELEASE.md draft, README_WHATSNEW.md
draft, MANIFEST.md with sha256 of every
file, code/, sources/) for PARENT
verification. THE COORDINATOR DOES NOT
PUSH, publish, or contact anyone.
GATE-67 FAILS iff any of (b), (c), (d),
(e) fails on the candidate — the memo
states the failing anatomy exactly
(which span/band, clause, point, or
attack, and how deep).
INCOMPLETE, BANKED AND REPORTED iff a
control fails (SS1), an instrument
discrepancy arises (SS4/SS5 bands), or
the fence falls with deciding work
unfinished — the banked state and the
exact resume point stated.

## SS10 BUDGET (registered)

Entry controls: EC-669-1 (1 dense gate +
1 full audit), EC-669-2 (2 confirm runs),
EC-669-3 (the CB panel, ~50 mp reads),
EC-669-4 (1 reader pass), EC-669-5 (1
gate-scope read pair + <= 8 polishes).
Deciding reads: SS2 2 spacings x 2 paths;
SS3 <= 64 polishes (38 registered);
SS4 <= 12 points; SS6 <= 35,000
objective evaluations, <= 400 polishes,
<= 3 h wall; SS5 <= 6 h wall. Full
audits <= 4 in total. Total fence 48 h
from EC-669-1's launch. VM only.

## SS11 DELIVERABLES

results/p669_ec1.json (+ the reproduced
quote/audit records), p669_ec663-4.json,
p669_ec663-cb.json, p669_ec4.json,
p669_dryrun.json (+ its records),
p669_gatescope.json (+ per-h summary
records), p669_gapmap.json,
p669_panel.json, p669_r2.json (+ the
derivation notebook/script and formula
record), p669_r1.json, p669_r3.json,
p669_R4_appendix.md, p669_memo.md; on
PASS, results/bundle_v1.57.0/.
CHECKPOINT669.md maintained throughout.

DESK: NO DATA CONTACT (standing; the
bundle is assembled for the parent's
verification and the desk route only).
