# Phase 1097 memo — THE LAST AUDIT AND THE NEXT RUNG

Charge: ledger entry 2170. Caps 12 audits / 5,000
screens / 800 refined. **Spend: 9 / 1,229 / 156.**
Verdict: **D2 — the last audit passes (the QS
record is COMPLETE, 12/12, and 1092's verdict
upgrades to F1 in full), and T = 15.872 fails with
all 32 kills attributed: the setter MOVED — it is
not the DEV address renewed, but a new motion
defect at the fattened cluster's flank radii, with
fat frozen margins.** T\* for the fattened path
now stands in **(15.872, 19.84]**.

## Entry controls (stage 0; all reproduction, diff 0.0,
record-level, no charge)

EC-PATH, EC-QS11, EC-PROBES, EC-TARGET all pass.
EC-PATH: `p1092_path.json` carries 156 morph
writes, float-identical entry-by-entry to
`p1092_path_working.json`'s morph; min segment
width 0.050000000000000044. EC-QS11: the 11
completed audits (1092's 7 `fresh-stage3` + 1095's
4 `fresh-1095`) each verified field-by-field —
debt 0, reposed_ok, carries, bad {},
crash_dependent_bad [], Tier_M_nonvac equal to
1086's banked value at that β, diff 0.0; 1095's
verdict record reads Q3 with remainder naming
exactly {1.25}. EC-PROBES (the T = 19.84 carry
control, at record level per registration
section 2): `p1092_probes.json` — T = 19.84 and
T = 24.8 both carry, debt_post_mp_total 0, all 7
slices 0 in both debt forms, kills []. EC-TARGET:
1086's banked β = 1.25 record reads debt 0,
reposed_ok, Tier_M_nonvac 3.1667827864270554e-14.

## Stage 0 — the β = 1.25 audit

Fresh `audit_instant_true992` on the banked
fattened path, unmodified; guard (2 / 900 / 150)
consulted before the audit and satisfied:

| β | debt | Tier_M_nonvac | 1086 banked | match | reposed_ok |
|---|---|---|---|---|---|
| 1.25 | 0 | 3.1667827864270554e-14 | 3.1667827864270554e-14 | exact | true |

bad {}, crash_dependent_bad [], carries true.
**The QS record is COMPLETE: 12 of 12 fresh audits
on the dirty set, all clean, Tier_M_nonvac
identical to 1086's banked values at every point —
zero neighbour breaks at every point audited
across 1092, 1095 and this phase.** The completed
28-point record is assembled at
`p1097_qs_record_completed.json` (12 fresh + 16
inherited by spec-identity, holds true), and
**1092's verdict upgrades to F1 in full**, stated
on this phase's verdict face. The audit's actual
cost was 2 / 847 / 124 — the fresh-scratch screens
figure (847, not the warm-scratch 846) that
I-1095-1 measured; the registered guard figure
(900) absorbed it exactly as entry 2170's lesson
prescribed.

## The descent probe — T = 15.872

Full Tier D schedule read (7 slices) on the
fattened path, mp adjudication of every f64-bad
event, attributions on every kill. **Post-mp debt
32** (f64 debt also 32 — every bad event confirmed
at mp: typeI_mp true throughout, mm < 0; no kill
is a Type-I break, im_over_scale 0 at every kill).
Per-slice post-mp debt: u = 0.3 → 13, u = 0.5 →
19, all other slices (0, 0.2113, 0.6, 0.7887,
1.0) → 0. The three kill clusters:

- **Cluster A — u = 0.3 (β = 1.04077),
  r = 24.2906185899, 13 kills** (dirs 0, 2, 3, 5,
  8, 10, 11, 13, 16, 18, 21, 23, 24): td_mm
  −0.000497…−0.059090; frozen qs_mm
  +0.171236…+0.205601; motion defect
  (qs_mm − td_mm) 0.172…0.257.
- **Cluster B — u = 0.5 (β = 1.125),
  r = 24.3906185899 and r = 24.400973929, 14
  kills** (7 at each radius, dirs 0, 2, 11, 15,
  19, 23, 24 at both): td_mm
  −0.000194…−0.030068; frozen qs_mm
  +0.078489…+0.111874; motion defect ≈ 0.10–0.11.
- **Cluster C — u = 0.5 (β = 1.125),
  r = 2.5906185899, 5 kills** (dirs 4, 7, 14, 20,
  22): td_mm −1.28e-15…−6.14e-15; frozen qs_mm
  +3.60e-14…+4.32e-14 — a dust-scale hairline at
  the anchor radius (the radius the tier-D ladder
  rule adds explicitly).

Every kill is TD-only (qs_bad false, qs_typeI
true at every attribution). **Zero of the 32
kills sits at an attaining triple** (dir 17 at
radii 24.1156185899…24.1656185899).

## Anatomy (measured, on the face)

1. **The DEV address is NOT renewed.** The
   fattening holds at its own address at the
   faster schedule: no kill at dir 17 or the
   attaining radii on any slice, and the u = 0.6
   slice — the old setter's second slice — reads
   completely clean. The frozen floor there
   (~1.45) dwarfs the DEV defect grown by the
   β̇ ratio 19.84/15.872 = 1.25 (β̇-linear
   estimate ~8.6e-04). 1092's cure is durable at
   its address; the descent's wall moved.
