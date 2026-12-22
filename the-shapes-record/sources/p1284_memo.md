# Phase 1284 — The Constraint-Solve Across the Band — MEMO

**Verdict: BETWEEN BARS.** Arm A (1281's pose verbatim at
all 54 cancelled points) passes the full audit at **10 of
54 points** — a single contiguous outer block, radii
24.20375…24.20825, every one of its six data sets passing
at every block point (60 passing data sets; primary
min_margin +0.0458…+0.0988, D3n +9.9e-4…+1.33e-2). That
is too few and too confined for K1p (bar: ≥ 12 points
spanning at least half the radial range; the pass span
is 0.0045 against the 0.0165 half-span), and too many
and too spread for K2 (bar: ≤ 5 points, or all passes
inside the D3N-MAX neighbourhood; only 4 of the 10
passes sit inside it). The 1281 pass was **not** a
single-point accident — the solve is a reliable
instrument on the outer block — and it is **not** a
band-wide instrument either: at the other 44 points
every solved data set (264 of 264) fails by TYPE, the
discriminant flipping negative under the solve, exactly
the failure 1281 saw at its two failing points, now
mapped across the whole inner and mid band. The
constraint level itself obstructs nothing anywhere in
the band: all 324 Arm A solves converged (residuals
≤ 1e-30), the second start found the same root at all
54 points, and every primary root sits deep inside the
neighbourhood (distances 5.2e-7…7.0e-5 against the 0.25
bound). Arm B (the widened family at the two failing
points) produces **no full pass at either point**: the
widened family is priced at those points, without
closing them — but its anatomy is sharp (below).
Pointwise jets in stated profile families under a
stated embedding; the matter sector's global
consistency is not posed and 1271 remains a screen.
BREP and 982's member remain NOT FTL-legal at every
outcome. Registration: `p1284_registration.md`;
statement before running: `p1284_plan.json`. Spend:
ONE append-only file, `p1284_spend.jsonl`; cap guard
read inside `charge()` before every charge, projection
guard before every solve.

## 1. Entry controls — ALL PASS

- **Certificate construction**: ρ_A taken from each
  point's `certificate` field in 1271's points file
  reproduces 1281's three hand-coded CERT values
  exactly (COMBO-2 0.0014687432783393373 /
  0.03372145845053224; DUST-2 0.19344226762333125).
- **EC-STACK**: matches 1267/1281's record.
- **EC-JET**: diff 0.0 at all three points.
- **EC-ADM**: evaluator-vs-assembly diffs
  5.22e-54 / 5.10e-68 / 4.18e-53 — bit-identical to
  1281's own banked values; host residuals ≤ 5.4e-51;
  audit reads of host data reproduce 1267's rows at
  diff 0.0.
- **EC-SOLVE**: passes with 1281's exact numbers
  (max |c| = 1.2530941670218176e-43, |F| =
  7.101757770236555e-38, 56 actual residual evals).
- **EC-1281**: 1281's pose re-run through this phase's
  route at the three points — every solve's c
  (nstr-20 strings identical), final residual,
  Jacobian condition, trK−τ, distances, and every
  audit field at **diff 0.0**, all 18 solves; even the
  total residual-evaluation counts match 1281's
  (282 per point).

## 2. Arm A — the band sweep

Per point: extraction, primary solve, second start,
four c_ψ2 family probes — 1281's pose verbatim, sources
from the 1271 certificates (44 COMBO-2, 10 DUST-2).

