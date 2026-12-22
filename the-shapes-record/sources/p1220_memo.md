# Phase 1220 — Memo (CONTINUUM LINE): THE TWO CARRIED WILD ROUTES, SCOPED

**Verdict: K2 FAIL** (registered letter: both arms scope
negative). Both arms ran at kill-test depth inside the
registered attempt budgets; no bar was amended after any
number was seen. All Arm G deciding reads on the corrected
read (transplant-background assembly, adopted entry 2365;
additivity caveat on its face). All Arm D deciding reads at
named points through the true adapted frame (phase998
route); sampled strength, frame convention named on the
record's face.

## Entry controls — ALL PASS, diff 0.0

- EC-994A: DEV and every EOM component reproduce at diff
  0.0 at all three banked 994 knots (4.2906185899,
  12.5906185899, 24.2156185899) through stage 2's own
  Hermite-jet path (z-path differences 8.674e-19 /
  4.337e-19 / 4.337e-19 recorded, not a bar).
- EC-DUST: 1179's CTRL in-plane D3n at r = 24.245,
  β = 1.0, θ = π/2 reproduces the banked
  2.5476040827463215e-11 at diff exactly 0.0 through the
  true-frame route (the route that banked the value;
  the that_mp987 route's 4.153e-06 cross-route
  disagreement at this hairline is I-1199-4's record,
  not this read).
- EC-CELLS: the 8 deciding cells on BRED3-HDN-4
  reproduce the banked leg fields at diff 0.0 (146
  refined).
Record: `p1220_entry_controls.json`.

## Arm D — angular D support: NEGATIVE scoping

104 true-frame point reads: radii {dust 24.2225, 24.245,
24.25; anchor 24.22, 24.24} × 8 directions (equatorial
θ = 0 and θ = π/2; off-plane tilts 30°/45°/60° in the
y–z plane, 45° in the x–z plane, the pole, and 1173's
banked off-plane probe direction) × builders {BREP,
BRED3-HDN-4} at β = 1.0, plus the dust radii × 4
directions × both builders at β = 0.1363. Record:
`p1220_armD.json`.

The finding is isotropy, everywhere it was read:

- On BREP the dust is dust in **all** directions. At
  24.2225, β = 1.0: equatorial D3n 3.368516e-14, maximum
  off-plane 1.233423e-13 (off_x45) — ratio 3.6616×, the
  largest ratio at any dust radius on either builder.
  At 24.245: ratio exactly 1.0 (2.547604e-11 in every
  direction, pole included). At 24.25: 1.0168×. At
  β = 0.1363 the dust ratios are 1.0332 / 1.0 / 1.0001.
  Everywhere Type-I, min_margins positive but
  dust-scale (1.4e-06 … 1.0e-04).
- On BRED3-HDN-4 the radii 24.2225 and 24.245 sit inside
  placed HDN-4 group supports and read anchor-class
  (D3n 30.952 / 31.000, min_margin +26.33 / +26.35) —
  identically in every direction (ratios 1.0). At
  24.25, outside the groups' reach, BRED3 reads
  bit-identically to BREP. The anchors 24.22 / 24.24
  read healthy in all directions on both builders
  (0.2476 / 0.8775), as banked.
- No dust radius reaches the registered ≥10× line; the
  K1 angular limb is not met either (no certified cell
  sits at these radii, and there is no directional
  structure to re-open one with).

Anatomy: at fixed r the block spectrum is
direction-independent at the precision of these reads —
1179's §3 refinement (the pinning is radial,
anchor-vs-inter-anchor, not directional) is now
confirmed off-plane as well as in-plane, at two betas,
on two builders. **The D support is genuinely
concentrated at the anchors in all directions; the
dust is not a plane-slice artefact. The angular route
closes at scoping depth.**

## Arm G — council G3 via the supply genus: NEGATIVE scoping

Construction (registered form): at the valley knot
24.218, resident state = 1213's B1 z. The smooth
auxiliary scalar is carried in the sigma sector as the
profile A·exp(−((r−24.218)/0.05)²) (W = 0.05, ~33× the
anchor spacing), jet triple at the knot (A, 0, −800A).
Each attempt fixes the sigma jets at B1's + the smooth
triple and re-solves the remaining eight jets
(phi/psi/chi) against the internal eval in
solve_strong's residual form, max_nfev = 60.
Attempts: A = 0.002 (Δσ jets (0.002, 0, −1.6)) and
A = 0.01 ((0.01, 0, −8.0)); both ran (2,100 / 2,096
screens). Record: `p1220_armG.json`.

