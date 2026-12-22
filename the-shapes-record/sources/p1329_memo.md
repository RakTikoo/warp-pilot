# Phase 1329 — the re-spaced tiling: does re-spacing the placements lift the face shell?

**Verdict: K2 FAIL on its letter.** No stated variant passes all 39
addresses, none cures all 10 B0-failing addresses, and none clears the
9-address span. The re-spacing freedom at this centre is now
characterised, and it is a trading freedom, not a paying one: every
variant cures the top of the span, no variant cures the middle, every
variant breaks B0-passing addresses somewhere else, and the best net
over the bare tiling is +1 address (30/39 vs B0's 29/39). Per K2's
letter, the face's remainder rests on this sharper record.

## Entry controls (all reproductions at diff 0.0)

- **EC-STACK:** python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 / mpmath
  1.3.0 / sympy 1.14.0 — exact match with the lineage record.
- **EC-1327:** 1327's B0 39-address baseline record (1325's 33 base
  addresses + the 6 guard-extension addresses) reproduced through
  1325's own code path (`p1325_lib.covered_host` + `audit_face_w`),
  max abs diff **0.0** on every compared field, 39/39 rows.
- **EC-1310:** the test centre's 6 tiling rows of `p1310_reads.json`
  re-read through 1310's tiling exactly as built, max abs diff **0.0**,
  including the named failing shoulder row column|0.25 (w = 0.001875,
  margin −96.1209, DEC-bound) reproduced exactly.

## The pose (as stated in the plan, before building)

At the test centre only (window pairs 81–83), the local tiling is
rebuilt with 1310's pair geometry verbatim (hw = 1e-4, k = 4, 1279's
group spec) under four re-spacing rules; every pair outside the window
is 1310's verbatim, and a window pair whose aim is unchanged keeps its
verbatim float centres. Each variant was asserted through two
no-charge static checks before its charge: the spec check (write
specs = N copies of 1279's pair specs at k = 4 modulo centre; centres
seen exactly the stated list) and the coverage check in exact decimals
— **S1**: no B0-failing address sits at a measured shoulder offset
{2, 2.5, 3, 7, 7.5, 8}e-5 on the aim side of any group centre;
**S2**: every read address within 3e-4 of some pair aim (1309's
measured support). Applied to 1310's tiling as built, S1 returns
exactly the 10 B0-failing addresses, each violated by exactly one of
pair 82's centres — the check reproduces the shell map. All four
variants pass S1 and S2. The variants:

- **V1 GAP** — pair 82 removed; pairs 81/83 drawn in 5e-5 (aims
  0.00155, 0.00205). The span falls in a 5e-4 inter-pair gap, every
  span address on the outer side of both bracketing centres.
- **V2 STRETCH** — pair 82 displaced +2e-4 (aim 0.002, centres 0.0019,
  0.0021); pair 83 removed; pair 81 verbatim. The test centre stays a
  centre, its aim now above it; the span lies on its outer side.
- **V3 THREAD-A** — pair 82 replaced by a pair aimed at the failing
  address 0.001825 (centres 0.001725, 0.001925): the outlier becomes
  a centre, a failing address becomes an aim, the rest of the span
  threaded through the measured passing offset windows.
- **V4 THREAD-B** — the mirror thread: a pair aimed at 0.001775
  (centres 0.001675, 0.001875): the top failing address's neighbour
  becomes a centre.

## Results — every variant trades, none pays

B0 baseline: 29/39 pass; the 10 failing margins −31.95…−126.81, all
DEC-bound, Type-I. All failing rows in every variant are likewise
DEC-bound and Type-I.

| variant | pass | cured of the 10 | breaks |
|---|---|---|---|
| V1 GAP | 30/39 | 0.001725, 0.00187, 0.001875, 0.00188 | 0.00197, 0.001975, 0.00198 |
| V2 STRETCH | 30/39 | 0.00182, 0.001825, 0.00183, 0.00187, 0.001875, 0.00188 | 0.00191–0.00194 (5) |
| V3 THREAD-A | 25/39 | 0.001725, 0.00187, 0.001875, 0.00188 | 8, incl. the centre 0.0019 |
| V4 THREAD-B | 28/39 | 0.001725, 0.00187, 0.001875, 0.00188 | 5, incl. 0.0017 |

