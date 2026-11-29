# GATE-60 REPORT — Phase 444's certification claim (F-P69-1a: the fitted crossing)

**Verdict: PASS.** Phase 444's certification claim survives
independent re-judgement as fenced: the (S1) ODE-derivative
subtraction assembly is certified at (G2′)-grade at
h = 0.0078125 × Q2 (the Q-baseline setting at the same h
concurring), under clauses (i)–(v) of CHECKPOINT69's phase
certification rule, with clause (iii) satisfied by its
scaling route — ruled in §5 below, the ruling this gate was
charged to make. Two corrections to the phase's printed
record touch no verdict (§8). The claim's exact quotable
scope, including the P69-4 disposition, is ruled in §7 and
carried in the riders.

Charge: ledger entry 1175. Claim under judgement: ledger
entry 1174 (Phase 444, CHECKPOINT444.md,
results/p444_memo.md, results/p444_run_record.md).

## 1. Machinery (the gate's own)

Every deciding read below was computed by the gate's own
implementation of the registered assembly
(`gate60/work/g60_lib.py`), written from the registered
definitions only: CHECKPOINT69's phase certification rule
and §P69-1 (object, site data β_site = 0.45, KN = 0.7975,
cut Λ = 6); the P69-1 run record §§2, 4, 5, 7 (the (S1)
ODE-derivative extraction — per (ξ, k⊥), g(D) = C₋e^{λ₋D} +
C₊e^{λ₊D}, λ± = (ξβ ± S)/(1−β²), S = √(ξ² + (1−β²)k⊥²),
amplitudes least-squares fitted to the block's pair samples
at separations 0..6h from source column c = 0; P = g(ε),
Dxx = −g″(ε), A = 2g′(ε); the same extraction on the
analytic lead; bracket1 = T_GF − T_lead with the inherited
route-A T assembly and trapezoid (ξ, k⊥) quadrature; the
M1 ε-fit R(ε) = ρT + aε² + bε² log ε over ε/h ∈ {0.5, 0.75,
1.0, 1.5, 2.0, 3.0, 4.0}; ρ = ρT/KN (const), ρT (flat); the
discrete-propagator second path of run-record §7). No phase
code is in any deciding path: the gate's library imports
no p691_lib, no p661_lib, no p601r module; the analytic
lead enters through its closed-form pair samples
e^{λ₋D}/(2S) (the c = 0 column of the registered analytic
blocks) fed through the gate's own fit; the fits are solved
from the Gram system of the column-scaled design in closed
form and cross-validated against per-point SVD lstsq
solves at 124 sampled (ξ, k⊥) points of the C69 grid
(worst relative difference in P: 1.35×10⁻¹⁴; median
3.7×10⁻¹⁶ — `results/g60_spot.json`). All deciding reads
are VM reads (programme venv, Phase-166 pin — frame of
record), float64. The laptop pool was not used; Phase
432's priority pool run was not disturbed.

## 2. Controls (all before the rung was believed)

**(a)(i) The original checker.** `phase69/p691_check.py`,
re-run unmodified against the stored JSONs: **ALL PASS** —
33 PASS lines, 0 FAIL, exit 0. The phase's C-1 claim is
confirmed as stated.

**(a)(ii) The stored P69-1 ladder, re-derived on gate
machinery** (`results/g60_stored.json`): every deciding
read of `phase69/results/p691_results.json` recomputed —
all nine ladder rungs × both controls × cuts {2, 3, 4.5, 6}
(ρ, finest-four ρ, per-ε brackets, M1–M6 variants and the
M1–M5 spread at cut 6), the discrete-propagator second
path at its three deciding settings, both ε-shift
perturbations, the fixed-ε = 0.125 diagnostic, (D-sub),
and (D-β) at both settings: **968 comparisons**. Deciding
subsets: ladder cut-6 ρ reads (36) — worst rel diff
1.1×10⁻¹³; second path (12) — worst 4.3×10⁻¹⁴;
perturbations (4) — worst 5.7×10⁻¹⁵. Overall worst
2.42×10⁻¹² (a finest-four flat read at cut 3 of the
stretch rung — a difference-amplified fit quantity; the
worst *absolute* difference over all 968 comparisons is
1.24×10⁻¹²). The stored record stands. Two structural
self-checks reproduce exactly on gate machinery: (D-sub)
returns bracket ≡ 0.0 at every ε and cut for both
controls (max |bracket| at cut 6 = 0.0, as stored); and
the amended-T2 analogue — the gate's S1 fit on analytic
lead samples against the closed-form split bilinears
(run-record Amendment 1) — agrees to ≤ 5.2×10⁻¹² against
its 1×10⁻⁶ bar at both test settings and both controls.

