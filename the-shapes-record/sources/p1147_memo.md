# Phase 1147 memo — THE FOOTPRINT CAMPAIGN, STAGE 1: THE JOINT SOLVE AND THE QS RE-COMPLETION

**Verdict: J2.** The construction fails acceptance clauses A1 and A2 on the needle block, at the flanks. The well block was not attempted (the registered sequential rule), the QS re-completion never ran, and 1136's 276-write path remains standing. The solve's best tentative is filed as a record object (`p1147_path_working.json`). Stage 2 does not charge. Total spend {50 audits / 43,457 screens / 338 refined} against caps {100 / 60,000 / 4,500} — inside on every axis.

## 1. Entry controls (all pass, before the solve spent)

- EC-1147-SPEND / EC-1147-OBJECT: pass, record-level (spend files in this phase's own directory; caps {100/60,000/4,500}; the 12 needle writes at morph indices {0–3, 12–15, 20–23} with the registered centres, width 0.006, and segments).
- EC-1147-FITS: the six stage-0 ladders at W1/W2/W3 on the 276 and 224 paths reproduce `p1141_dependence.json` at diff 0.0 — fits, binding fold mm_ec everywhere, carrier identical at W1 only. W1's standing-path c2 = 75.63183140161303 (the amplitude clause's pre-value).
- EC-1147-QS: the β = 1.08 conviction reproduces at diff 0.0 (debt 21 at r = 24.4656185899, Tier_M_nonvac = −0.0016529916668299258, reposed_ok False).
- EC-1147-NEEDLE: through 1142's own functions, the steady route at (24.25, π/2) reads +1.6339111831975653e-06 and the frozen TD route −0.3032085733349221, both at diff 0.0.
- EC spend {2/913/23}, inside the {3/1,100/40} sub-guard.

## 2. The needle footprint on the standing path (the definition reads)

The disease is worse between the samples than at them — the footprint's first full read:

- 217 of 300 frozen TD states bad; 5,078 of 7,800 pose directions bad at the anchor.
- The worst states are at the lattice radius r = 24.2456185899 (0.0006 from the named flank 24.245): min margin −338.58 at β = 1.045, −336.98 at 1.04077, −336.00 at 1.04, all 26 directions bad — against −0.303 at the needle point r = 24.25 itself. The span-edge lattice radii (24.2036185899–24.2186185899) are bad at all 12 instants.
- On the QS route the anchor is recount-clean (debt 0 at every posed instant, no worse than itself) but its footprint margins are bad at 16+ footprint radii per instant: the anchor fails A1's margins clause and A2 before any write is posed. Any successful construction had to repair all of this, not preserve it.

## 3. The joint solve (needle block)

Posed in 1120's pose-set form: the 12 inherited writes re-solved (36 jets) over 25 radii × 12 instants, analytic maps (verified against the builder at 5.7e-14), IC-J1 exact (0.0) and IC-FD pass before the first round. Pose violation at the anchor V0 = 11,384,406,308.74.

- Round 0: the LP (after the I-1147-1 equilibration repair) solves to optimality with a linearised violation of 442,574.20 — a claimed 25,000-fold reduction. Its step crosses singular states at fractions 1, 1/2, 1/4, 1/8, 1/16; the first finite landing (1/32, after the I-1147-2 ladder extension) gives true V = 7,951,945,410.26 with the bad-direction count UP (5,078 → 5,369). Smaller fractions (1/64, 1/128, 1/256, measured offline) are worse than V0.
- Round 1: the LP at the new point claims 442,574.196 again; the true violation rises to 13,792,806,911.57. Revert-and-stop; best = round 0's tentative (max |jet change| vs the anchor 6.19).

## 4. The acceptance of the best candidate (the deciding reads)

- **A1 FAIL at all 12 instants.** Recount debt 0 → 23/24/25: the step created QS debt at audit radii the anchor had clean, and the footprint margins stay bad.
- **A2 FAIL.** 241 of 300 frozen TD states bad (the anchor: 217) — the step pushed violations outward to the span edges; failures at every instant; several states non-Type-I with D3 to −6.36e11. Zero hairline adjudications: no failure was anywhere near a hairline.
- A3/A4 not reached.

## 5. Anatomy

The pose-set form was built on states ~1e-5 from the boundary (1116). This footprint's flank states sit at margins of order −300 with D3 gradients to ~5.6e14 — the linearisation is not a local model of the surface at any step the LP needs: its optimum is an artefact of the catastrophic rows' scale, its direction is singular-crossing at usable lengths, and its one finite step trades centre violations for worse flank violations on every deciding route (QS debt appears, frozen bad states increase). The failure is in the construction form on this footprint, not in a bar: the same 36 jets at width 0.006 that the old pointwise solves used to thread the centres cannot be jointly re-posed over their own flanks by sequential linearisation. A successor would need a different pose (e.g. states weighted/selected by reachability, or a wider write family — more centres or widths — posed against the flanks), charged fresh; nothing in this phase's record supports posing the well block on a needle block in this state, and the QS re-completion has no candidate to guard.

## 6. Incidents (on the construction record's face)

- **I-1147-1** — the round-0 LP returned HiGHS status 2 (model error) on the unconditioned system (coefficients to ~7.8e15). Repaired by objective-preserving row equilibration, verified offline; block re-run on banked definition reads, sub-guard re-based (I-1141-1's precedent). No deciding read or bar changed.
- **I-1147-2** — every registered step fraction landed non-finite. Repaired by extending the step ladder to 1/256 (first-finite rule unchanged) plus reuse of the banked anchor acceptance if the rounds end at the anchor. No deciding read or bar changed.
- **I-1147-3** — run 3 was killed mid-acceptance by a VM restart (2026-12-19 08:02 UTC; systemd and the daemon restarted with it). Banked records were intact (post_qs through β = 1.025, rounds 0–1, ledger consistent); the deterministic re-run reproduced both rounds at diff 0.0 and completed the acceptance from the banked reads.

Determinism checks that landed along the way: V0, the LP violation, and both rounds' true V reproduced at diff 0.0 across independent runs; the anchor's acceptance (A1 fail / A2 fail, 217 bad states) reproduced at diff 0.0 in runs 1 and 2.

## 7. Spend

| stage | audits | screens | refined |
|---|---|---|---|
| entry controls | 2 | 913 | 23 |
| construction (all runs, incl. repeated acceptance reads under I-1147-1/2/3) | 48 | 42,544 | 315 |
| QS re-completion | — not run — | | |
| **total** | **50** | **43,457** | **338** |
| caps | 100 | 60,000 | 4,500 |

The well block's scoped price and the QS stage's price were never spent. The spend record is `p1147_spend.jsonl` (+ `p1147_spend_qs.json`); the solve record, trajectories, and both candidates' full acceptance records are in `p1147_construction.json`; the entry controls in `p1147_entry_controls.json`.
