# Phase 993 — Re-entrance and Island Cartography

Charge: ledger entry 2048 (Intake 53). Verdict: **R1 — A FINDING** (the island is an extended volume; the re-entrance leg is a scoped negative). Coordinator phase; NO ledger append. DESK: NO DATA CONTACT.

## The two questions

(a) **Re-entrance.** 944's criterion is non-monotone in β, so legality past c need not be one interval ending at the front. Does any banked jet, illegal somewhere in (1, β₁), become legal again at higher β?

(b) **Island cartography.** 984 found one feasible perturbation P\* at the anchor (feasible at every hard-core radius on the full speed set) whose scalings 0.01–0.5 toward the background are all infeasible. Is the feasible set around P\* a point, a curve, or a volume — and how far is it from anything buildable? The answer prices 984's reopening (ii), a build form whose interpolant carries its jets by construction.

## Method

**Jet registry (48 jets).** A_bg: the member background at the 19 hard-core anchor radii. A_island: the same radii with P\* applied. C_member: 982's member jets at 8 zone radii (doorway 4.2906185899; band_left 12.4906185899, 12.6656185899; band_right 16.0406185899; cf_17p4 17.4656185899, 17.6156185899; deep 2.5906185899, 2.6406185899). B_hd954 / B_mc954: 954's banked HD and MC doorway jets. The cartography space is the 11-component FULL_KEYS pert space of 984's registered form; ds0 is not a direction in that form (the S value is not perturbed), stated here as a scope limit.

