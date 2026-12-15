# Phase 928 — THE FIT AT SPEED, CONTINUED

The three goals: (1) a working FTL drive, (2) a functional wormhole, (3) the best subluminal record. This phase serves goal (1): it resumes 919's in-frame re-fit of the realised bump carrier at beta = 0.75 from the banked minimax candidate 919's screen guard stopped mid-descent, and — on the bar or a measured stall — runs 912's joint fit in-frame (demand and the audit's closure faces jointly).

## VERDICT: F2 — THE DESCENT STALLS

## Entry controls

- EC-928-a: 916's realised field rebuilt (E3, 1,062,573 DOF); dev_max / dev_rms and the realised audit reproduced at diff 0.0: True
- EC-928-b: 919's Stage 1 carry reads (beta = 0.5 / 0.625 / 0.75 / 0.875) reproduced at diff 0.0: True
- EC-928-c: 919's banked minimax candidate under the beta = 0.75 binding: dev_max 3.2179641207425737e-04 (diff 0.0), dstar 2.0080593771994789e-04 (diff 0.0), in-frame audit reproduced at diff 0.0: True; unbind restoration diff 0.0

## Stage 1 — the continued descent

- resumed from 919's candidate at dev 3.2179641207425737e-04; 11817 accepted steps in 6 completed passes; stop: bar_reached
  - pass 2: start 2.8825795023851026e-04 -> end best 2.7476081176538048e-04 (accepted 4155 / tried 4160, active at start 4162)
  - pass 3: start 2.7476081176538048e-04 -> end best 2.4898819780168162e-04 (accepted 1730 / tried 1732, active at start 1732)
  - pass 4: start 2.4898819780168162e-04 -> end best 2.1565520609174337e-04 (accepted 163 / tried 165, active at start 165)
  - pass 6: start 1.2381069405454904e-04 -> end best 1.0704208940144204e-04 (accepted 29 / tried 29, active at start 29)
  - pass 7: start 1.0704208940144204e-04 -> end best 3.8776121452642820e-05 (accepted 8 / tried 8, active at start 8)
  - pass 8: start 3.8776121452642820e-05 -> end best 3.2089106845594842e-05 (accepted 3 / tried 3, active at start 3)
- final: dev_max 2.9993029769880072e-05, dev_rms 1.0056067573891664e-05; anatomy: argmax r 1.7926829268292682e+01, 0 of 6,642 points above the bar
- audit p928_stage1_audit_p2: dev 2.7476081176538048e-04; admissible False; delta 2.7310951133910783e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_p3: dev 2.4898819780168162e-04; admissible False; delta 2.4886746000753928e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_p4: dev 2.1565520609174337e-04; admissible False; delta 2.1565520609174334e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_p6: dev 1.0704208940144204e-04; admissible False; delta 2.0051851156096187e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_p7: dev 3.8776121452642820e-05; admissible False; delta 2.0051851156096187e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_p8: dev 3.2089106845594842e-05; admissible False; delta 2.0051851156096187e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']
- audit p928_stage1_audit_bar: dev 2.9993029769880072e-05; admissible False; delta 2.0051851156096187e-04; failing faces: ['closes_t0', 'grid_closes_every_instant']

## Stage 2 — the joint in-frame fit

- SS3 grid machinery control diffs_zero = True
- joint fit: 3 banked events; internal success: None; faces at seed: 0; guard stopped: True
- endpoint: dev_max 2.9992912918291117e-05; audit: {'tag': 'p928_stage2_audit_endpoint', 'admissible': False, 'audit': {'admissible': False, 'delta_set_max': 0.00020051577409184234, 'set_sec_min': -0.0004653010575736665, 'set_typeI_fraction': 0.7384823848238482, 'closes_t0': False, 'grid_worst_sec': -0.00047380400118118696, 'grid_closes_every_instant': False, 'failing_faces': ['closes_t0', 'grid_closes_every_instant']}}

## Incidents

- I-928-1: a restart killed the Stage 1 driver mid-descent; the relaunch resumed the minimax from the banked cur / best coefficients — banked steps stand and were not re-run; unbanked in-flight screens at the kill are not counted (919 I-919-2 precedent)

## Spend

14 of 30 audits, 40554 of 30,000 screens, 14 of 300 refined evals.

DESK: NO DATA CONTACT
