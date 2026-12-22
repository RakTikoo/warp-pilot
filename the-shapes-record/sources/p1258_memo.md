# Phase 1258 — Memo: the minimal-amplitude DISP

**Verdict: K2 FAIL.** No radius achieves centre-cure and interior-clean
at any measured amplitude. The DISP form closes for adoption with the
four trade-off curves banked (`p1258_curve.json`). No guard was due.
Spend {0 audits / 0 screens / 7,691 refined} vs caps {40 / 200,000 /
8,000}.

## Entry controls — ALL PASS at diff 0.0

- **EC-STACK**: python 3.12.3 / numpy 2.5.5 / scipy 1.18.1 /
  sympy 1.14.0 / mpmath 1.3.0, dps 30 route.
- **EC-CURE** (208 refined): the per-radius cure builders reproduce
  1249's banked deciding reads at all four radii, both betas, 26 dirs —
  0 diffs on every compared field (worst D3n +169.366/+169.381,
  +315.083/+376.468, +143.295/+220.685, +169.578/+169.578).
- **EC-INTERIOR** (1,040 refined): the registered subset of 1250's
  72-point interior set (per write: offsets {−0.0001, −0.00005, 0,
  +0.00005, +0.0001} × both betas = 40 points, covering every write) on
  the combined builder reproduces 1250's acceptance point summaries at
  diff 0.0 on every field present in the banked record. (24 of 1250's
  points predate the `n_dirs_no_margin` field; absent fields were
  noted, never compared — see I-1258-1.)

## The ladders (registered in `p1258_plan.json` before any read)

