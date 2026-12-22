# Phase 1308 — Memo: the dose taper at the chain's terminating end

**Verdict: K1p POSITIVE.** A taper in the family stated in the plan
before reading closes the segment: scaling pair@−0.0025's dose by
**f = 1/4** (k 77.228 → 19.307), every other pair at its banked
shaped dose, makes **all 8 segment addresses pass simultaneously** —
and with 1303's census, **the disc's rim strip is paid in full,
207/207 addresses, at sampled strength**. The disc's remaining bill
among the censused surfaces is exactly the front/back hairline
(entry 2526).

Spend {0 audits / 0 screens / 130 refined} vs caps {40 / 120,000 /
6,000} — exactly the plan's projection (EC 42 + taper reads 88).
No incidents.

## Entry controls — all pass at diff 0.0

- **EC-STACK** exact.
- **EC-1304**: all 31 of 1304's limb B rows (7 aims + 12 written
  centres + 12 unwritten comparators) reproduced through 1304's own
  code path, max abs diff 0.0.
- **EC-1305**: 1305's 8 census rows under the untapered shaped chain
  **and** its three diagnostic reads at δ = −0.00255 (chain-minus-
  deepest-pair; deepest + pair@−0.00245; deepest + pair@−0.0025),
  rebuilt from the stated pair subsets through p1305_lib — all at
  max abs diff 0.0, including the failing deepest address itself
  (flux02 = s = +1003.748, D3n −1.141e7).
- Static check (no charge): the tapered builder at all factors 1.0
  reproduces 1305's write-spec multiset exactly; write count 96.

## The taper family (stated in p1308_plan.json before reading)

- **Family A** — pair@−0.0025's dose × f, f ∈ {1/2, 1/4, 1/8, 1/16,
  1/32, 0}; all other pairs at banked shaped doses.
- **Family B** — graded over the last three pairs: pair@−0.0025 × f,
  pair@−0.00245 × f^½, pair@−0.0024 × f^¼, f ∈ {1/2, …, 1/32}.

Under each taper, the full segment read (all 8 addresses, 1302's rim
formation). A taper counts only if all 8 pass simultaneously.

## Results

**9 of 11 tapers close the segment.** The only failures, in both
families, are at f = 1/2, and the only failing address is the
deepest one. Winning tapers: A at f ∈ {1/4, 1/8, 1/16, 1/32, 0};
B at f ∈ {1/4, 1/8, 1/16, 1/32}. Headline (first in the plan's
listed order): **A, f = 1/4**.

Under the headline taper, every address is Type-I with im/s =
0.0000; margins run +507.80 (the deepest address — the segment
minimum) to +4946.66 (the canceller's own address); min D3n
+2.12e4 (at δ = −0.0022). The join control δ = −0.00225 passes at
+728.67 (vs +1082.67 untapered) — the join to 1303's fixed-dose
territory stays clean under the taper.

**The canceller's own address is never at risk.** Pair@−0.0025
passes its own address at every taper in both families — margin
+5094 at A f = 1/2, +4947 at the headline f = 1/4, and still +4799
at f = 0, where its own pair is removed entirely and the address is
carried wholly by its neighbours' cover. The headroom the anatomy
promised (1305: +5388 untapered) is real and deep.

**Family A is the better instrument.** Family B's extra cuts into
pair@−0.00245 and pair@−0.0024 buy nothing at the deepest address
(its reads track family A's closely) and cost margin at the upper
addresses — B's segment minimum falls to +31.8 at f = 1/32, against
family A's +420.6 at f = 0. The interference is a one-pair affair;
the taper should touch one pair.

## The taper curve (banked at every outcome; here it is the cure's shape)

The deepest address δ = −0.00255 against pair@−0.0025's effective
dose (family A; the f = 1 point is 1305's banked census row,
reproduced by EC-1305):

| f | k_eff | diag[0] at −0.00255 | im/s | margin | D3n | verdict |
|---|------:|------:|------:|------:|------:|---|
| 1 | 77.228 | −44.7 | 0.9984 | — | −1.14e7 | fail (annihilated) |
| 1/2 | 38.614 | −1786.1 | 0.5287 | — | −1.19e6 | fail (still flux-poisoned) |
| 1/4 | 19.307 | −2656.9 | 0.0000 | +507.80 | +2.45e5 | **pass** |
| 1/8 | 9.654 | −3092.3 | 0.0000 | +1053.70 | +4.01e5 | pass |
| 1/16 | 4.827 | −3310.0 | 0.0000 | +1275.51 | +4.42e5 | pass |
| 1/32 | 2.413 | −3418.9 | 0.0000 | +1379.59 | +4.57e5 | pass |
| 0 | 0.0 | −3527.8 | 0.0000 | +1480.16 | +4.69e5 | pass |

The curve is monotone in every field. Two features worth the
record: (i) halving the canceller is **not** enough — at f = 1/2 the
delivered diag[0] is already −1786, yet the block is still
non-Type-I at im/s 0.53: the shoulder delivery poisons the flux
channel beyond its diag[0] component, and the conversion needs the
full quartering. (ii) The threshold sits between k_eff 38.6 and
19.3 — i.e. the deepest pair (k = 407.6) tolerates a neighbour up
to roughly **1/20 of its own dose** before the shoulder delivery
breaks it; 1305's untapered step was 1/5.3.

## The price

At the headline taper: **96 writes** for the segment (unchanged —
the taper scales doses, it does not add writes). Written scale
across the 8 census reads: **max s 7710.05** (at δ = −0.0025),
**median s 2172.77**. (Against 1305's untapered segment: max
8384.84, median 1798.04 — the taper slightly lowers the peak
written scale while raising the median, since the deepest
address's own delivery is no longer annihilated and re-spent.)

## What this closes, and what it does not

The rim strip's last unpaid address is paid — not by a new
mechanism, but by grading the chain where the dose law's own
gradient was steepest. The dose-gradient interference is thereby
priced as a **taperable** defect, not a chain limit: it appears at
a ~5× dose step and is cured at a ~20× step-down of the
neighbouring dose, at zero write-count cost. Whether still steeper
dose gradients elsewhere (a sharper edge, a deeper segment) stay
taperable is not read here.

Remainders, unchanged: the second lobe; the ρ_e = 0.075 and
transverse rims (priced by 1296, unanchored); the front/back
hairline (entry 2526) — now the disc's only unpaid bill among the
censused surfaces; other angles; the speed sweep; the continuum
defence; realisation. Addresses above the segment top were not
re-read under the tapers (named in the plan: they belong to 1303's
fixed-dose census territory; the join control inside the segment
was re-read under every taper and passes under all winners).

**No member standing moved: BREP and 982's member remain NOT
FTL-legal.** A paid rim strip is not a legal shape.