**Legality (uniform, 984's form).** A jet is legal at β iff every one of the 26 directions is Type-I, every EC margin ≥ 0, and min-dir D3 > 0.

**Screens and deciding reads.** The β scan (stage 1) is f64: the analytic route (read_dirs980 — margins through wa's orthonormal Eulerian frame, D3 through the hybrid adapted frame) for the 980-route jets; 954's own route for the supplier jets. Deciding reads (stage 2 adjudication, spot checks) are mp: Tcov through the sound route (987's `_tcov_mp987`; the twin `tcov_mp954` for the supplier jets, validated frame-free against the f64 Tcov at 1e-12), with Type-I, margins and D3 read in the **true adapted frame** — the frame fully orthonormal in the metric g (see I-993-1; the true-frame spectrum reproduces wa's margins to 8.3e-15 at the validated island points). Sound routes only: that_mp962/that_mp980 were never used; that_mp987 was used only as the Tcov source and as the lineage comparison in EC-4a.

**Entry controls (stage 0, all pass; `p993_controls.json`).** EC-1: 984's island feasibility at R_NUC reproduced through 984's own verify route — feasibility exact, margins to 1.7e-12, Type-I all match, D3 to 5.3e-12 relative (calibration note in I-993-1's annex). EC-2: 954's banked HD/MC D3 and margin values reproduced at diff 0.0. EC-3: the mp twin validated — zero-jet identity against the 944 mp route; Tcov against the f64 supplier Tcov at 9.6e-13/1.0e-12; HD frame agreement in full (Φ = 1 at that jet). EC-4b: the deciding read validated against the f64 route at σ ≠ 0 island points (margins to 8.3e-15, hybrid D3 to 5.9e-12, true-D3 sign match, σ = 0 identity exact). EC-5: the member's σ exposure (below). EC-5b: member ≡ host exactly at all 19 anchor radii (max jet diff 0.0), so family A and the whole cartography are spec-independent.

## (a) Re-entrance — no window at scan scope

All 48 jets were read on β ∈ [1.0, 2.5] at step 0.005 (301 points, 26 directions). **No jet has a candidate re-entrant window**: every jet's legal set on the grid is either a single segment starting at β = 1.0 or (four member jets) the whole grid. Refined first-illegal onsets (bisection, brackets ≈ 1.6e-4 wide; `p993_windows.json`):

- Background anchor jets: onset rises with radius, 1.0198 at R_NUC to 1.2346 at r = 24.5156185899. (The R_NUC value sits inside 984's sound bracket (1.01, 1.02].)
- Island jets: onsets 2.2558–2.2702 — with P\* applied, every anchor radius stays legal from β = 1 to ≈ 2.26.
- Member jets: doorway, band_right and both deep radii never go illegal on the grid; band_left onsets 1.0305 (r = 12.4906185899) and 1.0641 (r = 12.6656185899); cf onsets 1.0444 (17.4656185899) and 1.0261 (17.6156185899) — the earliest member onsets past 1, at jet level on the audit radii.
- HD doorway jet: legal only at β = 1.0 exactly (refined onset 1.0027). Its banked D3 headroom (+0.20 at β = 1.5, +0.03 at β = 2.0) does **not** carry legality past c; an EC margin binds immediately.
- MC doorway jet: hybrid-frame segment [1.0, 1.66] — a frame artefact (below); in the true frame it is already illegal at β = 1.0.

Spot checks (stage 2): the worst illegal point of each family was re-read in the true frame at mp precision; illegality confirmed in all five families — the absence of windows is not a screen artefact at those points. A window narrower than 0.005 in β, or living only between the 26 sampled directions, is not excluded. Price of going further: β step 0.001 plus true-frame curves for the 21 non-member jets ≈ 40,000 screens + ~2,000 refined (≈ one coordinator-day).

## (b) The island is a volume

Mapped at r = 24.2156185899 (R_NUC), 24.4906185899, 23.8156185899, through 984's own oracle (verify_jet984, the EC-1 path; P\* re-verified feasible at all three radii). The map is radius-independent to ~10% across the three radii (`p993_island_map.json`).

**Shape.** A volume with one thin face. 38 of 48 random points inside the 0.7× axis box are feasible, at all three radii. Of the 22 axis half-directions, 12 run past the probe ladder cap (t\* = 3.5 scaled units, extent at least that); no probed ray shows re-feasibility beyond its first gap.

**The thin face is toward the background.** Along the scaling ray s·P\*, feasibility switches on only at s\* ∈ [0.9609, 0.9629] (R_NUC), [0.9590, 0.9609] (24.4906), [0.9668, 0.9688] (23.8156): the island is separated from the background by an infeasible shell, but the shell is thin — ~3–4% of P\*'s amplitude. (984's shrink probe stopped at 0.5; the threshold was never located.) Outward, s·P\* stays feasible at 1.1× and 1.25×, fails at 1.5× (β = 1.75 margin) and 2.0× (β = 0 margin).

**Tight axis faces** (scaled units u_k = max(|P\*_k|, 0.02·bounds width); R_NUC values, raw-unit half-widths in brackets): da0− 0.044 [0.12], da2− 0.084 [3.6], dsg1+ 0.070 [0.34], dsg2− 0.088 [6.2], ds2− 0.131 [23.5], dsg1− 0.180 [0.89], dsg2+ 0.266 [18.9], dsg0+ 1.19 [0.166], da1+ 1.97, ds2+ 2.19 [393]. Random-direction extents: 0.029–3.5, median ≈ 0.32 scaled units. Almost every boundary binds at β = 2.0 (the top of the speed set) on an EC margin; the single D3-bound axis is dsg0+ (also at β = 2.0).

**Pricing 984's reopening (ii).** A build form whose interpolant carries its jets by construction must (a) deliver ≥ ~96% of P\*'s amplitude at the anchor centres — centre jets of |ds2| ≈ 172, |dsg2| ≈ 68, |da2| ≈ 40 — and (b) hold those centre jets inside the tube above, whose tightest half-widths (~0.12 in da0, ~3.6 in da2, ~23 in ds2, ~0.34 in dsg1, ~6.2 in dsg2, raw units) are far looser than the centre matching 984 already achieved (2.6e-11). **Centre accuracy was never the problem; amplitude and flank control are the price.** The flank half of 984's bound (narrow writes continuum-catastrophic between centres; leg (b), the S-window breaks at β = 1.0625) is untouched by this map and stands in front of any realisation on this member.

## Incidents

**I-993-1 — the adapted frames are orthonormal only where γ's tangential eigenvalue is 1 (the phase's instrument finding).** EC-4 as first posed failed: the lineage mp read (that_mp987) and the f64 route disagreed at the island points (max ΔD3 484.6, max Δmargin 0.913) although the jets, the derivative tensors and Tcov agree across routes (Tcov to 5.7e-14). Localisation: the frames. that_mp987/that_adapted_mp build the radial leg from the m-jets' unwrapped B = 1/(1 − 2m/r); _frame_np/_adapted_from_T build it from the wrapped γ(n, n) but leave the tangential legs Euclidean-normalised. Both are orthonormal only where γ's tangential eigenvalue is 1 — true for the plain (a, m, S) host, false wherever a supplier rescales the tangential metric: the HD wrap (γ_tangential = e^{2σ}) and the MC areal sector (γ_tangential = 1 + χ). Deciding reads in this phase were rebuilt on the true adapted frame (every leg normalised in g itself); that frame's spectrum reproduces wa's margins to 8.3e-15, and at σ = 0 it coincides with every lineage frame exactly (EC-4b identity, diff 0.0).

Measured consequences. (i) At 984's island points (σ = dsg0 = −0.139), the lineage frame reads D3 = 731.50 where the true/hybrid routes read 1173.02. (ii) **954's MC doorway jet is non-Type-I in the true frame at its banked pose point**: at β = 1.0, direction 0, D3_true = −0.023894 against the hybrid frame's +0.006716, and the frame-free quartic of the mixed tensor (traces + polyroots, an independent numerical path) confirms a complex eigenvalue pair −0.5086 ± 0.1340i; the full 26-direction true-frame read finds 17 of 26 directions illegal at β = 1.0. Its banked hybrid-frame read (Type-I, worst margin +0.104, min D3 +9.83e-4) does not survive the frame correction. The HD doorway jet is unaffected at its point (σ = 0 there, Φ = 1). The 944-line reads are unaffected (plain host, γ_tangential = 1). Exposure on 982's member (EC-5): σ ≠ 0 at 1,428 of 127,002 grid radii, |σ| ≤ 0.01348 (|σ1| ≤ 16.77, |σ2| ≤ 1.99e5); the member's margins were decided through wa's true frame, its D3 leg through the hybrid frame, and 987's certificate reads through that_mp987 — whether any banked deciding read at a σ ≠ 0 point moves under the true frame is a re-audit question for the parent, posed here, not run under this charge. Annex (for the avoidance of doubt): at the contested MC point the spectrum was computed four independent ways — mp.eig on the coordinate mixed matrix g⁻¹Tcov, mp.eig on η·That in a wa-recipe eigenframe, mp.polyroots on the mixed tensor's characteristic quartic (coefficients from traces), and mp.eig on η·That in the true adapted frame — and all four return the complex pair; only the hybrid frame's η·That returns a real spectrum, because that matrix is not similar to the mixed tensor when the frame is not orthonormal. No eigensolver failure occurred at any point in this phase; the artefact is the frame, not the solver.

**I-993-2 — coordinator's builder slip, caught by the controls.** Stage 0's first run built the bare host (build984() without the banked spec). EC-5's anomaly (σ identically zero on a member whose design carries σ writes) exposed it before any deciding read ran; stage 1 had not started; no result was contaminated. Stage 0 was re-run in full on the corrected builder; EC-5b then showed the anchor work is spec-independent anyway.

**I-993-3 — VM restart during stage 3.** The restart killed stage 3 inside radius 2's random probes. Radius 1 was fully banked; radius 2's unbanked partial probes were re-run on resume (their log lines survive in `p993_stage3.log`); no deciding read was lost.

**EC-1 calibration note.** The D3 leg of the island reproduction is read at relative tolerance: the banked min_d3 values are O(1e3), where the 1e-9 absolute bar set at registration sits below f64 accumulation noise (achieved 6.9e-09 abs = 5.3e-12 rel, feasibility and margins exact). Recorded here rather than silently re-barred.

## Spend

Final cumulative (one append-only file, mirrored per stage; `p993_spend.jsonl`): audits 7 / 100, screens 9,355 / 80,000, refined 141 / 8,000 — inside caps on every axis. Stage 0 was run six times in full or part during the I-993-1/I-993-2 resolutions; all runs are in the spend record.

## Files

`p993_controls.json` (entry controls + EC-3b evidence + EC-5 exposure), `p993_scan_curves.json` / `p993_scan_summary.json` (stage 1), `p993_windows.json` (onsets, spot checks, MC true-frame read), `p993_island_map.json` (cartography), `p993_spend.jsonl`, `p993_verdict.json`, stage logs.
