# PHASE 715 — THE DERIVATIVE-MATCHED SHELF

GOALS: (1) a working FTL drive; (2) a functional
wormhole; (3) the best subluminal record — all
without exotic matter (the total stress satisfies
NEC/WEC/DEC/SEC pointwise).

DESK: NO DATA CONTACT.

## VERDICT

**(5) THE SPAN ITSELF STILL FAILS** — elected under
the registered precedence, with the anatomy stated
in full below and the election flagged as J-715-1.

The narrow variant TRANSFERS the win: with exact
flatness present by construction, both bands' β = 1
SEC minima are positive (+8.871708511980384e-05 at
r = 9.0, both spacings' minima at the shelf's inner
corner; R = −0.3652752971268514,
R_ch = −0.9644196082466632) — the first
non-multiplier realisation of the shoulder's flank
effect. 714's carrier conclusion is CONFIRMED, not
falsified: exact flatness is the carrier, and this
construction has it exactly. The wide variant does
not transfer (−2.3252297201414683e-04 at r = 10.25).

The narrow seed nevertheless fails its screen on
Type-I completeness alone: 114 bad points at each
spacing, every energy-condition margin on the SET
positive (set worst +2.608630160420141e-07; Tier M
+1.983661020217134e-07). The failure's addresses are
the finding: the shelf span's INTERIOR radii
(9.0, 9.25, 9.75) carry NO bad point — in either
variant — where 714's additive seed carried 96
across the span. The 114 sit at the construction's
joins: the window's foot at r = 8.0 (26 of 26
directions), the shelf's outer corner r = 10.25
(13), and the repayment radii 10.75 / 11.25 / 12.25
(25 each). Under the registered zone rule
(E-715-3: the corner radii count in 'shelf'), the
pattern {shelf 13, blend 101, elsewhere 0} elects
(5) over (4); the dual reading is stated in
J-715-1 — on the same banked reads, a corner-as-
boundary zoning elects (4) without recomputation,
and the parent rules which disposition stands.

Registration: `phase715/work/p715_registration.md`,
filed before any deciding read. All arithmetic
float64. No ledger append (the parent enters
verdicts).

## WHAT WAS BUILT

The host is 714's (706's control builder,
GradedProcaccia16P at 668's y). The construction
swaps only the carried spline: S_new = Sh + B on
the builder grid via 706's form_builder, with
  B(r) = (L* − Sh(r)) · w(r),   L* = Sh(9.0)
       = 0.960135271206312,
w the C1 smoothstep window (0 outside [a, b], 1 on
[9.0, 10.25]). Narrow: spans [8.0, 9.0] /
[10.25, 12.25]; wide: [7.0, 9.0] / [10.25, 14.25].
On the shelf B′ = −Sh′ pointwise, so the shelf is
exactly flat by construction; the repayment is
carried by the (L* − Sh)·w′ term steepening the
fall on both blend spans (carried max |S_new′| on
I2: 0.1622 against the host's 0.0899, narrow; B
dips to −0.00744562666233648 on I1 and peaks at
+Δ at r = 10.25, continuing to a max of
0.07324301369229605 inside I2 before returning to
0 at b).

Integrity — every registered check passes exactly,
both variants:
- shelf values: max |S_new − L*| over the shelf
  grid points = 0.0 (exactly constant);
- analytic flatness: S_new′ by the construction's
  formula is exactly 0.0 at every point of the
  0.001-step shelf-interior ladder;
- support, endpoints and total drop at diff 0.0;
  B(9.0) = 0.0 exactly; B(10.25) = Δ =
  0.0555104565063127, digit-identical to 706's
  banked skipped drop.
Diagnostics (E-715-6): the carried spline's
max |S_new′| on the shelf core [9.25, 10.0] is
exactly 0.0; on the full shelf the only nonzero
carry sits in the outer corner interval
(−3.004591705221088e-06 at r ≈ 10.25, narrow;
−7.511478899586272e-07, wide) — four orders below
the host's shelf slope (max |Sh′| = 0.057017 on the
shelf) and reported, not hidden.

## ENTRY CONTROLS — BOTH PASS

- EC-715-1: 42 checks pass — the β = 0 block at
  diff 0.0 against 706's banked control records;
  at β = 1, Tier M −5.701033168801524e-04, B699
  −3.399445244445296e-04 at 11.75, Bch
  −2.454201432225381e-04 at 10.25, R =
  1.3996552863006901; AND the headline figures
  reproduce phase714's banked EC-714-1 'got' values
  at diff 0.0.
