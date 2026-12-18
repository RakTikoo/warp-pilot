# Phase 977 — THE HD ASSEMBLY REPAIR — MEMO

Charge: 973's three faces, in its memo's pricing order —
the deep apron, the deep guard, band_left — then the
assembly in 973 stage 5's form, floors F1–F8 + guards in
962's form, and on a clean assembly the acceleration path.
Build form: build973 unchanged (E-977-1, p973-hd-fulljet).
Registration: `phase977/work/p977_registration.md`
(E-977-1..8). All deciding reads float64-exact through
900's exact instrument at true abscissae in 965's uniform
form, with the E-977-3 instrument repair active
throughout; NO f64-fallback decision stands anywhere in
this phase's record.

## VERDICT: D2 — THE REPAIR IS BOUNDED

Bounded by ONE named face, measured three ways: **the
build form's spline representation at exactly-vacuum
and hairline points.** Every zone-level repair charged
landed. The assembled member's entire decided debt —
**gate 416 / β1 441** — sits in sixteen exactly-vacuum
radii of the deep inner band (416 at each scope) and at
one hairline radius at β1 (25). The doorway, band_left,
band_right, cf_17p4 and cluster zones all read **0 at
both scopes**; the on-lattice set reads 0/0; the 50
band/deep design centres all carry. NO MEMBER BANKS
(floors F1/F2/F4/F5/F6 and guard (a) refuse on the
representation debt alone); stage 6 (the acceleration
path) did not run, charged only on a banked member.
973's D2 stands superseded as the live HD record by
this assembly: 973's 260/260 in three local addresses
is now 416/441 in one representation face — the zone
debt is gone; what remains was underneath it.

## THE INSTRUMENT (E-977-3) — REPAIRED, AND 973's RECORD COMPLETED

973's stage 5 left seven apron radii decided by the f64
screen alone (`exact_failed`: the exact classifier's
root finder did not converge). Diagnosis: the failing
call is `mp.polyroots(coeffs, maxsteps=200,
extraprec=80)` inside `g66_mp._charpoly_roots`; 973's
in-process raise patched the module-level polyroots
default, which the explicit maxsteps=200 argument
overrides. At the diagnosed point (r = 1.8156185899,
gate, dir 0) the charpoly coefficients' log10
magnitudes are [0, −185.8, −372.1, −558.9, −749.5] —
a near-zero tensor, all four eigenvalues ~1e-187.
REPAIR: maxsteps = 2000 at extraprec 80 (the smallest
tried budget that converges), installed in-process as
a replacement of `_charpoly_roots` with identical
algebra; the repaired spectrum cross-checks against
the mp.eig spectrum to 4.02e-51. With the repair
active, **all seven radii × both scopes re-decide
26/26 BAD through the exact instrument** — the f64
screen's verdict is confirmed exactly, and 973's
record now contains no f64-fallback decisions. The
repair was active for every deciding read in this
phase, including the EC-4 no-change control (973's
assembled reads reproduce exactly with it).

## FACE 1 — THE DEEP APRON: THE MECHANISM IS THE REPRESENTATION

The brief's presumed mechanism (the innermost writes'
tails breaking vacuum radii) is REFUTED as stated, and
the true one measured. On the empty build (≡ the base
builder) the eight apron radii are EXACTLY VACUUM —
jets identically (a const, all derivatives and σ
exactly 0) — and decide 0 at both scopes. The deep
writes move their 12-jets by < 1e-14. What breaks them
is the ASSEMBLED build's rebuilt profile splines,
which carry the writes' spline tails into the flat
interior at the ~1e-186 scale (at 1.8156185899:
a1 −1.6e-191, a2 +3.5e-187, m2 +4.3e-187,
S2 −3.4e-186, σ2 −6.4e-186; SEC margin −4.68e-187),
and the decided read counts the residual tensor's
sign structure as 26/26 bad. The design ran as charged
(apron radii as centres carrying the background jets;
all three solve attempts): the centres' jets are
carried to residual ≤ 1e-8 trivially (the writes do
not touch them), and the decided read still arbitrates
26/26 — at SIXTEEN band radii [1.6406185899 …
1.8906185899], not eight: the pollution spans the
whole flat band inside the innermost write. **No
write design inside this build form can repair a
point its own representation pollutes.** This is the
967/968 disease in a third form (there: the tail
edge; here: the flat interior).

