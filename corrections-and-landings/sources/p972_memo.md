# Phase 972 — THE VALUE-CARRYING DOORWAY SCOPING (HD) — memo

**Verdict: V1 — JOINTLY REALISABLE.** The doorway cluster
is jointly realisable with jet values carried — in the
full-jet form (Tier B): every profile's write gains a
value component j0, the cluster writes sit at width
0.0008, and the coupled solve is posed on the full
12-component jet at each solved radius (values and
derivatives together, neighbour tails inside the solve
through build962's own spline route). The Tier B
construction passes the decided read at β=1 at **all
five cluster radii** (0 bad directions; min-dir D3 and
worst margins reproducing the verified jets' banked
values), passes the guard radius 4.700973929, and reads
**decided 0 over the whole doorway zone at β1**. The
lesser forms fail in measured ways, stated below: the
strict form admits no value-carrying solution at all
(A0), and carrying σ's value alone (A2) still fails at
the two left-cluster radii on the uncarried components.

Registration: `phase972/work/p972_registration.md`
(E-972-1..5). Spend: **audits 1/20, screens 25/8,000,
refined 152/800**. No ledger append.

## 1. The question

962 (D2) face 1: the coupled cluster solve matched
derivative jets to 1e-8, but the searches never control
jet VALUES — neighbour tails set σ = +0.485 at 4.29 /
+0.482 at 4.2906185899 / +0.32 at 4.69–4.6906185899 on
the built state, so the realised metric at the solved
radii is not the verified one (β1 reads 25/26 genuinely
bad at lat 4.29 and mid 4.2906185899). This scoping
re-posed the cluster solve with values carried as
constraints, before any HD construction is re-priced.

## 2. Controls (E-972-3; all pass)

- EC-1: 954's HD doorway jet reproduced by stage 0's
  EC4 path verbatim — min D3 +3.5589868290470505,
  worst margin +0.002315965378159923, match < 1e-9.
- EC-2: the banked 2b spec through genuine build962
  reproduces the memo's realised σ values to < 1e-9
  (+0.4850400189416628, +0.48220953406976796,
  +0.004353982379466008 at 4.300973929, +0.323570669964952,
  +0.32157833187317547, −0.24776311983658278 at the
  guard radius).
- EC-3: the decided β1 reads on the 2b construction
  reproduce — 25 bad at 4.29, 25 at 4.2906185899,
  26 at 4.700973929.
- EC-4 (the mechanism probe): a pure σ-value shift
  (dsg0 = +0.48220953406976796 on 954's verified jet,
  derivatives identical) leaves every EC margin and
  Type-I sign unchanged — the margins scale by exactly
  e^{−2Δσ0} (measured ratio 0.3812045893182714 vs
  0.3812045893182711) — but **flips the adapted-frame
  D3 in 25 of 26 directions**: min-dir D3 goes
  +3.5589868290467335 → −79.8799124107934. So σ0 is a
  similarity direction for the Eulerian EC leg but
  NOT for the adapted-frame criterion: the σ drift
  alone is sufficient to break the doorway's D3 leg,
  and value-carrying is a deciding constraint, not
  bookkeeping.
- EC-5: the full-jet drift table of the 2b construction
  (realised − verified). The seven searched derivative
  components sit on target (cluster maxima 1.0e-8 /
  0.0143, the banked finals). The unsearched components
  drift: at 4.29 — S **−2.433**, σ +0.4850, m2
  **+453.2**, a +0.0369; at 4.2906185899 — S −2.433,
  σ +0.4822, m2 +323.5, a +0.0368; at 4.300973929 —
  m2 −303.5 with S +0.0022, σ +0.00435 (and that radius
  reads clean — the drifts there nearly cancel); at
  4.69 / 4.6906185899 — a −0.4063/−0.4062,
  S −0.1896/−0.1903, σ +0.3236/+0.3216, m2 ±2.41.
- EC-6: the 972 copy-route builder reproduces genuine
  build962's jets at the five radii at max diff 0.0.

## 3. Tier A0 — the strict form admits no solution

In 2b's parametrisation ((j1, j2) per write), each
profile's jet map is block-diagonal and the σ
derivative block is square (10×10): its solution is
UNIQUE, and the σ values it forces are exactly the
drift — σ = +0.4850400190780022 / +0.4822095342082848 /
+0.004353982379956045 / +0.32357066368658033 /
+0.3215783255945222 at the five radii (targets: 0).
The value-inclusive least squares over the 15×10 σ
block can only compromise (residual maxima: values
0.183, derivatives 0.236). **The obstruction is exact:
in the strict form, carrying the derivatives forces
the values; the two cannot be carried together.**
The same block argument applies profile by profile —
every profile's values are forced by its derivative
rows — which is why the deciding tier carries all
four profiles' values, not σ's alone.

## 4. Tier A2 — carrying σ alone is not enough

With σ's writes value-carrying (j0; width scanned,
§6) the σ jet is carried essentially exactly
(σ error 1.3e-19, σ1 1.8e-15, σ2 1.7e-11), the
searched derivatives stay exact — and the decided
β1 read still fails at lat 4.29 and mid 4.2906185899,
**25 bad directions each** (min-dir D3 −1991.7 /
−7733.5), on the components A2 does not carry:
S (−2.433), m2 (+453.2 / +323.5), a (+0.037). The
other three radii pass, with min-dir D3 degraded at
4.69 / 4.6906185899 (+0.893 / +0.901 against the
verified +2.739 — the a and S value drifts at work).
The guard radius still reads 26 bad (A2's da/dm/dS
writes keep 2b's width). At gate scope all five
cluster radii pass. A2 is the measured proof that
face 1 is a full-jet drift, with σ its fiber face —
not a σ-only defect.

## 5. Tier B — the full-jet form carries

Every profile gains j0; rows = all twelve jet
components × five radii (60), solved block-diagonally
(15×15 per profile) against the affine map measured
through build962's spline route, neighbour tails
inside the solve. **The width is a deciding
parameter**: at 2b's width 0.012 each block's smallest
singular value is 8.45e-14 and the measured jet
residual stalls at 1.41e-3 (worst row: σ at
4.2906185899) — the close pair (separation
0.0006185899) is unresolvable at that width through
the float64 spline route. Narrowing the writes
restores the blocks monotonically (σ block: sv_min
8.45e-14 → 8.78e-8; residual 1.41e-3 → 4.5e-5 →
1.6e-6 → 1.1e-8 → **1.7e-11 at width 0.0008**). At
width 0.0008 for all four profiles the assembled
construction's realised jets equal the verified jets
to ≤ 8.4e-9 in every component (largest: a2 7.6e-9,
S2 8.4e-9; σ 1.3e-19, m2 9.4e-13). Write coefficients
stay moderate (j0 ≤ 1.1e-3, |j1| ≤ 5.0, |j2| ≤ 2.5e4).

The decided read at β=1 (E-962-3 form, MP governing;
pass = 0 bad + min-dir D3 > 0 + worst margin ≥ 0):

| radius | bad | min-dir D3 | worst margin | verified (D3 / margin) |
|---|---|---|---|---|
| 4.29 | 0 | +2.281039288615399 | +0.428098 | +2.2810392917196536 / +0.428098 |
| 4.2906185899 | 0 | +12.14499340599452 | +0.414308 | +12.144993406016464 / +0.414308 |
| 4.300973929 | 0 | +3.2143688642101997 | +0.298391 | +3.214368859269504 / +0.298391 |
| 4.69 | 0 | +2.7387787269791204 | +0.627159 | +2.7387787311050933 / +0.627159 |
| 4.6906185899 | 0 | +2.7388012174448604 | +0.627154 | +2.738801217463787 / +0.627154 |
| 4.700973929 (guard) | 0 | +5.4e-41 | +5.0e-07 | settled clean |

Gate scope (β = 0.1363): all five cluster radii pass.
**Doorway zone at β1: decided total 0** over all 30
sample radii — 962's σ-spline tail face at
4.3156185899 does not appear on this construction
(the narrow writes' grid values vanish outside
±0.0008 of the centres). Φ over the doorway span
[4.2, 4.9]: **[0.997321401447317, 1.0039567444449593]**
— inside the fiber band [0.25, 4.0] to 4e-3 (962's
constructed member read [0.0757, 2.6482]).

## 6. The construction consequence (the HD redesign)

Face 1 is discharged as a build component, priced
from this scoping's measurements:

1. **Value-carrying writes**: build962's write spec
   gains a `j0` field on every profile — the profile
   (j0 + j1 x + (j2/2)x²)·B̃(x/w). At j0 = 0 the form
   reduces to the current one exactly (EC-6, diff
   0.0). This is 962 memo §7 reopening (i), now with
   the deciding tier measured: j0 on σ alone does
   NOT suffice (§4); all four profiles carry.
2. **The full-jet cluster solve**: pose the coupled
   solve on all twelve jet components per radius,
   the affine map measured through build962's own
   spline route (15 unit probes per profile), tails
   inside the solve by construction.
3. **The width rule**: cluster write width ≲ the
   cluster's minimum centre separation (working
   point 0.0008 vs the close pair's 0.0006185899);
   acceptance statistics = the block's smallest
   singular value (≥ ~1e-7 at the working width,
   against 8.5e-14 at 0.012) and the builder-measured
   jet residual (carry bar ≤ 1e-8; Tier B landed
   ≤ 8.4e-9). Float64 solves suffice at the working
   width; exact-arithmetic (mp) solves are the
   wider-width fallback (they carried σ to 1.1e-8
   at width 0.0015).
4. **Price**: the solve is jet algebra — under
   E-962-9 accounting it charges no audits, screens
   or refined (this entire scoping, controls and
   decided reads included, spent 1 audit / 25
   screens / 152 refined; the solves themselves are
   15 spline rebuilds per profile per width, minutes
   of wall time). A redesigned doorway stage prices
   as 962's stage 2b priced (searches ≈ 8 screens
   per radius) plus one decided zone read per round
   (1 audit per scope). No new charge class.

## 7. Scope fences

This is a scoping of the doorway cluster only, at
jet/cluster level. It does NOT decide: 962's face 2
(the S-redesign ramp trades at band_right / cf_17p4),
the band_left and deep design passes (never run),
or the member floors F1–F8 on a whole-member
construction — the Tier B construction is a cluster
construction on the host member, not a member, and
nothing here banks. The guard radius's β1 pass is at
host scale (min-dir D3 +5.4e-41, worst margin
+5.0e-07), not a designed margin. The width rule is
measured at this cluster (separation 0.0006185899);
other clusters price their own scan. Within those
fences, face 1's question is decided: **the doorway
cluster is jointly realisable when jet values are
carried.**

DESK: NO DATA CONTACT.