DISP− (centre r − 0.0001, k < 0, 1249's direction verbatim) at every
radius. Fresh rungs: dust radii {−0.0625, −0.015625, −0.00390625} plus
one amendment rung {−0.0009765625} each (banked in
`p1258_plan_amendment.json` before its reads, funded by the unspent
guard headroom); flux radii {−22, −21} and {−19, −18}. Each rung: the
centre deciding read (26 dirs, both betas) and the full 1250 interior
point set at mp (18 points). Anchor rungs are banked data, EC-verified
in this phase: k = 0 (1249's EC-EDGE-4 centre reads; 1250's bare-BREP
interior baseline) and k = cure point (1249's ladder centre reads;
1250's combined interior — the four writes' supports are pairwise
disjoint, centres 0.003 apart at half-width 0.0001, and the writes have
compact support, so at any one write's interior points the other three
contribute exactly nothing and 1250's combined reads are the
per-radius reads).

Centre-cured at k := worst-dir D3n ≥ 0 at both betas AND centre
min_margin ≥ 0 at both betas (a dir with no margin — non-Type-I —
fails; None-safe throughout). Interior-clean at k := all 18 points not
bad under 1250's exact point criterion.

## The measured law

**The centre min_margin is affine in |k| at every radius:
min_margin ≈ intercept − 6.80·|k|**, with slope −6.8027
(24.2036185899), −6.802 (24.2066185899), −6.81 (24.2096185899),
−6.8027 (24.2126185899), measured over |k| ∈ [9.8e-04, 24] — five
decades. The worst interior margin follows the same law (slope ≈
−6.9). One write family, one damage slope: the DISP write's own jet
signature at its support edge costs ~6.80 of margin per unit amplitude
at the target radius, regardless of which radius or how small the
amplitude. **The margin damage does not soften at small amplitude** —
at |k| = 0.00098 the centre margin is already −0.006639 at both dust
radii, three orders of magnitude below the bare margins (~1e-06).

## Per-radius curves

**24.2036185899 (dust).** k = 0: D3n −5.365e-11 (fail), margins
+2.37e-06 over the 5 Type-I dirs; interior 6/18 bad (D3n hairlines,
worst margin +4.83e-07). Every k ≠ 0: D3n ≥ 0 already at
|k| = 9.8e-04 (+6.32e-07) but min_margin = −6.80|k| + 3.9e-06 < 0;
interior 16/18 bad at |k| ∈ [9.8e-04, 0.015625], 18/18 beyond (the
interior D3n hairlines lift by |k| = 9.8e-04 — worst interior D3n
+9.2e-15 — but the interior margins are already −0.00674 there).
No measured rung is centre-cured, and no measured rung is
interior-clean.
The unmeasured band |k| < 9.8e-04 carries one unresolved hairline,
stated in full in the verdict: extrapolated into the band, the centre
D3n crossing (|k| ≳ 8e-08) and the worst interior point's margin
bound (|k| ≲ 7e-08) cross, so no coexisting band exists under
extrapolation — with the ordering inside extrapolation uncertainty.
It is recorded as unresolved, not as a deciding read.

**24.2126185899 (dust).** k = 0: D3n −3.4467e-08, 0/26 Type-I dirs;
interior 18/18 bad on bare BREP (non-Type-I throughout the support,
worst D3n −1.86457e-07). Every k ≠ 0 fails centre margins by the same
−6.80 law. The interior never cleans at any measured amplitude: the
worst interior point's D3n stays ≈ −1.86e-07 from |k| = 0 to 0.0625
and reaches only +2.2e-07 at the k = −16 cure point, where the worst
interior margin is −110.536. Interior cleanliness is excluded across
the whole measured range independently of the centre.

**24.2066185899 (flux, worst radius).** Centre D3n (β = 1.045)
crosses 0 between |k| = 20 (−36.5716, banked) and 21 (+68.896,
fresh); the centre min_margin at the crossing is ≈ −139 by the
affine law (fresh: −142.753 at 21, −149.555 at 22; banked cure point
−163.158 at 24). The margins of the dirs that carry them would need
|k| ≲ 0.015 — three decades below the D3n crossing. Interior 18/18
bad at every rung read; the flux support stays non-Type-I inside at
all amplitudes (worst interior D3n ≈ −7.5e3 even at the cure point).

**24.2096185899 (flux).** Centre D3n (β = 1.045) crosses 0 between
|k| = 18 (−40.0744, fresh) and 19 (+58.4544, fresh); centre
min_margin at the crossing ≈ −125 (fresh: −122.686 at 18, −129.501
at 19; banked cure point −136.304 at 20). Interior 18/18 bad at every
rung read; worst interior D3n ≈ −7.8e3 throughout.

## Guards

None due, none run: the registered guard form applies per radius
achieving both, and no radius does. (1249's guards for the original
cure sets remain banked and untouched.)

## Incidents

- **I-1258-1**: EC-INTERIOR's first launch crashed on a KeyError
  after its first point read — 24 of 1250's banked points predate the
  `n_dirs_no_margin` field (I-1250-1-era records). The comparison was
  made absent-field-safe and relaunched; the crashed point's 26
  refined were re-charged (the I-1250-1 pattern, disclosed in the
  spend accounting: EC total 1,274 = 1,248 projected + 26). No
  deciding read affected; EC-INTERIOR completed at diff 0.0.
- **I-1258-2**: a service restart killed the curve driver during
  rung k = −18 at 24.2096185899 — 177 refined charged on the
  interrupted rung, nothing banked from it. Relaunched resumable
  from banked progress (entry 2206); the rung was re-read in full;
  the 177 stand disclosed. No banked rung lost or altered.
- The inherited p752 RuntimeWarning in driver logs; no deciding
  read affected (every entry control at diff 0.0).

## What remains

The DISP form is closed for adoption. The obstruction is a single
measured law — the write's own margin damage, ~−6.80 per unit
amplitude at the centre and ~−6.9 at the worst interior point — set
against diseases that need either hairline amplitudes whose
extrapolated coexistence band collapses (the dust pair) or
amplitudes three decades past the margin law's zero (the flux pair).
Per the registration's K2 clause, the left-edge address rests on
1237's background-structure form — a modification of the member's
background structure where the flux lives — untested and unpriced.
The one unresolved hairline (the |k| < 9.8e-04 band at
24.2036185899, bounds crossing inside extrapolation uncertainty) is
named on the verdict; resolving it would take a dedicated
micro-amplitude descent (~520 refined per rung) and is not charged.

1249's K1 stands on its own registered bars and is not re-judged;
1250's refusal of the combined object stands; BREP stands as the
successor candidate. BREP, the combined object and 982's member
remain NOT FTL-legal at every outcome.
