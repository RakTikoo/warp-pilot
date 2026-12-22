# Phase 1145 memo — THE PARTIAL-AMPLITUDE PROBLEM:
# THE GENTLE-SOLVE KILL-TEST AND THE JOINT-SOLVE
# SCOPING

Charged in ledger entry 2223; the scoping's form
amended by the parent follow-up in entry 2224
(phase 1142's F2). Caps 20 audits / 6,000 screens
/ 900 refined — the scoping envelope. Registration:
p1145_registration.md (the amplitude cap multiple
K = 10, the two deciding bars, and the control
list pre-registered on its face).

VERDICTS: the kill-test lands P2 (read (i) fails
at W1, on the D leg at the floor); the joint-solve
scoping lands P3 (the footprint form prices beyond
a chargeable envelope at {109 / 57,978 / 23,599}
expected). Both are stated in full below. Total
spend {2 / 1,094 / 21} against caps {20 / 6,000 /
900} — no cap approached, no guard softened.

## 1. Entry controls — ALL PASS

EC-1145-SPEND and EC-1145-OBJECT pass record-level
(the spend ledger is this phase's own file; the
working path loads at 332 morph writes, its first
276 float-identical to 1136's banked path, its
last 56 on the segment [1.0763314008399953,
1.1263314008399954]; phase 1105's QS record holds
the four crossed keys). EC-1145-FITS: all six
stage-0 ladders (W1/W2/W3 on the 276 and 224
paths) reproduced through 1141's stage-0 code path
at diff 0.0 on every fit value; binding fold mm_ec
everywhere; carrier identical at W1 only.
EC-1145-QS: the beta = 1.08 conviction reproduces
EXACTLY (debt 21, Tier_M_nonvac =
-0.0016529916668299258, bad {lat:24.4656185899:
21}, reposed_ok False). EC spend {2 / 913 / 21}
against the sub-guard {2 / 1,000 / 40}.
(p1145_entry_controls.json.)

## 2. The kill-test — P2, read (i) named

The gentle family is exact by the affine form:
path_alpha = the 276 standing writes + alpha x
(1141's 56 writes). The amplitude discipline was
registered before any probe: M0(alpha) inside
[M0_target, K x M0_target] with K = 10, i.e.
[0.0004154580582363998, 0.004154580582363998].
The scaling control passes at diff 0.0 (alpha = 1
reproduces 1141's banked re-fit: M0 =
0.43936393039957355, c2 = 0.003829539169873739,
crossing = 10.63706586633104).

Thirteen probes. The response is not a tame dial:
at alpha in {0.001, 0.003, 0.01, 0.03, 0.1, 0.3,
0.3487, 0.3760, 0.3831} the fitted M0 is NEGATIVE —
the part-on writes break the frozen floor state
at the W1 radius at almost every amplitude (the
same partial-amplitude sensitivity that convicted
1141 at beta = 1.08, now read at the design
instant itself). The in-band window is narrow:
alpha = 0.4054 reads M0 = 0.0291 (above the cap),
alpha = 0.3831 is already margin-broken, and

  alpha* = 0.3903920636638835
  M0(alpha*) = 0.0014486669238669148  (in band,
             3.49 x the floor)
  c2(alpha*) = 0.0508860216523737    (collapsed
             from 75.63183140161303, x1,486.3)
  crossing = 0.04995693979944637

DECIDING READ (i) FAILS AT W1. The location
returns floor_breaks — there is no E to quote.
The anatomy ladder (p1145_anatomy_w1.json, banked
as an addendum) shows the failure is the D LEG AT
THE FLOOR, not a margin fold: min mm_ec stays
positive at every rung (+0.0014487 at betadot = 0
declining gently to +0.000899 at 0.02), but 10 of
26 directions at the W1 radius are non-Type-I at
EVERY rung, betadot = 0 included. The fitted fold
is margin-true and deciding-irrelevant — the pair
cannot locate off a floor state that is itself
bad. W2 and W3 are ceiling_clean at E = 0.04
(fits M0 = 0.2838 / 0.2839, c2 ~ 0.0008): the
failure is exactly at W1, the well the round was
built for.

The named anatomy, stated plainly: c2's FITTED
collapse does not need the overshoot — it
survives at alpha* with a factor of 1,486. What
needs the overshoot is the SOLVED FLOOR STATE.
1141's cluster solve produced a state that is a
solution at alpha = 1 (and the standing path is
one at alpha = 0); every intermediate amplitude
is an interpolated state, and interpolated states
are not solutions — 1131's lesson and 1141's
conviction in a third form. At alpha* the
interpolation breaks Type-I at the design instant
in 10 directions while leaving every EC margin
positive. The amplitude dial cannot be turned
down on this family; there is no gentle solve in
it at K = 10 (nor, on the probe record, at any
probed amplitude: the only located-clean points
of the family are its two solved endpoints).

DECIDING READ (ii) DID NOT RUN — the registered
order runs it only on a pass of (i); its audits
were not spent. The gentle path is banked as a
kill-test record object (p1145_path_gentle.json),
NOT as a standing path; 1136's 276-write path
remains standing. Kill-test spend {0 / 181 / 0}
(13 probes, 2 refits, 3 locations, the anatomy
ladder) against the sub-guard {10 / 4,200 / 150}.

## 3. The scoping — P3: the footprint joint
## solve prices beyond a chargeable envelope

Per entry 2224, the joint solve is priced in
FOOTPRINT form: each segment's crossed beta
points AND flank radii across its width, with
partial-amp frozen states and flank states as
construction constraints. The flank rule adopted
(registration section 5): R = C u A u L u N, L a
uniform lattice at spacing w/2 = 0.003 over
[min C - 2w, max C + 2w] (w = 0.006), A the
standing-path centres in span, N the named
addresses.

Counting. Needle footprint: centres {24.2156185899,
24.2406185899, 24.250973929} (the 12 inherited
writes the standing path carries verbatim,
segments straddling beta = 1.0), named flanks
{24.245, 24.25, 24.255} — 25 radii x 12 instants
(the grid points in [1.0, 1.045]) = 3,600 jet
rows vs 36 unknowns. Well footprint: 14 centres,
94 radii x 5 instants (beta_j + {1.08, 1.09, 1.1,
1.125}) = 5,640 rows vs 168 unknowns. Stacked:
9,240 rows vs 204 unknowns — 45.3 : 1. In jet
form the footprint system is overdetermined at
every posed write-set size in this family; the
stacked solve is a weighted least-squares DESIGN
instrument and the frozen reads at the footprint
addresses are the ACCEPTANCE (the programme's
standing rule). The scope note of entry 2224 is
carried: the needle is proven on 1129's flight;
the standing path's flank state is unread at
certificate strength, and this scoping claims
neither — the addresses are constraints because
the writes are inherited and the successor's
acceptance instrument will read their flanks.

Price (expected; unit prices are 1141's and
1142's measured actuals, cited in
p1145_scoping.json):
  construction (constraint definition +
    searches + acceptance, 17 instants):
                              {34 / 30,900 / 217}
  QS re-completion, 28 points:
                              {56 / 24,276 / 3,472}
  field re-run:               {0 / 1,800 / 213}
  re-flight (expected):       {19 / 1,002 / 17}
  route (C), needle band
    (480 cells x 41):         {0 / 0 / 19,680}
  TOTAL (needle-band cert):   {109 / 57,978 / 23,599}
  TOTAL (whole-band cert,
    1,152 cells):             {109 / 57,978 / 51,151}
  envelope (flight envelope +
    6-round field):           {118 / 61,876 / 24,589}
Tier 2 (~130,000 refined) is argued out of the
chain: its tranche found no proven off-band
break, and the proven defect lives in the band.

Against the yardsticks — 1141's charged caps
{90 / 33,000 / 4,800} and 1142's {10 / 20,000 /
55,000} — the expected total exceeds on audits
(109 > 90 and > 10), on screens (57,978 > 33,000
and > 20,000), and on refined against 1141
(23,599 > 4,800). That is P3, with the drivers:
(1) the QS re-completion over the full 28-point
grid {56 / 24,276 / 3,472} — ANY needle-
coefficient change (re-solve or compensating
writes on a straddling segment) changes the
assembled spec at every grid point >= 1.0, i.e.
the whole grid; no needle fix has a smaller
dirty scope; (2) constraint definition +
acceptance at 17 posed instants {34 / 28,798 /
0} — the footprint form poses 12 needle instants
where the beta-points form posed none; (3) the
needle-band certificate {0 / 0 / 19,680}, the
acceptance instrument entry 2224 names.

The split, for the record: the blocks are
disjoint in beta ([1.0, 1.045] vs [1.08, beta_j])
and in r ([24.20, 24.26] vs [24.45, 24.70]) with
disjoint write sets, so the programme splits into
a needle phase {80 / 45,291 / 3,675} and a well
phase with the chain {53 / 23,022 / 21,612}. The
split does not rescue chargeability at the
demonstrated scale — each block still exceeds at
least one yardstick axis (the needle block's
screens exceed both yardsticks; the well block's
refined exceeds 1141's caps 4.5x), and the split
costs more in total (QS paid over the well points
twice). The footprint programme is chargeable
only as a multi-phase campaign whose caps are set
above this campaign's demonstrated single-phase
scale — a scale decision above this scoping's
envelope, reported as such. For visibility, the
pre-2224 beta-points-only joint solve priced at
~{64 / 32,200 / 50,000}: the footprint form is
what moves it out of envelope, and the increment
is exactly the needle block plus the full-grid
QS consequence.

Successor acceptance clauses and guard form (as
scoped, p1145_scoping.json): recount no worse at
every posed instant; the frozen deciding read
clean at every (instant, footprint radius); the
QS guard re-completed over the dirty scope it
actually dirties at 1141 stage 2b's bar, stopping
at the first failure; the re-flight accepted by
the route (C) certificate over at minimum the
needle radii band, m leg deciding.

## 4. Incidents

I-1145-1: the scoping script's first run died on
a KeyError (1141's construction record carries no
target list; the well centres were taken from the
working path's own writes). Record-level, no
spend, no read affected; fixed and rerun.
I-1145-2: a RuntimeWarning (invalid value in log)
from the lineage's base-spec construction
(phase752 lib) appears on stderr in the EC and
kill-test runs — standard in this lineage's
operation; every control reproduced at diff 0.0
and no deciding read is affected.
No cap was approached on any axis; no guard was
softened; the coordinator did not append to the
ledger.

## 5. What this decides

The partial-amplitude problem is closed in the
amplitude family: gentleness is not available —
the writes' amplitude is not a dial between two
solutions, it is the difference between a solved
state and an interpolated one, and the
interpolation fails Type-I at the design instant
itself. The joint solve is the only remaining
form, and in the footprint form entry 2224
requires, it is a campaign-scale programme
({109 / 57,978 / 23,599} expected), not a
scoping-envelope charge. The needle and the well
are one genus — point-solved, interval-broken —
and the footprint price is what solving BETWEEN
the points costs, stated exactly.