- EC-715-2: (a) the zero window reproduces the
  control at diff 0.0 (S values, β = 1 Tier M, both
  bands, per-h per-EC minima); (b) the β = 0 metric
  identity holds at max abs diff 0.0 for both
  variants, so each variant's endowment E is the
  control's (E_B699 = 2.428773197027734e-04,
  E_Bch = 9.199012998200391e-05).

## READ 1 — THE WIN'S TRANSFER (β = 1, 706's form)

| object | B699 sec_min (argmin) | Bch sec_min (argmin) | R | R_ch | Tier M |
|---|---|---|---|---|---|
| control | −3.399445e-04 (11.75) | −2.454201e-04 (10.25) | 1.3997 | 2.6679 | −5.701033e-04 |
| narrow | **+8.871709e-05 (9.0)** | **+8.871709e-05 (9.0)** | −0.3653 | −0.9644 | −5.701033e-04 |
| wide | −2.325230e-04 (10.25) | −2.325230e-04 (10.25) | +0.9574 | +2.5277 | −5.701033e-04 |
| 706 shoulder (reference) | +1.130849e-04 (9.25) | +1.130849e-04 (9.25) | −0.4656 | −1.2293 | −5.701033e-04 |

Narrow, per spacing: B699/Bch minima
+8.871708511980384e-05 (h = 0.0375) and
+1.0311891901969269e-04 (h = 0.01875), both at
r = 9.0, the shelf's inner corner — the band's
worst surviving point now sits ON the shelf, and
it is positive. 78 of 182 (B699) significant points
are finite, against the control's 7 — the shelf
restores defined margins across the band. Narrow's
Tier M is the control's own −5.701033168801524e-04
(DEC at r = 16.8): the binder is again purely the
DEC tail, as with 706's shoulder. Its set-wide SEC
minimum is −4.252183e-05 at r = 7.0 — the host's
own shallow dip outside the support, the same
figure 706's shoulder left standing. Under the
registered rule (transfer iff both bands'
sec_min > 0), NARROW TRANSFERS; WIDE DOES NOT (its
band minima sit at the shelf's outer corner,
−2.3252297201414683e-04 at r = 10.25; R =
+0.957367992609199 — shallower than the control's
1.3997, still positive).

The dense companion's price at β = 1, banked as
706 banked its corner dip: narrow's dense
nan-aware worst is −1.474785788651152e-03 (DEC at
r = 11.8056185899, inside the I2 repayment span);
wide's is −1.4968166846421299e-03 (DEC at
r = 13.5756185899). These are DEC prices in the
repayment spans at dense level; they do not enter
the registered transfer rule (the bands' SET SEC
form), and they are on the record for any
successor's entry block.

## READ 2 — THE SCREEN (β = 0.1363, 707 Step 1's form)

Both variants fail; no polish was run (the
charge's screen reads the seed).

- narrow: 114 bad points at EACH spacing (Type-I
  fraction 0.9086538461538461 of 1248 significant).
  Radii: 8.0 (26), 10.25 (13), 10.75 (25),
  11.25 (25), 12.25 (25) — zones: shelf 13,
  blend 101, elsewhere 0. SET per-EC minima are
  positive at both spacings (set worst
  +2.608630160420141e-07 at r = 27.0); the dense
  worst is +1.983661020217134e-07 (the host's own
  far-tail DEC at r = 27.1356185899, positive), so
  Tier M = +1.983661020217134e-07. The screen
  fails on Type-I completeness ONLY (the dense
  classification is REGISTERED-SET because the
  dense step's Type-I fraction is 0.8963; its
  refined window reads Type-I 1.0).
- wide: 178 bad points at each spacing (Type-I
  fraction 0.8573717948717948), ALL in 'blend'
  (7.0: 25, 10.75: 14, 11.25: 21, 11.75: 22,
  12.25: 24, 12.75: 21, 13.75: 26, 14.25: 25),
  NONE in the shelf span; SET per-EC minima
  positive, Tier M −2.5178980139286324e-05
  (entirely the dense worst, SEC at
  r = 10.9256185899, in the I2 blend). Wide does
  not transfer, so its screen is record only — but
  it corroborates the narrow anatomy: with exact
  flatness, the shelf span's interior is Type-I
  clean in both variants.

## WHAT THIS DECIDES AND WHAT IT LEAVES

Decided: (i) 714's carrier conclusion is confirmed
by construction — exact flatness, and only exact
flatness, carries the flank win, and the
derivative-matched additive form has it exactly
and transfers the win (narrow). The additive line
is not closed by 714's verdict: its bump was the
wrong additive form. (ii) The shelf span's
interior is Type-I clean at the seed for the first
time in any realisation (706/707's source form,
711–713's stages, 714's bump all failed inside or
across the span). (iii) What remains is the joins:
the window's foot (r = 8.0, all 26 directions),
the outer corner (r = 10.25), and the repayment
radii — the same addresses, in kind, as every
earlier realisation's transition failures, now
with every SET margin positive behind them.

Whether any shoulder form remains (the charge
assigns this to the memo under verdict (5)): the
span's failure is NOT in the span — it is at where
flatness is entered and left, which is verdict
(4)'s physical description; the election of (5)
rests on the registered zoning of the corner
radius (J-715-1). Two forms remain on the record,
neither charged here: (a) a gate campaign (polish)
of the NARROW variant in 707's form — the
successor verdict (1) would have named had the
seed passed; the seed's pattern (114 Type-I-only
failures, margins positive, Tier M +1.98e-07) is
priced against 707's seed (104 failures, Tier M
+2.56e-07, polish could not clear the SOURCE
form) — whether the polish clears THIS form is
unmeasured, and this phase ran no polish by its
charge; (b) host re-selection, the (iii) menu's
unspent item. The shoulder does not close
outright on this phase's own election; if the
parent adopts the (4) reading of J-715-1, it
closes on the same banked reads, with reopening
conditions (a shelf effect without
entering/leaving a plateau, or host re-selection).

