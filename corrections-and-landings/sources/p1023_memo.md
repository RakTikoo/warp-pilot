# Phase 1023 — THE GRADED-TRANSITION THREADING: memo

Charge: ledger entry 2088 (phase 1012's priced successor S1+S2).
Verdict: **D2 — THE THREADING IS BOUNDED AT THE SET LEVEL.**
The Hermite doorway line closes with this anatomy.
No ledger append was made.

## S3 registration ruling (entry 2088), as registered and applied

Node feasibility is posed at the **acceptance band Phi ∈ [0.25, 4.0]**;
the strict search band [0.30, 3.90] is a solver preference only.
Implemented in `p1023_lib.verify_node` (Phi read directly; `p985_lib`'s
`target_ok`, which encodes [0.30, 3.90], is not used as a clause) and
in the march's Phi deficit. The ruling is prospective; 1012's D2 is
not re-decided.

## Entry controls — all pass

- 1012 winning guide's dense worst reproduced through the same code
  path: **−785034.599594 vs banked −785034.599594, diff 0.0**.
- Guide node record: 20 nonzero nodes re-verified; margin_C max abs
  diff **0.0**; all 20 feasible under the acceptance-Phi predicate.
- EC-999-B at 4.272: **1.426658098881224e-07, diff 0.0**, true-frame
  confirmation passes.
- Node exactness 0.0; no-field identity 0.0.

## The graded mesh and the re-march

57 base nodes; factor **8** (h/8 = 0.0003125) on the ten transition
intervals (C1 switch ×2, C2 switch ×2, C2 backward entry ×3, boundary
links [4.3245,4.327], [4.652,4.6545], [4.712,4.7145]); 70 inserted
nodes, 127 total. Proximity-threaded solves (feasibility first under
the re-registered predicate; COMP_SCALE proximity to predecessor +
successor anchors). **66/70 inserted nodes are node-feasible.**

### What dissolved (mesh artefacts in 1012)

- **C1 switch (4.2995):** threaded. Proximity costs fall monotonically
  across the graded intervals (87.22 → 25.63 → 9.22 → 2.41 → 1.07 →
  0.40 → 0.05): the jet step grades smoothly at h/8. 1012's forward
  replacement cost there was 167.76.
- **C2 backward entry (4.687–4.6895):** threaded, margins 6.69–7.25 —
  where 1012 found **no feasible pert in either direction**. (Its
  4.687 graze record, Phi = 0.299975, is inside the acceptance band
  under S3, and grading supplies the rest.)
- **Boundary links:** all inserted nodes feasible, including the old
  global worst, the C2 exit [4.712, 4.7145].

### What persisted (the set-level boundary)

A four-radius pocket on the C2 switch approach,
**r = 4.68075, 4.6810625, 4.681375, 4.6816875** (inside
[4.6795, 4.682], at h/8): no feasible pert found. The best candidates
have **positive Type-I margins (+0.73…+1.70) but 34–57 non-Type-I
directions** — the failing clause is Type-I completeness, not margin
and not Phi (Phi 0.33–0.51, inside the band). The verbatim-family
diagnostic (`p1023_pocket_diag.json`) closes the obvious escapes:

| radius | carried-branch pert (from 4.682/4.6845) | zero-side pert (from 4.6795) |
|---|---|---|
| 4.68075 | margins +3.295, **44 non-Type-I** | +0.025, **122 non-Type-I** |
| 4.6810625 | +0.891, **35 non-Type-I** | +0.012, **122 non-Type-I** |
| 4.681375 | +0.868, **31 non-Type-I** | −0.009, **122 non-Type-I** |
| 4.6816875 | +0.967, **24 non-Type-I** | −0.032, **122 non-Type-I** |

Neither family is feasible at the pocket radii, from either side, at
h/8. The feasible set pinches to non-Type-I there: this is a boundary
of the feasible set itself, in the pre-registered fork's terms.

### The dense field still does not carry

Grading is a double-edged instrument: the Hermite second derivative
inherits (Δjet)/(h/8)² = **64×** the h-form amplification of any
surviving jet jump. Where grading shrank the jumps (C1), the field
improves; where the feasible perts remain far in scaled jet space
(C2 approach proximity costs up to **4856**; exit link up to 4856),
the dense read worsens. The graded guide's dense worst is
**−1.9455e7 at (β=0, r=4.712078125)** vs 1012's −7.8503e5 — with
66/70 nodes feasible. Node feasibility and dense feasibility have
fully decoupled at this grading: the wall is the jet jump, and the
jump does not grade at the C2 switch because the feasible family
itself ends there (the pocket above).

The graded guide's own Phi span is **[0.2786, 3.9340]**, inside the
acceptance band.

## The Phi-guarded repair — a failed repair, reported as such

v2.4 with a hard Phi guard on every line-search candidate (field Phi
at the evaluation radii must stay in [0.25, 4.0]). Rounds 0 and 1
both stalled: **every tried step (α = 4.0, 2.0, 1.0 at λ = 0.1 and
0.3) broke Phi** — candidate Φ_max 10.65–20.12, the same break 1012's
unguarded repair banked at Φ_max = 20.26 — and the guard rejected
them all. The registered two-consecutive-stall stop fired. Final
field = the graded guide; final dense worst −1.9455e7. The v2.4 step
direction is Phi-breaking at unit scale from this guide: that is now
measured under the guard, not merely inferred from 1012's outcome.

## Sampled acceptance and certificate

985-form sampled acceptance of the final field (extended set, true
frame): **97,335 samples; 110 decided-bad, all non-Type-I flags;
0 below-floor; 0 unadjudicated; carries_sampled = False.** The
certificate did not run (charged only on a sampled carry); governor
untouched (0/15,500).

## Spend and incidents

0/200 audits, **28,538/200,000 screens**, 130/20,000 refined — within
caps on every axis. One append-only spend ledger
(`p1023_spend.jsonl`) mirrored after every stage; the cap guard reads
the cumulative spend file inside the march loop.

- **I-1023-1:** the march's first form (NM maxfev=350 × 3 seeds) cost
  ~118 s/node; it was stopped after 2 banked nodes (stop confirmed),
  and re-based to maxfev=200 × 2 seeds, all candidates still
  full-verified before acceptance. The 2 banked nodes stand under the
  same predicate.
- **I-1023-2:** the Phi guard interacts with v2.4's inherited line
  search: Phi-rejected alphas count as non-improving, so the
  downs ≥ 2 break exits after α = 1.0 and the smaller alphas
  (0.5, 0.25, 0.12) were never tried. The two-stall stop is the
  registered stop, so the failure stands as posed; a sub-alpha search
  under the guard is a successor instrument question, not run here.

## Fork disposition

Pre-registered fork: deaths persisting at h/8 are boundaries of the
feasible set. Measured: three of the four deaths dissolved (mesh
artefacts); the C2 switch death persists at h/8 as a Type-I pinch
with both families infeasible verbatim at the pocket radii. The
threading is bounded at the set level and **the Hermite doorway line
closes with this anatomy**: pointwise feasibility at the floor
(985), an exact jet-carrying form (999), branch-coherent threading
inside the clusters (1012), and grading (1023) all stand; the doorway
does not carry, and the obstruction is localised to the C2 switch's
feasible-set boundary plus the ungraded jet jumps it forces.