**The top of the span is placement-owned; the middle is not.** The
three top addresses (0.00187, 0.001875, 0.00188) are cured by every
variant — their B0 failure was pair 82's plus-centre shoulder, and
every re-spacing moves or replaces that centre. But the middle span
0.00177–0.00178 is cured by **no** variant, and 0.00182–0.00183 only
by V2. This holds even in V1, where pair 82 is gone entirely, the
span sits in a wide inter-pair gap on outer sides only, and the
static shoulder check is clean: the middle span still fails at
B0-like margins (−129.94, −99.49, −45.33, −43.89, −97.53, −127.71).
The wrong-signed DEC delivery is the generic state of the
inter-centre region, not a band at the measured shoulder offsets:
B0's passing interior addresses are the exceptions (the near-centre
windows and the aim), and widening the gap exposes more of the
generic region rather than less. The reads underline it — V1's and
V2's rows repeat digit-for-digit under the 5e-5 translation between
their upper centres (V1 at 0.00187/0.001875/0.00188 = V2 at
0.00182/0.001825/0.00183 = +9.04/+7.80/+6.67; V1's breaks at
0.00197/0.001975/0.00198 = V2's at 0.00192/0.001925/0.00193 =
−169.65/−141.71/−89.28): the read pattern is a rigid stencil of the
local centre geometry. Re-spacing translates the stencil; it does
not dissolve it.

**Centres cure; aims do not.** In the thread variants, a failing
address made into a group centre is cured (0.001725 in V3, +24.72;
0.001875 in V4, +24.35), but a failing address made into a pair's
aim is not (0.001825 in V3 reads −88.22, vs B0's −85.27; 0.001775 in
V4 reads −86.84, vs B0's −83.58). The aim's pass in the uniform
tiling is a property of the lattice around it, not of the pair alone.

**Every variant's breaks are the moved centres' own shoulder
bands.** V1: the drawn-in pair 83's minus-centre (0.00195) claims
0.00197–0.00198 above it (+2e-5…+3e-5, aim side). V2: the displaced
centre 0.0019, its aim flipped above it, claims 0.00191–0.00194.
V3: the new minus-centre claims 0.001745–0.001755 below it, and the
new plus-centre claims 0.00189–0.00191 — including the test centre
0.0019 at −112.64, the plan's named risk, digit-for-digit 1325's S4
break at the same address under the same local geometry. V4: the
new minus-centre claims 0.0017 (the named risk, −114.50) and the
new plus-centre claims 0.001845–0.00186 below it. The static S1
check, which audits only the failing span, passes every variant;
the breaks land on B0-passing addresses the check does not audit —
the acceptance-set lesson of 1310/1311 in a new seat: a placement
rule stated over the failing set alone does not see the whole
column.

## What this closes, and what remains

The face shell's escape routes on the anchor record are now five for
five negative, each for a measured reason: the centred third (1299,
exactly null), the two-dose chain (1311, strengthens the shoulder),
the aimed pair (1325, delivers but its shoulder breaks a control),
the narrow pair (1327, the delivery falls with the width), and the
re-spaced tiling (here: the shell is not a placement defect — the
inter-centre region is generically wrong-signed, centres carry their
shoulder bands wherever they are placed, and an aim seat protects
an address only inside the uniform lattice). 1310's tiling stands as
the face's tiling (622/626); its unpaid remainder is the shoulder
shell, now measured at this centre under four re-spacings as well as
four covers. No full-column re-tiling is priced (that was K1p's
branch). The face's remainder rests on this record.

Scope, as registered: a stage-0 kill-test at one centre of a test
disc at β = 1.0, sampled strength. Nothing here uses or seeks
negative energy or any sector outside the live list. BREP and 982's
member remain **NOT FTL-legal** at every outcome.

## Spend and incidents

201 refined total (EC 45 = EC-1327 39 + EC-1310 6 + EC-STACK 0;
pose 156 = 4 variants × 39), exactly the plan's projected total,
against caps {40 audits / 120,000 screens / 3,000 refined};
0 audits, 0 screens. One append-only spend file
(`phase1329/results/p1329_spend.jsonl`), verified as this phase's
own before the first charge; the cap guard read the cumulative file
inside `charge()` on every charge path, each charge appended before
the reads it guarded; every variant's static spec check and static
coverage check passed before its charge; read rows banked
append-only per row as they completed; both drivers ran detached
under setsid. **No incidents.** The ledger was not touched.
