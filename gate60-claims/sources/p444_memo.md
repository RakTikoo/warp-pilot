# PHASE 444 MEMO — F-P69-1a: THE FITTED CROSSING

Coordinator memo; verdict read off the registered clauses (i)–(v)
of CHECKPOINT69's phase certification rule and returned in one of
§P69-1's four fixed forms. Checker `work/p444_check.py`:
**ALL PASS** (45 deciding checks recomputed from
`results/p444_results.json` + `results/p444_controls_summary.json`
+ `results/p444_block_provenance.json`). Run record:
`results/p444_run_record.md` (controls, generation, provenance —
including the disclosed provenance-race repair). Registration:
`work/p444_registration.md`, filed before computation. Interpreter:
`~/workspace/warp-pilot/venv/bin/python`. float64. All reads VM
reads (frame of record); the pool was not used.

## VERDICT (fixed form)

**RESIDUE DIES WITH THE STENCIL — NEW EXTRACTION CERTIFIED AT
(G2′)-GRADE**

— at the certified setting stated verbatim in §2, under clauses
(i)–(v) as written, with clause (iii) satisfied by its SCALING
route. **GATE REFERRAL (on the face): because the certification
rests on clause (iii)'s scaling route, this certification claim
goes to a gate in landing order before any quotation (ledger entry
1168). This memo states the claim and its referral; it does not
quote the certification as settled, and P69-4 is not unlocked by
this memo alone.**

## 1. Deciding numbers (cut Λ = 6, M1 ε-extrapolation, nat/m⁴)

The new rung, h = 0.0078125:

| setting | ρ_const | ρ_flat |
|---|---|---|
| Q2 (dξ, dk⊥) = (0.01875, 0.03) | **+0.0021872193691532577** | +0.00150444790136911 |
| Q baseline (0.075, 0.12) | +0.0021876718021029413 | +0.001504735714403376 |

Both reads are below the 5×10⁻³ bar by a factor ≈ 2.29. The two Q
settings agree to 2.1×10⁻⁴ relative — the (ξ, k⊥) quadrature
remains converged at the new rung; the replacement has not
re-opened it. Per-cut profile at Q2 (const): +3.02×10⁻⁶ (cut 2),
+3.55×10⁻⁵ (3), +3.98×10⁻⁴ (4.5), +2.19×10⁻³ (6) — the residue is
still carried by the high-(ξ, k⊥) ladder-top sector, the anatomy
P69-1 recorded, now at certified size. Model-variant spread at
cut 6 (M1–M5, full + finest-four): Q2 [0.0021266, 0.0022201] —
every registered model variant reads below the bar at the new
rung. The S1 extraction's own fit residuals at the rung: median
≤ 3.8×10⁻⁷, p99 ≤ 2.9×10⁻⁶ per (ξ, k⊥). Fixed-ε = 0.125
diagnostic (cut 6, const): +5.203×10⁻⁴ — the diagnostic series'
fall continues (0.494 → 0.00235 at h = 0.015625 → 0.00052 here).

The extended Axis-H ladder (Q baseline, const, cut 6):
+0.579278 (h = 0.25) → +0.305942 (0.125) → +0.107626 (0.0625) →
+0.031618 (0.03125) → +0.008487 (0.015625) → **+0.002188
(0.0078125)** — strictly falling at every rung, no plateau.
Fitted exponents over the extended ladder: Q baseline all-fit
1.6436 / last-three 1.9266 / last-two 1.9559; Q2 all-fit 1.7972 /
last-three 1.8811 / last-two 1.9267 — the h² class, the exponent
converging to 2 exactly as P69-1's anatomy said it would. Fitted
crossing h: 0.01192 (Q baseline, last-two), 0.01200 (Q2,
last-two), 0.01292 / 0.01238 (all-fit) — against the registered
prediction ≈ 0.0118.

## 2. The certified setting (verbatim) and the clause reads

**CERTIFIED SETTING — the validated subtraction assembly, stated
in full:** P60-1R route A assembly on the constant β = 0.45 and
flat controls (β_site = 0.45, KN = 0.7975); extraction = (S1)
ODE-DERIVATIVE ASSEMBLY (P69-1 run record §2: per (ξ, k⊥), pair
derivatives from the GF's own ODE, amplitudes least-squares fitted
to the block's pair samples at separations 0..6h, source column
c = 0; P = g(ε), Dxx = −g″(ε), A = 2g′(ε); the same S1 extraction
on the analytic const-β lead, bracket1 = T_GF − T_lead); ε-fit =
inherited model M1, R(ε) = ρT + aε² + bε² log ε, full ladder;
relative ε-ladder ε/h ∈ {0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0};
**h = 0.0078125; (dξ, dk⊥) = (0.01875, 0.03) (Q2); L = 200; cut
Λ = 6** (cuts {2, 3, 4.5, 6} read); GF blocks
`phase444/gf_p444/gf7_{constp,constm,flat}_Q2_h0.0078125.npz`
(inherited generator `phase66/p661_gf.py` `gf_blocks_const`,
bitwise-controlled — run record §2/C-4; block md5s in
`results/p444_block_provenance.json`); second path =
discrete-propagator implementation of the same extraction.

Clause reads at the certified setting (candidate (a), evaluated
first per the registration):

