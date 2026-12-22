# Phase 1120 — Memo: SCHEDULE RE-TIMING, scoping and kill-test

**Verdict: K2 — the kill bar fails. The schedule re-timing genus,
in the registered dwell form, is dead at this address at
kill-test strength.** The carrier attack worked exactly as posed
— and the redistribution moved the failure to the slice the
dwell made faster. Nothing committed; no path banked; 1105's
path and QS record 28/28 stand untouched.

## 1. The pose

The dwell schedule (registration section 2;
`work/p1120_sched.py`): a piecewise quintic-smootherstep
Hermite β(t) on 1105's standing path, knots at
u ∈ {0.0, 0.3, 0.5, 0.6, 1.0} carrying the standing schedule's
own s-values (0.0, 0.16308, 0.5, 0.6825600000000001, 1.0), with
s′ = s″ = 0 at every knot. At the F17 dwell centres
(u = 0.3, 0.5, 0.6) β is bit-for-bit the standing schedule's β
(1.04077, 1.125, 1.17064) and β̇ = β̈ = 0.0 EXACTLY as evaluated,
at both probe Ts — both DEV device terms (β̇·v_S, β̈·v_S) vanish
identically at the centres. C², non-decreasing, same T, same
endpoints: the dwell redistributes β̇ within the same morph
duration (peak |β̇| 0.06739 at u = 0.55, ×1.826 the standing
peak; peak |β̈| 0.16343 at u ≈ 0.579, at non-slice instants).
The QS record is schedule-independent and was not re-run.

## 2. Entry controls — all pass

EC-1120-PATH (record level, diff 0.0; QS record holds 28/28)
and EC-1120-F17SET (record level: classification D 0 / E 0 /
F17 5 / C 18 / other 0, both C sets, the five F17 qs_mm at
diff 0.0) pass; EC-1120-T15.872 and EC-1120-T12.6976 reproduce
1105's banked probes canon-equal under the standing schedule
(probe entries + slices + adjudications + attributions,
diff 0.0; debts 5 and 23). Stage 0 spend: 14 audits /
728 screens / 28 refined.

## 3. The kill-test reads

**Carry control, T = 15.872 under the dwell: debt 26.**
Every dwell-centre slice reads debt 0; C reads 0 (banked 5 —
shrunk to zero, the expected direction). All 26 kills sit at
the one non-centre slice the dwell made faster:
u = 0.7886751345948129, β = 1.2061161465549,
r = 24.5156185899, ALL 26 directions — non-Type-I at mp
(typeI_mp False), f64 mm non-finite (−inf), im_over_scale
0.7267–0.7355. Control damage, on its face: the dwell form
does not hold even the control rung.

**Deciding probe, T = 12.6976 under the dwell: debt 29,
classified D 0 / E 0 / F17 0 / C 3 / other 26.**

- **F17: ZERO kills. Bar clause (i) PASSES.** All five banked
  Type-I breaks are gone. The centre slices (u = 0.3, 0.5, 0.6)
  read debt_f64 0, Tier M at their frozen values — the slices
  read exactly their frozen states, as posed.
- **The 26 other kills** are the control's address, at the
  rung's larger jets: (u = 0.7886751345948129,
  β = 1.2061161465549, r = 24.5156185899), all 26 directions,
  non-Type-I at mp, f64 mm −inf, im_over_scale 0.8345–0.8408.
  **The frozen attribution is clean** (qs_mm
  +0.00151…+0.00182, qs_bad False, Type-I holds frozen): the
  frozen state at that (β, r) is healthy with ~1.6e-3 margins.
  The break is purely TD-side — the dwell's jets at that slice
  (β̇ = 0.029109 vs the standing 0.016407 at that slice, at a
  different frozen point, β = 1.206116 vs 1.233253) break
  Type-I wholesale at r = 24.5156185899. Bar clause (ii)
  FAILS.