Resident cross-check (not a bar): B1's z re-reads on
the corrected read at DEV 0.001427169208119374, maxE
5.379586734063626e-05, knot D3n 31.4853195244699,
min_margin +26.400510052666604 — the banked values.

What the attempts bought and what they cost:

| state | knot DEV | knot maxE | knot D3n | knot min_m | dust D3n 24.217625 (ratio) | dust D3n 24.218375 (ratio) |
|---|---|---|---|---|---|---|
| resident B1 | 1.427169e-03 | 5.380e-05 | 31.485 | +26.401 | 1.62385e+05 (—) | 4.48395e+06 (—) |
| G3 A=0.002 | 1.422529e-03 | 6.488e-02 | 31.884 | +26.288 | 1.91901e+05 (1.182×) | 4.60406e+06 (1.027×) |
| G3 A=0.01 | 6.938811e-03 | 1.367e-01 | 33.603 | +25.805 | 1.90477e+05 (1.173×) | 5.08445e+06 (1.134×) |

- The registered signal (≥10× at a flanking dust radius
  with the knot m sign held) peaks at **1.182×**. The
  knot m sign held in both attempts (min_margin +26.29 /
  +25.81, resident +26.40) — the limb that fails is the
  10× D3n movement, by ~8.5×.
- The cost lands on E_σ, exactly the 1210/1213 anatomy:
  with the smooth triple imposed, the other sectors
  cannot re-absorb the sigma EOM row inside the attempt
  budget — maxE rises 1,206× over B1 at A = 0.002 and
  2,541× at A = 0.01; at A = 0.01 DEV also worsens
  4.9×. The smooth scalar's curvature (−800A in σ″) is
  itself a sharpness the EOM charges for; widening the
  profile does not exempt it at this address.
- The flanking-radius reads carry their own caveat, on
  the record's face: the Hermite-joined state is a
  *solved* state only at its knots. At the dust radii
  the joined jets are far off-solution (resident DEV
  6.18e+07 / 7.45e+09, maxE ≈ 1.0) and the assembled
  margins there are deeply negative in the resident
  state and both attempts alike (resident −171.25 /
  −55,789.40; attempts −159.68…−204.35 / −56,239.67…
  −58,054.89), while the D3n reads are huge
  (1e5–1e6) — a property of the off-solution tensor,
  not D support. This is why the K1 letter fails on
  its m leg at both dust radii for both attempts, and
  why the ratio comparison, though registered and
  reported as registered, is a comparison of two
  off-solution reads: **at scoping depth the joined
  assembled state does not exist as a clean state at
  the flanking radii, with or without the G3
  addition.** A deciding G3 test would first need a
  joined state that is on-solution between knots —
  that is the realisation completion's problem, not a
  scoping read's.

**The G3 route closes at scoping depth in the
registered (sigma-sector, single-knot) form.** The
council's premise — smooth support instead of spikes —
is not refuted in every form: what is decided is that
imposing it as a fixed sigma triple at the valley's
best knot is paid out of E_σ at ~unit exchange and
moves the flanking D3n by ≤1.18×, and that no clean
joined state exists at the flanking radii at this
depth for the ratio to certify against.

## Verdict basis

- K1 PASS — not met on either limb (Arm D: no angular
  re-opening, §Arm D; Arm G: K1 letter fails on the
  dust m leg, §Arm G).
- K1p POSITIVE — not met on either limb (Arm D peak
  ratio 3.6616× < 10×; Arm G peak ratio 1.182× < 10×).
- K2 FAIL — met on its registered letter: both arms
  scope negative, with the anatomy above.

## The continuum line's state, in full (per the K2 clause)