**(a)(iii) The phase's C-3/C-2 claims as file facts.** The
phase's control C-3 ran a verbatim copy of p691_main.py;
its output, `phase444/results/p444_controls.json`, diffed
leaf-by-leaf against the stored `p691_results.json` at
the gate: 3,939 numeric leaves, worst rel diff **0.0** —
the phase's "84 comparisons, worst rel diff exactly 0.0"
is exactly true of its deciding-read set, and the file
diff covers it completely. C-2 likewise: the phase's
`p444_g0.json` and the stored `p691_g0.json` carry
identical G0 values (ρ_const = −0.022745503555538192,
ρ_flat = −0.030870801291118338, rel diff 0.0; G0_pass in
both). G0 itself (the inherited extraction's reproduction
gate) is a control on the substrate, attested at rel diff
0.0 by two independent runs on record and re-verified at
JSON level here; it is not in the certification's
deciding path (clauses (i)–(v) consume S1 reads only).

**(a)(iv) The generator's bitwise reproduction, run by
the gate.** The inherited generator
`phase66/p661_gf.py` `gf_blocks_const` (file md5
3001bc3d95e369beb7e3dc763064a3e2 — the phase's claimed
md5, verified; `p691_lib.py` md5
5a726fa9234c5492b3d3c31c84c85464 likewise) regenerated
the stored constp H2 block (h = 0.015625, Q baseline,
L = 200): **blocks, XI and KP bitwise equal** to
`phase69/gf_p66/gf7_constp_H2_h0.015625.npz` (array
equality; gate wall 83.9 s vs the phase's recorded
140.4 s — a timing difference only). The generator and
the site convention behind every block in this claim
are exactly the inherited ones.

**(a)(v) Phase 444's own checker.** `p444_check.py`
re-run unmodified: **ALL PASS** (41 deciding PASS lines;
the prediction tests are printed separately — see
correction C-1, §8).

## 3. The deciding reads at h = 0.0078125 (gate numbers)

Cut Λ = 6, M1 full-ladder reads, nat/m⁴
(`results/g60_rung.json`; 224 comparisons against
`p444_results.json`, worst significant rel diff
3.4×10⁻¹¹ on a fixed-ε cut-2 diagnostic bracket — the
deciding cut-6 ρ reads agree to ≤ 3.5×10⁻¹²):

| setting | ρ_const (gate) | ρ_flat (gate) |
|---|---|---|
| Q2 (dξ, dk⊥) = (0.01875, 0.03) | **+0.002187219369152513** | +0.0015044479013693961 |
| Q baseline (0.075, 0.12) | +0.0021876718021043317 | +0.0015047357144019435 |

The phase's printed values (+0.0021872193691532577 /
+0.00150444790136911 at Q2; +0.0021876718021029413 /
+0.001504735714403376 at Q baseline) are reproduced to
rel diffs ≤ 9.5×10⁻¹³. **Both reads are below the
5×10⁻³ bar by a factor 2.286** (Q2). The two Q settings
agree to **2.07×10⁻⁴ relative** (const) and 1.91×10⁻⁴
(flat) — the (ξ, k⊥) quadrature remains converged at
the new rung; the Q-invariance figure is confirmed.
Per-cut profile at Q2 (const, gate): the residue
remains carried by the ladder-top sector, as P69-1's
anatomy recorded. Model-variant spread at cut 6 (M1–M5,
full + finest-four), gate: Q2 [0.00212664, 0.00222012],
Q baseline [0.00212707, 0.00222059] — **every registered
model variant reads below the bar at the new rung**.
The extraction's own instrument read at the rung
(per-(ξ, k⊥) fit residuals, worst over the ε-ladder,
gate): median ≤ 3.81×10⁻⁷, p99 ≤ 2.90×10⁻⁶ — the
phase's reported ≤ 3.8×10⁻⁷ / ≤ 2.9×10⁻⁶ confirmed
(`results/g60_resid.json`).