## FACE 2 — THE DEEP GUARD: A HAIRLINE POINT UNDER REPRESENTATION NOISE

The guard 2.6406185899's anatomy is sharper than
973's rank-deficiency framing. Its β1 worst margins
on the clean doorway build are **+2.89e-13 (SEC) /
+1.04e-12** — a hairline point. Three registered
attempts ran (joint constraint rows; rows weighted
×10; guard as centre):

- Attempt 0 (constraint rows, width 0.0004): the
  solve holds the guard jet to residual 1.8e-09
  (constraint residual 1.83e-09) — and the decided
  read is **gate 0 / β1 25**: the assembled splines'
  own tail noise at the guard (S2 moved 1.8e-9) is
  ~10⁴× the margin scale and flips β1.
- Attempt 2 (guard as centre): additionally carries
  the close-pair rank deficiency — assembled
  residual **5.47e-04**, digit-for-digit 973's deep2
  restoration number (the pair 2.64 / 2.6406185899,
  0.0006185899 apart; the builder grid at 0.00025 is
  already finer than the separation, so the
  deficiency is in the bump map, not the grid — the
  brief's finer-grid fallback is discharged by that
  measurement). Read: 26/26 both scopes.

The guard cannot be protected by any jet-level solve
in this build form: its margins (~1e-13) sit four
orders below the representation's noise at its own
address (~1e-9). The 50 band/deep design centres
themselves ALL CARRY (attempt 2's decided read: no
centre failing) — the design machinery works; only
the representation's victims fail.

## FACE 3 — BAND_LEFT: REPAIRED, ON THE PRIMARY PASS