- **Cluster C: as read vs as expected.** At its banked slices
  C read ZERO at both probes (rung 18 → 0; control 5 → 0) —
  the pre-registered expectation, met exactly: with β̇ = β̈ = 0
  at u ∈ {0.3, 0.5, 0.6} the DEV carrier is off and C's slices
  read their dust-positive frozen states. The deviation is at
  the fast slice: 3 C kills at (u = 0.7886751345948129, anchor
  radius, dirs {14, 20, 22}), td_mm −2.76e-16 / −2.25e-17 /
  −2.78e-16, Type-I at mp, frozen margins +3.72e-14…+3.82e-14 —
  C's own genus (β̇·v_S at the anchor, v_S = 1) tipping three
  dust-margin directions at the slice where the dwell raised
  β̇. By the registered definition this is a material change
  (C kills at u ∉ {0.3, 0.5, 0.6}); it is a read, not a target —
  C was not acted on and PROMOTED was not fired.

## 4. The anatomy, in one paragraph

Zeroing the schedule jets at a slice removes DEV-carried
defects at that slice, completely and exactly as 1104's
attribution predicted — F17's five Type-I breaks and all 23 of
C's banked kills vanish at the dwell centres. But a dwell
inside a fixed morph duration is a redistribution, not a
removal: the β̇ the centres shed reappears in the remaining
intervals, and at the u = 0.7887 slice of the [0.6, 1.0]
interval it breaks Type-I at r = 24.5156185899 in every
direction (im ~0.84, not a hairline) at both Ts, and tips
three of C's dust margins at the same slice. The genus's
premise — that the path's thin addresses are only where the
standing schedule happens to be fast — is refuted by the read:
under this schedule the binding address is wherever the
schedule is fast, and the path has a TD-fragile radius
(r = 24.5156185899, frozen-healthy at +1.6e-3) waiting at the
first fast slice the dwell creates.

## 5. The pose line's remainder, plainly (per the K2 form)

- The rung's residual under the STANDING schedule stands as
  banked: T = 12.6976 fails on F17 5 + C 18; T = 15.872
  carries modulo C's 5; **T\* ∈ (12.6976, 15.872] modulo C is
  the descent's standing record.** The dwell schedule improves
  nothing — it fails the control rung outright.
- F17's attack surface is now: fattening (closed structurally
  at entry 2196 — three construction forms, no validity radius
  at production jet scales) and schedule re-timing in the
  dwell form (this entry — dead at kill-test strength). Both
  named genera at the F17 address are decided. What remains
  unposed, recorded as an observation and NOT priced by this
  phase: a schedule genus that does not pay for its dwells
  inside the same T (a longer morph with dwells — a T*
  trade, not a T* improvement), and any attack on the newly
  measured TD-fragility at r = 24.5156185899 (frozen-healthy,
  motion-broken at β̇ ≳ 0.023 at β ≈ 1.206 — a fact about the
  path's motion profile, banked here for the descent's future
  registrations: any future schedule must be read at the
  u = 0.7887 slice with this address in view).
- Cluster C stands under its existing disposition (the
  micro-successor priced at 1101/1104, not charged; PROMOTED
  not fired — its banked-slice sets only shrank here, and its
  3 new kills are dwell-schedule artefacts at a schedule that
  does not stand).

## 6. Spend and incidents

Total: **28 audits / 1,483 screens / 83 refined** — inside the
registered envelope (28 / 4,000 / 500) on every unit, audits
landing exactly on the registered figure; against the charge's
nominal caps the audits read 28 vs 20, the difference being
incident **I-1120-1** (registration-time re-pricing, filed on
the registration's face before any read: the full-probe entry
controls cost 14 audits as in 1114/1116, not the ~6 of 1116
memo's event-level stage-0 price from which the nominal 20 was
evidently summed; 14 + 7 + 7 = 28; no bar, floor or objective
changed). The QS mirror stayed at zero (no QS-route work).
No other incidents: no guard stop fired (the priority-rule
check passed by construction), no restarts, no re-runs.

Deliverables: `p1120_registration.md`,
`p1120_schedule_table.json`, `p1120_stage0.json`,
`p1120_probes.json` (both dwell probes' full records,
classifications, the C read, the bar), `p1120_verdict.json`,
`p1120_spend.jsonl`, this memo. No ledger append by this phase.