- (i) |ρ_const| = 0.0021872193691532577 ≤ 5×10⁻³ — **PASS**
  (P69-1's binding failure is removed by the rung it registered).
- (ii) |ρ_const| / floor = 0.00218722 / 0.00150445 = 1.454 ≤ 3 —
  **PASS**.
- (iii) **PASS, by the scaling route** (stated plainly, with the
  perturbation anatomy beside it): the ε-shift perturbation
  (ε/h ∈ {0.75, …, 6.0}) reads +0.0021616015809766353 — within
  the bar; the Q-dial one-step perturbation is the Q-baseline
  setting at the same h, +0.0021876718021029413 — within the bar;
  the h-dial one-step-COARSER read is the ladder's own previous
  rung (+0.008487 at h = 0.015625), above the bar — that is the
  crossing anatomy itself, not an accident signature: the read at
  the certified setting is the sixth point of a strictly
  monotone six-rung ladder descending through the bar under a
  fitted h²-class law (exponents above; fitted crossings
  0.0119–0.0129, all above the certified h), and the measured
  read itself is below the bar. The scaling law carries the read
  through the bar in the P66 (A-sys) pattern; the pass is not a
  lone zero-crossing (the read is positive, of the ladder's sign,
  and 2.29× inside the bar).
- (iv) full-ladder vs finest-four M1 fits: +0.00218722 vs
  +0.0022114373668654687 — agree to 1.11% ≤ 25% — **PASS**.
- (v) second path (discrete propagator): ρ_const =
  +0.002186935471354777 — same sign, ratio 0.99987 — **PASS**.

Candidate (b) — the same assembly at (dξ, dk⊥) = (0.075, 0.12)
(Q baseline), blocks `gf7_{constp,constm,flat}_H3_h0.0078125.npz`
— passes ALL clauses identically ((i) 0.00218767; (ii) ratio
1.454; (iii) ε-shift +0.0021620447105642955, scaling exponents
1.6436 / 1.9559, crossing 0.01192; (iv) 1.11%; (v) second path
+0.002187387579445907, ratio 0.99987) and is recorded as the
concurring setting.

## 3. The registered predictions, tested (reported verbatim)

- ρ_const: predicted +0.0023 (last-two exponent 1.897; computed
  from the stored stretch read: +0.002279) / +0.0029 (all-fit
  1.546; computed: +0.002906). **Measured +0.002187** — 4.0% below
  the last-two prediction, 24.7% below the all-fit prediction,
  and below the bar, as both predicted. The last-two (h²-class)
  prediction was the accurate one, again.
- Clause (ii): predicted to hold with flat ≈ +0.0016–0.0019.
  **Measured flat +0.001504** — just below the predicted band's
  low edge (−6.0%; the stored-exponent figure is +0.001566): the
  flat control fell slightly faster than predicted (its last-two
  exponent steepened 1.895 → 1.953). Clause (ii) nevertheless
  holds with room (ratio 1.454 against the bar's 3), as predicted
  in substance. This undershoot is reported, not smoothed: it
  does not touch any clause.
- Crossing h: registered ≈ 0.0118; the extended ladder's fitted
  crossings are 0.0119–0.0129 by exponent class and Q setting —
  the registered figure stands within 1% on the last-two class.

## 4. Controls (summary; full record in the run record §2)

C-1 the original P69-1 checker re-run unmodified: ALL PASS (33).
C-2 (G0) re-derived EXACT (rel. diff. 0.0 on both controls; FE
gate, sign checks, amended T2 all pass). C-3 the full stored
P69-1 ladder re-derived on this phase's machinery: 84
comparisons, worst rel. diff. exactly 0.0. C-4 the GF generator
reproduces a stored block BITWISE. The new rung was believed only
after all four.

## 5. Follow-ups and the status of the neighbouring items

- **GATE REFERRAL (the immediate follow-up):** the §2
  certification claim — which rests on clause (iii)'s scaling
  route — goes to a gate in landing order before any quotation
  (ledger entry 1168). On the gate's confirmation, the certified
  assembly above is the validated subtraction that P69-4 adopts
  under P66-2/P66-3's (G3) gates ("P66-1" in those registrations
  reading as "Phase 69's certified assembly at its certified
  setting", per CHECKPOINT69's certification rule — the setting
  now being Phase 444's §2 setting, the rung F-P69-1a registered
  for exactly this purpose). This phase launches no successor.
- **F-P69-1b (higher-order/Richardson GF solve) — status note
  only (not in this charge):** its registered premise was "the
  assembly-level follow-up IF F-P69-1a's rung is not run". The
  rung IS run and certifies, so that premise lapses; 1b stands
  registered and uncharged. Its object remains real — the
  residue is still carried by the high-(ξ, k⊥) discretisation
  term (§1's per-cut profile) — and a higher-order solve remains
  the named route to certified margin at COARSER h, should a
  future item want it.
- **F-P69-2a (the ≥ 8-point ε-ladder at fixed h from P69-1's
  independent-ε assembly) — status note only (not in this
  charge, not part of this approval):** untouched by this phase;
  its dependency (P69-1's assembly) is the assembly §2 certifies,
  and nothing in 444's outcome changes its registration.

## 6. Scope fences

C12: a subtraction-certification result on a pre-existing designer
configuration; no transport claim; no row priced by this item.
The certification claim of §2 is gate-referred and is not quoted
as settled anywhere in this phase's output.

## 7. Three goals

(1) **FTL drive/mechanism:** no drive read and no transport claim
— this item is instrument work for the programme's pricing
substrate: the route-A subtraction that the stationary price
items stand behind now certifies at (G2′)-grade at the §2 setting
(gate-referred), removing the certification block that has gated
those prices since Phase 60. (2) **Functional wormhole:** no
throat read taken; the tube price line is among the gated items
behind this certification and is otherwise untouched. (3) **Best
subluminal record:** no content.

**DESK: NO DATA CONTACT.**