- The standing member (982's HD member) is defended on
  the registered audit sets and refused on the
  continuum (Gate-69 clause (3)); the repaired member
  BREP is the successor candidate (audit sets 0/0,
  needle-window acceptance clean at mp), not FTL-legal.
- Inside the support window the refusal's anatomy is
  complete: the m leg's in-support disease is the
  placed writes' interior jet signature (1155–1158
  cured the needle window; the comb elsewhere stands);
  the D leg is anchor-carried — healthy at anchor
  radii, dust between them, in every direction
  (1179, and Arm D here); the variation bound B pays
  only for the resident lattice anchors (1196), and
  the centre cure and the cell bound are opposing
  reads of the same sharpness on both backgrounds
  tried (1196/1197/1205). Softening is convicted in
  both hold variants (1199/1202); every placed-carrier
  form at V2 is decided (1204/1205).
- The realisation route: the profile genus has no
  slack sector (1206); the supply genus stalls at V2
  on DEV with EOM at bars — on the corrected read
  (adopted 1213) the centre knot 24.218 stands at DEV
  47.51× over its bar on a traced frontier whose
  asymptote is named (1214: the clauses do not trade
  in this basin); the full-valley floor map is
  complete (1216/1219, entry 2377): the DEV wall is
  concentrated at the two spike knots flanking the
  centre (24.21725 plateau ~0.176 untraced to
  EOM-at-bar; 24.21875 at 5,172×), the edge knots in
  the centre knot's no-trade class (62.30× / 47.51× /
  85.66×), and no full-valley campaign is priced as
  viable.
- The two wild routes carried since 1194/1204 are now
  both scoped and closed: angular D support (this
  phase, Arm D) and council G3 via the supply genus
  (this phase, Arm G). The objection-closure reads
  from the same council round (M3 invariants, M(c)
  optical, G1-formal) were completed at 1202.
- The theorem line's handoff: the completed floor map
  (1214/1216/1219), the attribution (1196), and this
  phase's two closures are the continuum line's
  complete input to the necessary-conditions work —
  the DEV/EOM no-trade frontier at solver strength,
  the anchor-carried D structure, and the
  sharpness-pricing of B are the three facts any
  candidate theorem must reproduce.

## What remains (per the registration's K2 clause)

- LOGICAL — the realisation completion posed at
  ~12.13M screens (entry 2109): NOT charged; its
  trigger is Rakshit's direction or a
  continuum-defended successor. It is also the only
  priced route on which a joined state exists
  between knots — the gap Arm G's flanking reads
  exposed.
- LOGICAL — a spike-knot-targeted realisation posed
  from the completed floor map (the DEV wall lives
  at 24.21725 / 24.21875, not at the centre knot):
  posed, not priced here; any charge is a fresh
  registration at kill-test depth first.
- LOGICAL (carried) — split-background attribution
  (~0.7k refined, carried since 1204).
- THE CERT-SIDE WEIGHT QUESTION — reopens on any
  banked cert pass at the address (none exists);
  outside the standing discipline until then
  (entry 2195's closure stands).
- WILD — none unscoped remains on this line: the
  carried wild pair is decided by this phase. A new
  wild route would enter by fresh scoping under the
  anti-loop rule, not as a fourth representation of
  a decided demand.
- BRED3-HDN-4's recount/acceptance guard remains
  UNREAD (carried open item since 1186) — not part
  of this charge.
- BREP stands. Nothing in this phase is a successor
  candidate.

## Accounting

Spend {0 audits / 4,343 screens / 260 refined}
against caps {20 / 40,000 / 8,000} and stage-0
sub-cap {6 / 15,000 / 4,000} — inside every axis.
Entry controls 33 screens + 147 refined; Arm D 104
refined; Arm G 4,310 screens + 9 refined. Per-attempt
records banked as they completed
(`p1220_armD.json`, `p1220_armG.json`). JSON only;
no pickle anywhere. Ledger not touched.

## Incidents

- I-1220-1: inherited p752 RuntimeWarning (standing;
  appeared in every driver run; no deciding read
  affected).
- I-1220-2: the Arm G per-attempt planning projection
  (1,600 screens) undercounted the measured attempt
  cost (2,100 / 2,096 screens — FD-Jacobian evals of
  the 8-variable constrained form, the I-1211-1 genus).
  The hard cumulative guard (tick/harvest on every
  charge path) held throughout; no cap was approached
  (stage-0 closed at 4,343 / 15,000 screens). No
  deciding read affected.