**Solve behaviour (uniform across the band).** 324/324
solves converged; the second start found the same root
at all 54 points; the family probes converged
everywhere (the satisfying set is a one-parameter
family at every point, as at 1281's three); primary
distances run 5.2e-7 (innermost) to 7.0e-5 (outer
block), monotone in r — corrections minute everywhere,
deep inside the 0.25 neighbourhood. The constraint
system with 1271's priced source has nearby solutions
at **every** cancelled point, not just 1281's three.

**The pass census.** 10/54 points pass, and the pass
is all-or-nothing per point: the dataset-pass
histogram is {0: 44 points, 6: 10 points} — no point
passes on some data sets and fails on others. The
passing primaries read min_margin +0.0458…+0.0988 and
D3n +9.9e-4…+1.33e-2, s = 0.094…0.197.

**The pass map.** The passes are exactly the outer
contiguous run of the cancelled set: indices 44–53,
r = 24.20375, 24.20425, 24.20475, 24.20525, 24.20575,
24.20625, 24.20675, 24.20725, 24.20775 (D3N-MAX),
24.20825. Four of them lie inside the plan's stated
D3N-MAX neighbourhood (|r − 24.20775| ≤ 0.0015);
six lie outside it, extending 0.0040 inward from its
edge. The pass span is 0.0045 of the cancelled set's
0.0330 radial range (13.6%). The boundary is sharp:
the last failing point (r = 24.19675, primary solved
D3n −1.05e-2) and the first passing point
(r = 24.20375, primary solved D3n +9.9e-4) are
separated by a gap in the cancelled set itself (no
cancelled points between them — the host's Type-I set
is interrupted there). The host's own numbers do not
order the boundary: the passing block includes the
point with the band's worst host margin (r = 24.20825,
host min_margin −0.2328) and a point whose host D3n
was 5.5e-8 (r = 24.20475, solved D3n +1.00e-2), while
points with larger host D3n headroom further in
(r = 24.19575, host D3n 1.02e-4) fail. What orders it
is radial position in the outer block, not host
deficit size.

**The failing anatomy.** At all 44 failing points,
every one of the 264 solved data sets is non-Type-I:
the best (least negative) discriminant among all
failing data sets is −4.13e-7, and there are **zero**
Type-I-but-margin-failing data sets in Arm A. The
failure is uniformly the discriminant flip 1281 found
at INNERMOST and MEDIAN-MARGIN — under the solve, the
added density (comparable to the local block scale)
reopens the flux pair. The flip's size grows with r
through the mid band (primary solved D3n from
−4.19e-7 at the innermost point to −1.05e-2 at
r = 24.19675) before the character changes outright
in the outer block.

## 3. Arm B — the wider family at the two failing points

The widening, stated in the plan before reading:
ψ gains two non-centred profiles (centres displaced
by ±w1/2 = ±0.001875, so ∇ψ(P) ≠ 0, with the general
radial jet), and W gains the swirl (angular)
component σ = (ẑ×x)/r_P; 7 unknowns, 4 equations,
solved by minimum-norm Gauss–Newton. Validation
before any widened read: **VB-1** — the widened
builder at zero widening reproduces 1281's builder's
γ and K jets at diff 0.0 at both points; **VB-2** —
the Gauss–Newton solver restricted to the base family
reproduces 1281's primary audit reads at diff 0.0 on
D3n and s (inside the stated 1e-18 comparison bars)
at both points. All 12 widened solves converged.

- **The widened primaries change nothing.** The
  minimum-norm solutions from c = 0 barely use the
  new directions (c_np ≈ c_nm ≈ 3.2e-8 at INNERMOST,
  7.3e-7 at MEDIAN-MARGIN; c_ang ≈ 1e-13/1e-11) and
  reproduce 1281's failures: non-Type-I, D3n
  −4.189e-7 (INNERMOST) and −2.4745e-4
  (MEDIAN-MARGIN). The second starts converge to
  different, far roots **outside** the neighbourhood
  (distances 57.6 and 1.54 against the 0.25 bound) —
  the widened system has a larger solution set; those
  roots count for nothing here and also fail by type.
- **Forcing the non-centred direction restores
  Type-I — and moves the failure to the margins.**
  With c_np (resp. c_nm) frozen at +0.01 and the rest
  re-solved, the data at both points are Type-I with
  healthy discriminants (D3n +0.061…+0.104), inside
  the neighbourhood (distance 0.0188) — the
  discriminant flip is a property of the centred
  sub-family, not of the points. But the restored
  data fail the margins in the measured fingerprint
  pattern: min_margin/s = −0.996 and −0.995 at
  INNERMOST, −0.899 and −0.894 at MEDIAN-MARGIN,
  DEC-bound in all four (min_margin −0.29…−0.34).
  Forcing the direction trades the type failure for
  the margin failure; no probed amplitude passes.