2. **The new setter's frozen floors are FAT.**
   Clusters A and B break with frozen margins
   +0.079…+0.206 — unlike every previous setter
   in this line (the BDR cluster's ~1.2e-02 band,
   the DEV cluster's ~3.7e-06), the frozen floor
   is not the binding quantity at the new
   addresses; the motion defect itself is
   0.10–0.26 there. A fattening-shaped cure
   (raise the frozen floor) is therefore not
   obviously the right genus here, which is why
   the successor is an anatomy, not a renewal.
3. **Cluster A cannot be the fattening batch,
   and is not β̇-linear.** At β = 1.04077 the
   batch (segment [1.075, 1.125]) is entirely
   off — its writes contribute nothing there.
   And the two-rung scaling excludes a purely
   β̇-linear defect at cluster A: the points were
   clean at T = 19.84 (defect ≤ qs_mm per
   direction), but at dir 18 the T = 15.872
   defect is 0.187788 + 0.059090 = 0.246878 >
   1.25 × 0.187788 = 0.234735. Solving
   defect(T) = a·(19.84/T) + b·(19.84/T)² against
   the two rungs forces a β̈-carried component
   b ≥ 0.039 at that direction. That is a
   write-jet (BDD/VJ-class) signature — the path's
   own writes carry β-jets at r = 24.2906185899,
   where at the old attaining radii JB ≡ 0. The
   channel split itself is the successor's
   deciding read, not prejudged here.
4. **Cluster B is not the batch's direct jet
   contribution either.** At β = 1.125 the batch
   is fully on with turn-on slope and curvature
   exactly 0 by placement (the smootherstep end),
   so its β-jets vanish at cluster B's instant;
   the defect at its flank radii (0.125–0.285
   above the attaining cluster) rides on other
   writes' jets there. The contributing-write
   census at 24.29 / 24.39 / 24.40 is part of the
   anatomy's charge.
5. **Cluster C is a separate, dust-scale
   phenomenon on its face** — kills under the
   registered deciding statistic (post-mp
   mm < 0) at |td_mm| ≤ 6.1e-15, five orders
   below EPS in absolute size, at the anchor
   radius whose frozen margin is itself the
   Tier M floor scale (~4e-14). Whether it shares
   the flank mechanism or is its own effect is
   the anatomy's to decide; it is recorded as
   kills, as the statistic registers them.

## The renewal (registration section 5): not attempted

The section-5 renewal presupposed the setter
following in DEV form. It did not — and the
registered arithmetic independently forecloses
it in this phase: after the probe, 3 audits
remain, which a renewal round (1) plus even one
dirty point's re-verification (2) exactly
exhaust, against a measured dirty-set precedent
of 12. No amendment was filed; no renewal spend
occurred. The successor is priced below and on
the verdict face.

## What is priced next (successors)

1. **The channel anatomy at the new attaining
   points** (the successor): 1090's form
   re-posed to the T = 15.872 kill statistic at
   clusters A and B (the 27 flank kills; cluster
   C's 5 hairline kills carried as a named
   sub-question) — the five-channel decomposition
   (VJ / BDD / BDV / BDR / DEV) with the
   contributing-write census at r = 24.2906185899,
   24.3906185899, 24.400973929. Stage-0 kill-test:
   caps class **21 audits / 1,000 screens / 50
   refined** (1090's charge; its measured actual
   was 14 / 932 / 8). The cure differs by channel:
   a write-jet carrier is re-placement-shaped
   (1086's genus); a DEV carrier is
   fattening-shaped (1092's genus).
2. **The fattening renewal**, priced behind the
   anatomy's outcome, at the named address in
   1092's form at its own registration: controls
   + lift model ~14 / 876 / 8; one arm-B round
   ~1 / 1,065 / 4 measured (guard 1 / 5,600 /
   60); probes 14 / 712 / 16; QS re-verification
   2 / 900 / 150 per measured dirty point (1092's
   round dirtied 12).
3. **The continued descent** resumes behind the
   cure: the T = 15.872 rung re-probed at the
   per-rung price (7 / 350 / ≤ 8 + attributions),
   then T = 12.6976 (×0.8).

## Incidents (on the face)

- **I-1097-1 (own code, no deciding read
  affected):** the verdict-assembly script
  carried a malformed f-string in its
  (not-taken) QS-bad branch — a closing-quote
  typo — and failed with a SyntaxError at its
  first run, before writing any output. Fixed
  (one character) and re-run. The assembly is
  pure record work from banked records; no
  deciding read was repeated, lost, or altered,
  and the deciding instruments were never
  touched.
- No other incidents. No entry control failed;
  the spend guard was never approached (final
  cumulative 9 / 1,229 / 156 against caps
  12 / 5,000 / 800); no read was repeated or
  lost.

## Standing, stated plainly

The fattened path's QS record is now complete —
12 of 12 fresh audits on the dirty set, zero
neighbour breaks — and **1092 stands upgraded to
F1 in full**: the fattening landed and T = 19.84
carries outright, record complete. The descent
below that rung meets a new setter: not the DEV
device channel (cured at its address, durably),
but a write-jet-shaped motion defect at the
cluster's flank radii, breaking fat frozen
margins at T = 15.872, plus a dust-scale hairline
at the anchor radius. T\* ∈ (15.872, 19.84]. The
channel anatomy at the new addresses is priced
and is the successor. This remains a steady-pose
audit record on the descent ladder — not an
FTL-legality claim; Gate-70 does not sit.
