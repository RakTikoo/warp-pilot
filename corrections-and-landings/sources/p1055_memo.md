# PHASE 1055 — MEMO: THE EXACT INTERVAL CHECK

Verdict: **X2 — THE INSTRUMENT VALIDATES AND BANKED READS
FALL.** Two banked sampled reads do not survive the exact
re-read, at the strengths stated below. A third deciding
read (1046's gate pass) does NOT fall, but its certification
strength drops. The enclosure half of the instrument is
intractable in the scale channel at this budget (anatomy in
SS4) — every number below is labelled with the strength it
actually carries.

Spend: file total 14,875 of the 15,000 cap, INCLUDING the
5,000-screen ESTIMATE booked for incident I-1055-2 (range
3,500-6,500; the file-only metered total is 9,875).

## SS1 Entry controls (all pass)

Both sampled sweeps reproduced through the original path
(p1051_joint.sweep47) at diff 0.0 on every headline:
1051 — interval sigma 0.9967585646309681, phi
3.9226807970262207e-11, psi 0.0; 1046 — interval sigma
3.660843208375362e-06, knot EOM 2.465252306637953e-11.
scale_bad False for both under each state's OWN engine
configuration (Amendment A1 / incident I-1055-1: scale_bad
is configuration-dependent; the first run's True readings
under the default configuration were a harness artefact,
and the deciding interval quantities are
configuration-independent). The cheap evaluator reproduces
read_at BIT-EXACTLY (max |delta| = 0.0 on E, scales, scale,
both states, 25 points each), and sc_phi = |A| + |B|
exactly. A route that reproduces the sampled reads bit-for-
bit is the route that judged them.

## SS2 The falls

### (a) 1051's interval phi — FALLS, by ten orders of magnitude

Banked (1051 stage A, sampled): span max_interval_phi =
3.9226807970262207e-11.
Exact re-read, interval 33 alone: located maximum =
**1.0000001429086391** at r = 4.69064073774038 (offset
0.0043 from knot 33), a true full evaluation. The phi
residual is at its full denominator scale just inside the
load knot: |E_phi| = 0.7279 there against sampled-point
values ~1e-11. The sampled offsets (0.318/0.5/0.691) all
sit in the quiet middle of the interval; the quintic
Hermite swing lives against the knot, where no sampled
point ever looked. The located value carries a
contraction-noise band of +-1.4e-7 (SS4c), immaterial to
the fall. CONSEQUENCE: the "interval E_phi at 3.9e-11"
clause banked for 1051's construction state (and inherited
from 1048's and 1050's sampled reads of the same
construction) does not survive. 1051's sweep verdict was
already FAIL on sigma, so no gate flips; the phi clause's
banked number is withdrawn at exact strength.

### (b) 1046's interval sigma VALUE — FALLS as a maximum; the GATE PASS does not fall

Banked (1046 stage A, sampled): max_interval_sigma =
3.660843208375362e-06, gate pass against BAR = 1e-3.
Exact re-read (true evaluations; the span-max point
independently verified through read_at at diff 0.0):

| interval | sampled | located (true) | x sampled |
|---|---|---|---|
| 29 | 1.2708e-15 | 1.3026e-15 | 1.02 |
| 30 | 1.1821e-08 | 1.0831e-06 | 91.6 |
| 31 | 2.5701e-06 | 2.9091e-06 | 1.13 |
| 32 | 3.6608e-06 | 4.0947e-06 | 1.12 |
| 33 | 2.8142e-07 | 2.8142e-07 | 1.00 |
| 34 | 9.5486e-08 | 1.2111e-05 | 126.8 |

Span: sampled 3.660843208375362e-06 -> true maximum
**>= 1.2111176592223447e-05** (interval 34, r =
4.7008857165941675; the nearby verified point
4.7007768656866755 reads 1.2083215686995786e-05 through
read_at, diff 0.0). The sampled value understates the
true interval maximum by a factor >= 3.31. The GATE PASS
itself does NOT fall: the located span maximum is 83x
under the bar. But it is NOT enclosure-certified by this
phase (SS4): the certified uppers of record are the A3b
bounds (0.0013 / 0.51 / 0.51 / 0.038 / 0.060 for intervals
30-34 — only interval 29 is piece-certified, upper
1.3025446316911417e-15), so the pass stands at LOCATED
strength: dense true evaluations plus an essentially
exact E_sigma proxy (tails <= 1.5e-9), with the
denominator's between-node behaviour the uncertified
flank. Also re-read: 1046 psi located maxima exceed the
sampled by ~1e-4-3e-4 per interval (0.50061 vs 0.50033 on
interval 30, etc.); phi located = 1.0000000000000002 on
intervals 30-33, matching the banked unposed rows.

### (c) 1051's interval sigma, interval 33 — no understatement at evaluated points; enclosure unresolved