- **The swirl component does nothing at the probed
  amplitude.** With c_ang frozen at ±0.01, the
  re-solved data remain non-Type-I at both points
  (D3n −4.19e-7 / −2.48e-4, the base failure
  unchanged in character); the solutions sit at
  distances 6.42 (INNERMOST, outside) and 0.182
  (MEDIAN-MARGIN, inside).

**Arm B line**: no full pass at either point, so the
widened family (non-centred ψ + angular W, at these
poses and amplitudes) is priced at INNERMOST and
MEDIAN-MARGIN — without closing the points
themselves: the non-centred probes show the type
failure is family-relative, and the question those
points now pose is the margin pattern, not the
discriminant.

## 4. Verdict basis

- **K1p**: requires ≥ 12/54 Arm A passes spanning at
  least half the radial range. **Not met**: 10
  passes, span 0.0045 < 0.0165.
- **K2**: requires ≤ 5 passes, or all passes inside
  the D3N-MAX neighbourhood. **Not met**: 10 passes,
  6 of them outside the neighbourhood.
- Hence **BETWEEN BARS**, with the pass map banked:
  the constraint-solve is a dependable pointwise
  instrument on the outer block of the cancelled set
  (10 contiguous points, 60/60 data sets passing,
  margins +0.046…+0.099) and is uniformly
  type-blocked on the inner 44 — a radial frontier,
  not a point accident and not a band-wide tool.

## 5. Spend and incidents

| axis | spent | cap |
|---|---|---|
| audits | 0 | 40 |
| screens | 17,004 | 120,000 |
| refined | 419 | 12,000 |

Charges: extractions and audits of solved data 1
refined each; residual evaluations 1 screen each at
the actual in-solver count, charged per solve (Arm A
total 15,228 actual evals for 324 solves, ~47/solve —
the same rate as 1281's actuals). The projection
guard (700 per Newton solve, 1500 per Gauss–Newton
solve) ran before every solve and never fired;
`charge()` re-read the cumulative file under lock
before every append and never fired.

- **I-1284-1** (accounting, repaired, no deciding
  read affected): the pose driver's final-residual
  check evaluation (1 per Newton solve, the pattern
  inherited from 1281's driver) is evaluated after
  that solve's charge line. The 343 such evaluations
  (EC-SOLVE 1, EC-1281 18, Arm A 324) were reconciled
  in a single disclosed charge line
  (`reconciliation_I-1284-1`) at the actual count
  before Arm B ran. Charges only ever under-counted,
  by 1 per solve, against ~104k of cap headroom. The
  Arm B driver charges its check evaluation inside
  the solve's count.

## 6. What remains

Decided at scoping depth: the constraint system with
1271's priced source is satisfiable near the host at
all 54 cancelled points (a family everywhere,
well-conditioned, minute corrections); the solved
data pass the full audit exactly on the outer block
of 10 points and fail by type at the other 44; the
widened family at the two named failing points
restores Type-I only by forcing the non-centred
direction, at the price of the fingerprint margin
pattern, and the swirl component is inert at the
probed amplitude. **Not decided, and not charged
here:** (i) whether the outer block's pointwise
solutions join into global fields on the slice — a
construction front would start from this pass map,
with the inner band's discriminant flip (and, under
widening, its margin pattern) as its stated enemy;
(ii) whether still wider families, other amplitudes,
or other profile shapes reach passing data at the
inner points — Arm B prices only the stated widening
at the stated probes; (iii) the matter sector's
global consistency (∇^aT_ab = 0) is not posed; 1271
remains a screen. Nothing here is a member or a
continuum statement. BREP and 982's member remain
NOT FTL-legal at every outcome.

No ledger append by the coordinator; this memo and
`p1284_verdict.json` are the record.