## BUDGET AND FENCE

Full audits 7 of 60 (EC-715-1: 2; EC-715-2(a): 1;
READ 1: 2; READ 2: 2). Screens 0 of 10,000 (no
polish in this phase). First launch
2026-12-08T19:32:59Z; verdict assembled the same
day, far inside the 72 h fence. VM only; float64.
Every read banked under phase715/results/; no
failed runs. No running phase was disturbed
(read-only contact with stored records of
668/706/707/711/712/713/714 only).

## FLAGGED FOR PARENT RATIFICATION

- E-715-1..7: applied as registered (the
  construction and its window; the two variants;
  EC bands; the β = 0 identity route; zone
  boundaries; the verdict election precedence;
  budget counting; construction failures banked as
  such — none occurred).
- J-715-1 (judgement call, the verdict's hinge):
  the election of (5) over (4) is driven by
  E-715-3's registered assignment of the corner
  radii (9.0, 10.25) to the 'shelf' zone — 714's
  E-714-5 analogue, registered before the reads.
  The 13 'shelf' bad points sit at the single
  corner radius r = 10.25, where flatness is LEFT;
  no bad point sits at any interior shelf radius
  in either variant. If the parent zones the
  corner as a boundary, the same banked reads
  elect (4) THE SHELF GEOMETRY IS CONVICTED AT
  ITS BOUNDARIES (the transferring variant's
  failure then being confined to the joins) and
  the shoulder closes outright under (4)'s
  reopening conditions. The as-registered verdict
  (5) is preserved in results/p715_verdict.json;
  the corrected disposition, if the parent rules
  it, stands on the same reads without
  recomputation (706's I-706-2 precedent).

## THREE GOALS

1. Working FTL drive: ADVANCED in one precise
   way, not achieved. The flank win now exists in
   a non-multiplier form whose shelf span is
   exactly flat and Type-I clean in its interior,
   with the β = 1 binder reduced to the DEC tail
   (Tier M −5.701033e-04 at r = 16.8, the control's
   own) — the same end-state 706's shoulder
   reached, in a form that survives the span.
   Nothing here is FTL-legal or defended: the seed
   fails Type-I completeness at its joins, and at
   β = 1 the object still breaks on DEC.
2. Functional wormhole: NO BEARING. No throat data
   was read or touched.
3. Best subluminal record: UNTOUCHED. The defended
   standings stand (Gate-67's object; fastest
   verified moving configuration β = 0.166115625;
   the paused record 0.194921875c). Neither variant
   is a defended object: both fail the seed screen
   at β = 0.1363.

Boundary: no theorem is bypassed, disproved, or
dodged. The measured results are that exact
flatness carries the shoulder's flank effect in a
derivative-matched additive form, that the flat
span's interior is clean at the seed, and that the
remaining failure sits at the joins where flatness
is entered and left.

DESK: NO DATA CONTACT.