## 4. Clauses (i), (ii), (iv), (v) at the certified setting

Evaluated on gate numbers at candidate (a),
h = 0.0078125 × Q2:

- **(i) PASS.** |ρ_const| = 0.002187219369152513 ≤
  5×10⁻³, margin factor 2.286. (P69-1's binding failure
  is removed by the rung it registered.)
- **(ii) PASS.** |ρ_const| / floor = 0.00218722 /
  0.00150445 = **1.45384 ≤ 3**, the floor being the
  same assembly's ρ_flat at the same setting, as the
  clause requires.
- **(iv) PASS.** Full-ladder vs finest-four M1:
  +0.00218722 vs +0.00221144 — relative difference
  **1.107% ≤ 25%**.
- **(v) PASS.** The gate's own discrete-propagator
  implementation (run-record §7's registered second
  path, re-implemented in g60_lib): ρ_const =
  +0.002186935471354741 — same sign, **ratio 0.999870**
  (the clause's concurrence class is sign + factor 2).

Candidate (b), Q baseline at the same h, passes all
clauses identically on gate numbers ((i) 0.00218767,
margin 2.286; (ii) ratio 1.45386; (iv) 1.107%; (v)
+0.002187387579446266, ratio 0.999870; ε-shift
+0.0021620447105657817) and stands as the concurring
setting, as the phase recorded.

## 5. Clause (iii) — the specific ruling

The clause as written (CHECKPOINT69, the phase
certification rule): *"ANTI-ACCIDENT: the pass is not a
lone zero-crossing — either |ρ_const| stays ≤ 5×10⁻³ at
every registered one-step dial perturbation of the
certified setting (each dial moved one rung of the
item's own ladder), or the item demonstrates a scaling
law (fitted exponent in a stated class) carrying the
read through the bar (the P66 (A-sys) pattern)."*

The clause is a disjunction. The gate rules on the
second disjunct, the one the certification rests on.

**The perturbation facts (gate numbers).** Of the three
registered dials at the certified setting: the ε-shift
perturbation (ε/h ∈ {0.75, …, 6.0}) reads
+0.002161601580976031 — within the bar; the Q-dial
one-step perturbation is the other candidate setting at
the same h, +0.0021876718021043317 — within the bar;
the h-dial one-step-coarser read is the ladder's own
previous rung — +0.008487111025639775 at Q baseline
(h = 0.015625, gate re-derived) and, on the Q2 line,
the next existing rung +0.03161254100868568 at
h = 0.03125 (no Q2 block exists at h = 0.015625; that
rung is outside the registered set) — **above the bar
under either reading**. The perturbation route
therefore does NOT hold, and the phase said so plainly.
That is not a defect in the pass: the coarser read is
above the bar *because* the certified rung is the first
rung below it — the crossing anatomy itself. A
perturbation-route requirement on the h dial would be
satisfiable only if the crossing had happened a rung
earlier, which would make the scaling-route alternative
dead letter for exactly the case it was written for:
a first crossing reached by refinement.

**The scaling route, as demonstrated (gate numbers).**
(i) *A fitted exponent in a stated class:* the class
was stated before solving — Phase 444's registration
§6, from P69-1's stored classes: all-fit and last-two
exponents in [1.4, 2.1] (with P69-1's stored last-two
class [1.8, 2.0]). Gate fits over the extended ladders
(the gate's own re-derived rungs throughout): Q
baseline, six rungs — all-fit **1.6436**, last-three
1.9266, last-two **1.9559**; Q2, four rungs — all-fit
**1.7972**, last-three 1.8811, last-two **1.9267**. All
inside the stated class; both last-two exponents also
inside the narrower [1.8, 2.1] band the registration
stated. The flat control's ladders concur (Q baseline
1.6829 / 1.9529; Q2 1.8194 / 1.9239). (ii) *Carrying the
read through the bar:* the ladders fall **strictly
monotonically at every rung** (Q baseline const:
0.579278 → 0.305942 → 0.107626 → 0.031618 → 0.008487 →
0.002188), the fitted laws cross 5×10⁻³ at
h = 0.01192 / 0.01292 (Q baseline, last-two / all-fit)
and 0.01200 / 0.01238 (Q2) — all **above** the certified
h = 0.0078125 — and the read at the certified setting
is itself *measured* below the bar (§3), not
extrapolated: the law carries the read through the bar
in the (A-sys) pattern, and the read confirms the law
at the rung. (iii) *Not a lone zero-crossing:* the read
is positive, of the ladder's sign at every rung (no
sign change anywhere in either ladder), 2.29× inside
the bar, and corroborated at the same setting by two
independent dial perturbations within the bar (ε-shift,
Q-step) and by the second path (clause (v)).

**Precedent within the rule's own application.** The
same phase rule already certified P69-3's assembly by
this route, on the same structure (its one-step
perturbation route failing on the F = 2 read; its
scaling route resting on a fitted exponent, 1.964 /
1.934, in its stated [1.5, 2.5] class). Phase 444's
demonstration is the stronger of the two: two of its
three dials also stay within the bar, and its measured
read sits at the fitted law's predicted position
(§6).

**RULING: clause (iii) is satisfied as written, by its
scaling route.** The certification rests on that route
and on nothing else in clause (iii); rider G60-R2
carries the h-dial fact with the claim wherever it is
quoted.

## 6. The registered predictions, tested on gate numbers

P69-1's follow-up registration predicted, from its five
stored rungs: ρ_const ≈ +0.0023 (last-two exponent
1.897) / ≈ +0.0029 (all-fit 1.546), below the bar;
clause (ii) to hold with flat ≈ +0.0016–0.0019; crossing
h ≈ 0.0118. Gate fits over the gate's re-derived five
stored rungs reproduce the prediction inputs exactly:
last-two exponent 1.89742, all-fit 1.54601, predictions
+0.0022781 / +0.0029065, crossing 0.011823. Measured at
the rung: ρ_const +0.00218722 — **4.0% below** the
last-two prediction, **24.7% below** the all-fit
prediction, and below the bar, as both predicted. The
fitted crossings of the extended ladders (0.0119–0.0129)
stand against the registered ≈ 0.0118 (within 1% on the
last-two class). The predictions were stated before the
rung existed and the rung landed where the h²-class
(last-two) prediction put it: the scaling law of §5 is
the same law that predicted this rung, which is the
substance of the (A-sys) pattern.

## 7. Disclosures ruled on; the claim's exact quotable scope

**(d)(i) ρ_flat below its predicted band — the phase's
judgement is VERIFIED.** Measured ρ_flat =
+0.0015044479013693961 against the registered predicted
band [+0.0016, +0.0019]: just below the low edge
(−6.0%; against the stored-exponent point prediction,
+0.0015664 on gate fits, the undershoot is −4.0%; the
flat ladder's last-two exponent steepened 1.895 →
1.953). The band is a *prediction*, registered in
P69-1's follow-up text; no clause of the certification
rule references it. The only clause that consumes
ρ_flat is (ii), where it enters as the floor — and a
*smaller* floor makes (ii) strictly harder to pass:
the ratio moved from a predicted ≈ 1.37 (at the band's
low edge) to the measured 1.45384, still at 48% of the
clause's limit of 3. The phase reported the undershoot
on the face of its memo and stated that no clause is
touched; that judgement is correct in substance and in
direction. Rider G60-R3 carries the fact with the
claim.

**(d)(ii) The provenance-race incident and its repair —
VERIFIED as disclosed.** The phase disclosed that its
parallel generation drivers raced on the shared
provenance JSON (read-modify-write), losing part of the
entries; that the blocks were never affected; and that
the provenance was rebuilt from the files on disk +
per-tag logs, with the repair noted inside the file.
At the gate: the repaired
`p444_block_provenance.json` carries its repair note;
its generator md5 matches the generator on disk; and
**all six blocks re-verify against it** — file md5,
shape, (nξ, nk⊥), grid spacings (dξ, dk⊥), config
β/xsite against the generator's CONFIGS, the grid-N
formula (2L/h + 1 = 51,201), and finiteness
(`results/g60_controls.json`). Independently of the
file, the gate's deciding reads are computed from the
block files themselves and reproduce the phase's reads
(§3): the blocks are what the provenance says they
are. The incident touched bookkeeping only; the repair
is sound.

**(e) Quotable scope and the P69-4 disposition.** The
certification claim is quotable **only** in the fenced
form of RESULTS.md (G60-A with riders G60-R1–R7). On
P69-4, the gate rules precisely:

- P69-4 is **not** unlocked by this certification in
  the dispatch sense, and the phase memo does not by
  itself unlock it. P69-4 already executed — dispatched
  on P69-3's certification under the registered order —
  and closed on both prices as PRICE NOT COMPUTABLE
  with named obstructions (spherical: the certified
  assembly is a planar object and no spherical
  realisation exists — F-P69-4s-a; tube: the certified
  bracket transposed as global mode sums does not
  close — F-P69-4t-a). No gate verdict here reopens,
  re-prices, or alters those outcomes.
- What this certification establishes, in the form the
  certification rule itself prescribes ("the certified
  assembly is recorded verbatim … as THE validated
  subtraction for P69-4's adoption under P66-2/P66-3's
  (G3) gates, with 'P66-1' in those registrations
  reading as 'Phase 69's certified assembly at its
  certified setting'"): **the (S1) assembly at Phase
  444's §2 setting is a second certified assembly of
  record**, alongside P69-3's sector-repaired route A
  at its own certified setting. A future registration
  adopting "Phase 69's certified assembly at its
  certified setting" may name either, stating which.
- In particular, F-P69-4t-a — the registered follow-up
  demanding the *faithful local GF-block transposition*
  of the certified assembly to the tube — may adopt
  the S1 assembly, whose extraction is natively that
  local pair-function form (pair samples from local
  blocks; ε a free dial). F-P69-4s-a is unaffected in
  kind: the S1 assembly is equally planar, and its
  spherical realisation equally does not exist. Neither
  follow-up is charged, executed, or prejudged by this
  gate; whether either is taken up is the parent's
  decision.
- F-P69-1b's registered premise ("the assembly-level
  follow-up *if* F-P69-1a's rung is not run") **lapses**
  — the rung is run and, on this gate's confirmation,
  certifies. F-P69-1b stands registered and uncharged;
  its object (the high-(ξ, k⊥) discretisation term,
  still the residue's carrier per the per-cut profile)
  is unchanged, and a higher-order solve remains the
  named route to certified margin at coarser h.
  F-P69-2a is untouched and unaffected in registration.

## 8. Corrections to the phase's printed record (no verdict touched)

- **C-1 (checker count).** Phase 444's checker as
  written executes **41 deciding checks** (all PASS on
  the gate's unmodified re-run), with the prediction
  tests printed separately (3 tests). The phase's
  prose figure "45 deciding checks" (CHECKPOINT444,
  memo, run record) overcounts and is superseded by 41
  wherever the count is quoted (rider G60-R4).
- **C-2 (a framing sentence).** The memo §7 sentence
  that this certification removes "the certification
  block that has gated those prices since Phase 60" is
  not quotable: the certification block was already
  lifted by P69-3, P69-4 already ran, and the prices
  are gated by the F-P69-4s-a / F-P69-4t-a obstructions
  (§7). The accurate statement is G60-R5's: this
  certification adds a second certified assembly of
  record. No number in the phase's record is affected.

## 9. Gate-side incidents (disclosed)

(i) The gate's rung script (`g60_rung.py`) crashed on a
bookkeeping key error in its clause-evaluation section
*after* all reads were computed; the script was fixed
and re-run entire, and the results file written by the
completed run is the one bundled. No numbers were
affected. (ii) The gate's first SVD spot-check omitted
the registered degenerate basis in its reference solve
and showed a worst relative difference of 1.56×10⁻⁴,
localised at the degenerate (ξ, k⊥) = (0, 0)-class
point — an artefact of the check (with two identical
design columns the SVD split of the amplitude is
arbitrary and the ε-evaluation inherits it), not of
either production path; with the registered basis in
both solves the cross-validation reads worst
1.35×10⁻¹⁴, median 3.7×10⁻¹⁶ (§1). Both incidents are
recorded here on the face; neither touches a deciding
read.

## 10. Three goals

(1) **FTL drive/mechanism:** no drive read and no
transport claim — instrument work for the programme's
pricing substrate: the route-A subtraction now carries
two certified assemblies of record, the second in the
local pair-function form the tube follow-up specifies.
(2) **Functional wormhole:** no throat read taken; the
tube price line's F-P69-4t-a gains the S1 assembly as an
adoptable certified object (§7) and is otherwise
untouched. (3) **Best subluminal record:** no content.

**DESK: NO DATA CONTACT.**