Located maximum over the 25-node true grid =
0.99675856463096812, EQUAL to the sampled
0.9967585646309681 (the maximum sits at the sampled
midpoint r = 4.693207424675). The true maximum is >= the
sampled value; whether it exceeds it between nodes is NOT
decided — on this interval the proxies do not resolve
(E_sigma tail 1.05, sc_sigma tail 1.58e3): the load
knot's neighbourhood is the roughest function in the
window. 1051's other intervals were not re-read (budget;
remainder priced in SS5). 1051 psi: proved degenerate
(identically 0 on the span, from the state data).

## SS3 What the instrument is, and its validated core

Per interval, the field is a quintic Hermite polynomial in
the jets but the EOM ratios are analytic, not polynomial,
in r (base-geometry carriers). The instrument
(phase1055/work/p1055_exact.py + p1055_lib.py) reads them
by: ingredient Chebyshev proxies (25 Lobatto nodes) for E,
sc, A, B with tail certificates; kink splits at E zeros
(true-refined), at the EXACT jet-polynomial roots, and at
A/B zeros; per-piece derivative-root maximisation with the
tail certificate as the acceptance test; floor activity
decided per interval against a registered bound. Validated
core: the evaluator is bit-exact against the original
path; the piece path certified 1046's interval 29 exactly
(located 1.3025550630868647e-15, upper
1.3025446316911417e-15 — a vacuum interval read at full
enclosure strength); every located value in SS2 is a true
evaluation through the original maps, one of them
independently re-verified through read_at at diff 0.0.

## SS4 Where the exact read is intractable (the X3 anatomy, inside the X2 verdict)

(a) THE SCALE CHANNEL DEFEATS POLYNOMIAL ENCLOSURES.
scale(r) at interval points ranges over ~1e-2..1e5
(1051 interval 33: 1247 at the diagnostic point; tails of
its degree-24 proxy: 1.8e3 on 1051/33, similar on 1046's
intervals). A single polynomial proxy cannot enclose a
function with that dynamic range — its tail exceeds the
function — so the B2 denominator bound collapsed (uppers
~1e282-1e302, recorded as INVALID in the verdict file,
never quoted as bounds). The floor fl(r) = 1e-4(1+scale)
is a major, fast-varying part of the denominator exactly
where sc dips; that is why no tight certified upper for
1046's sigma exists in this phase's records.
(b) THE LOAD KNOT'S NEIGHBOURHOOD DEFEATS THE PROXIES.
On 1051's interval 33 the E and sc functions themselves
have degree-24 tails of order 1-1e3 — unresolved at any
registered tolerance. Maxima hide against knots (SS2a is
the proof), so this is the interval that matters most and
resolves least.
(c) PHI'S CONTRACTION NOISE FLOOR. E_phi is computed as
A - box_p while sc_phi uses |A| + |tr_eta(H_p)|; the two
contractions of the same analytic quantity differ by
~1e-7 absolute where the base-geometry terms are ~1e3
(diagnostic point: A + B = 0.727877756558276 vs E_phi =
0.727877861). Any phi ratio within ~1e-7 of a bar near
such points is inside the read's own noise. Immaterial
to every deciding read here; material to any future bar
set tighter than 1e-6 on phi in this window.
PARTIAL GUARANTEE THAT SURVIVES: located maxima are true
lower bounds everywhere; E-sector proxies are essentially
exact except within ~one interval of the load knot; the
piece path certifies any interval whose functions resolve
at degree 24 (1046/29 is the proof of form).

## SS5 Incidents and the unrun remainder

I-1055-1 (configuration-dependent scale_bad control —
Amendment A1; resolved, no deciding impact).
I-1055-2 (v1 per-sector recursion blowup on interval 30;
run killed; interval 29's v1 record lost; unmirrored spend
estimated 5,000, range 3,500-6,500, booked on the file —
Amendment A2). I-1055-3 (v2 cap stop inside interval 30;
the registration's per-interval pricing was ~4x low —
Amendment A3).
NOT RUN, priced: the SS4 dense cross-validation (a
62-point/interval grid on 1046 was priced at ~1,500 after
the incidents; the budget did not reach it — the stage-0
bit-exact validation and the read_at verification stand
in its place, and the omission is stated, not hidden);
1051 intervals 29, 30, 31, 32, 34 exact re-reads (~275
screens each in B2 form, ~1,400 total, plus whatever a
scale-resolving enclosure costs); a scale-resolving
enclosure instrument (piecewise proxies for scale on
log scale, or interval subdivision driven by scale's own
tail — unpriced design work); 1046 interval 33's B2 pass
(~275).

## SS6 Handoff (for 1054's adoption)

See p1055_instrument.md. Headline for the construction
line: SAMPLED INTERVAL READS UNDERSTATE, ALWAYS IN THE
DANGEROUS DIRECTION, BY FACTORS UP TO ~127x ON SIGMA AND
~1e10 ON PHI IN THIS WINDOW — and the missed maxima live
against the knots, at offsets the registered sample set
{0.318, 0.5, 0.691} never visits. Any deciding interval
read must include near-knot offsets or an exact form.
