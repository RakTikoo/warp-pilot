# Phase 1159 memo — THE POSE RE-POSE

**VERDICT: P1p POSITIVE (GRID strength).** The needle segment's
footprint bad-state count falls 217/300 -> **0/300** on the repaired
destination (Arm E morph, worst margin +1.0555846747063067e-07 at
1.045|24.2576185899), a >=90% fall. **P1 is blocked by acceptance**:
the cure is centre-only. QS guard not run. Final spend
{15 audits / 89,368 screens / 936 refined} vs caps
{60 / 120,000 / 8,000}; stage-0 spend {3 / 600 / 286} inside its
sub-cap {4 / 8,000 / 1,200}. No guard softened.

## Entry controls (all PASS, diff 0.0)
EC-OBJECT, EC-MEMBER (11/11 radii, flank +2.2366671446605732e-05),
EC-ROUTE (300/300, 217 bad, worst -338.5841685627062 at
1.045|24.2456185899).

## Stage 0 re-read
Standing segment on repaired destination: **190/300 bad**, worst
-338.58404141817374 at 1.045|24.2456185899. Destination repair alone
barely moves the segment; disease is the segment's own writes.
Stage 1 gated in.

## Stage 1 anatomy (Arms A-F, registration sections 9-15)
- A deletion: lambda=0 -> 60/300; survivors exactly 5 radii x 12
  betas (four left-edge + right edge), all-26-dirs non-Type-I.
- B1: deleting c_hi cures the right survivor (48/300); left
  survivors are base/member edge disease, not c_lo-carried.
- B2 DE (linear-im objective): no centre solved; im driven to
  ~1e-4..5e-3 but Type-I never flips — objective plateau.
- C LP/Jacobian: combined 37/300; LP steps mostly rejected on the
  same plateau.
- D two-segment corrections + log-im objective: 7/8 endpoint
  searches solved outright; combined 25/300 (intermediate-beta
  interpolation disease + one unsolved endpoint).
- E multi-knot (6 beta knots x 4 centres, all 24 solved):
  **combined footprint 0/300 GRID**. Acceptance then FAILED:
  near-knot offsets 204/384 bad (worst -103147.47178421766),
  support interiors 16/24 bad at mp (worst mp margin
  -61189.81554322067). The width-0.0002 correction writes cure
  their centres and destroy their own support interiors via flank
  jets — entry 2248's acceptance-set rule catching exactly its
  named disease. Flank watch clean at f64 and mp
  (+2.2366671446669317e-05); guard radii 0 new bad (candidate
  84/408 vs standing 312/408, all inherited left-edge).
- F single spanning correction (width searched, 9-radius
  objective): knot beta=1.0 only 3/9 radii solved — one spanning
  pert cannot carry four centres. Stopped during knot 1.045 to
  preserve caps for a successor; QS guard deliberately not run.

## Survivors and priced completion
Survivors are not footprint states but the acceptance sets:
offset/support-interior states around the four left centres.
Completion (successor phase, fresh caps): per-centre wider
correction writes (width 0.0015-0.003) with offset/support radii
inside the search objective from the start, multi-knot segments
retained. Price: search ~52k screens (8 centre-knots x ~6.5k),
footprint+acceptance ~2k screens / ~700 refined, QS guard
28 audits / 25.2k screens / 4.2k refined — inside a fresh
standard cap set. The Arm E morph is banked in p1159_path.json
as candidate-not-adopted; it must not be flown or quoted as a
carry beyond GRID footprint strength.

## Incidents
- I-1159-1: transient EDQUOT during B2 (charge did not append, no
  uncharged read); recurred in Arm E (one DE restarted, ~709
  screens re-spent) and Arm F era quota bursts. Disk 87% full;
  phase results dir ~39MB, over the section 2 minimal-footprint
  target (spend.jsonl alone 24.8MB at one line per screen).
- Repeated SIGTERM kills of background drivers (Arms E/F);
  drivers resume-safe, banked tranches never re-charged except
  the in-flight DE noted above.
- Inherited p752 RuntimeWarning (log of negative) in stderr
  throughout; no deciding read affected (EC diff-0.0 evidence).
- Arm B2 centres 24.2126185899/24.2606185899 and combined
  footprint superseded by Arms C-E, never resumed as registered.

Deliverables in phase1159/results/: registration (sections 1-15),
entry controls, stage-0 re-read, arm A-F records, guard record,
candidate path (not adopted), verdict, this memo, spend file.
Ledger not touched.