The full-jet search at 12.650973929 over the eleven
pert keys (972's Tier B form, values included) found
a strongly feasible jet at the first attempt:
**min D3 +181.9 at β1, worst margin +1.343, Type-I
26/26** (the decisive components are the value keys
the 7-key form lacked: dm0 +0.665, with dsg0
+0.00071, da0 +3.44, da2 +83.4, ds2 +128.7,
dsg2 −64.3). The cluster solve carried all nine
targets with that jet substituted at the ramp
radius, and the decided zone read is **0 bad at both
scopes, guards clean — round 0, no fallback needed.**
973's 26 at this radius is discharged: the face was
a jet-space restriction, exactly as charged.

## THE ASSEMBLY (E-977-6)

Assembled: doorway stage (973) + band_right (973) +
cf_17p4 (973) + band_left (977 primary, 36 writes +
the [12.45, 12.68] redesign) + deep (977 attempt 0's
write set, 240 writes — chosen over the final
attempt's by the guard's decided reads, gate 0/β1 25
vs 26/26; the choice and its evidence are on the
face of `p977_deep_anatomy.json`). The all-zones
joint re-solve did NOT fire: the local repairs did
not interact (each zone reads 0 independently in the
assembly).

**Uniform recount (1,627 radii, both scopes, repair
active, no f64 fallback):**

| scope | total | doorway | band_left | band_right | cf_17p4 | cluster | deep band | guard (band zone) | lattice |
|---|---|---|---|---|---|---|---|---|---|
| gate | **416** | 0 | 0 | 0 | 0 | 0 | 416 | 0 | 0 |
| β1 | **441** | 0 | 0 | 0 | 0 | 0 | 416 | 25 | 0 |

Tier M: gate −3.128e-12, β1 −9.444e-12 — set at the
guard (its DEC margin), NOT at the apron (whose
margins, ~−1e-187, are larger). β1 legality block
per-EC minima: NEC −5.57e-13, WEC −5.69e-13,
SEC −5.57e-13, DEC −9.44e-12 (the guard's margins,
sign-flipped by the representation noise); Type-I
fraction (f64) 0.99882. Shell clause: sampled NEC
min +2.79e-07 (gate) / +1.57e-08 (β1) over the shell
zones — clean. **F7 PASSES** (R_STAR at β = 2.0:
Type-I, DEC +4.898e-07 — 973's number). **F8
PASSES** (Φ ∈ [0.98679, 1.01315] over the member,
inside [0.25, 4.0]; σ finite; edge maxima banked).
**F3 PASSES** (lattice 0/0). F1, F2, F4, F5, F6
refuse on the representation debt; guard (a) refuses
with exactly 33 breaks — the 16 band radii at both
scopes plus the guard at β1, each settled 0. Guards
(b) (σ tails at other zones' targets) are banked in
the stage-5 record. **No member banks; the carriage
test is the floors battery in this build form's
standing form, and it refuses on F1/F2/F4/F5/F6 +
guard (a).**

## THE BOUND, STATED EXACTLY, AND ITS EXITS

D2 is a verdict on THIS BUILD FORM (build973:
writes carried as grid splines through PPoly
rebuilds), not on the HD class — the class's zones
all carry at member level in this very assembly.
The refusing face: radii whose true state is vacuum
or hairline (margins ≲ 1e-12) cannot survive a
representation that perturbs their jets at
1e-186–1e-9 by construction. Two priced exits,
either sufficient on the measured anatomy:

(i) **An analytic-write build form** — writes
evaluated in closed form (972's `write_eval_ext`)
instead of through grid splines, so background
jets at untouched addresses are reproduced
EXACTLY (diff 0.0): the apron radii stay vacuum
and decide 0; the guard keeps its background jet
and its +1e-12 margins. Blocked inside the
current form because the audit routes require
true PPoly objects (`L900._spline_fns` /
`_ppoly_eval_mp`); it is a build-form change and
therefore a new charge, not a 977 repair.
(ii) **A vacuum/hairline-recognition ruling for
the recount** — the entry-2020 C3-repose
analogue: radii whose assembled tensor is
representation-noise about an exactly-vacuum or
background state are decided on that state. A
parent ruling, not a coordinator's call; NOT
taken here — every radius in this record is
decided on the assembled build as built.

## ANTI-LOOP ACCOUNTING

962 (four faces) → 972 (face 1's mechanism: the
full-jet form) → 973 (three faces discharged; three
local addresses) → 977 (band_left discharged
outright; the deep faces reduced to one
representation mechanism, measured at both its
scales). No face was re-run in its previous form:
each attempt here carried a new element (the
instrument repair, the constraint-row posing, the
full-jet ramp search). The HD line's next step is
not a fifth construction in this build form; it is
exit (i) or (ii) above.

## INCIDENTS

- A VM restart killed the first deep-stage run
  mid-scan (~50 min of unbanked solve lost). The
  driver was restructured to per-width banking
  (a restart now loses at most one width) and
  relaunched; all banked records verified on
  resume. The phase's spend accounting stayed in
  the one append-only file throughout
  (`p977_spend.jsonl`, mirrored after every
  stage) — no spend was lost or double-counted.
- The deep driver's first screen gate stopped the
  attempt sequence after attempt 0 (a cost-
  discipline rule of the driver's, contradicting
  the registration's attempt order). Corrected:
  the gate now skips only that attempt's decided
  read; the registered sequence ran in full.
- The coordinator's stage-0 apron diagnostic
  initially mis-stated the apron radii as
  "carrying a 1e-186 tensor on the host"; the
  corrected measurement (exactly vacuum on the
  native representation; pollution only in the
  assembled rebuild) is what §Face 1 records.

## SPEND

Total: **10 / 180 audits, 2,343 / 85,000 screens,
2,281 / 9,000 refined** — inside caps at every
stage (stage 0: 0/14/520; deep: 2/353/884;
band_left: 2/280/0; assembly: 6/1,696/877). Entry
controls EC-1..EC-5 all pass (EC-2 at diff 0.0;
EC-3 ≤ 8.41e-09/component; EC-4 reproduces 973's
assembled reads exactly with the repair active;
EC-5 at diff 0.0).

## DELIVERABLES

`p977_memo.md` (this file), `p977_verdict.json`,
`p977_entry.json`, `p977_instrument.json`,
`p977_apron_anatomy.json`, `p977_deep_anatomy.json`,
`p977_design_deep.json`, `p977_design_band_left.json`,
`p977_spec_working.json` (the assembled spec),
`p977_stage5.json` + `p977_stage5_partial.json`
(the full recount), `p977_spend.jsonl`.

DESK: NO DATA CONTACT.
