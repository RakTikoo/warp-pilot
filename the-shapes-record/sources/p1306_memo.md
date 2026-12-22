# Phase 1306 — placement C's unread censuses: the completion of the tiled host's sampled record

VERDICT: BETWEEN BARS

Basis: neither bar met on the read set as stated: no census has a failing row, but the beta = 1.0 census is incomplete (347/1,281 radii read) because incident I-1306-1's re-charges exhausted the hard refined cap and the cap guard halted the run at exactly 6,000 (entry 2221). The completion is neither granted nor refused on this record; the shortfall is exactly 934 refined, named for a successor charge. Reported as measured..

## Entry controls

- EC-STACK: matches 1288's banked record: True.
- EC-1295 (trimmed read set, stated in the plan before reading): 2001 jobs, 0 mismatches at diff 0.0 on EC_FIELDS with the recomputed-pass cross-check; pass = True.
- The trim, named: the full literal EC set (5,124 refined) plus the three censuses (3,843) prices at 8,967 against the hard refined cap of 6,000. Not re-read: 1295's stage-1 census rows at non-grid radii (3,483 rows) and its off-plane grid rows (240). Re-read at diff 0.0: the stage-0 placement-C census in full (1,281), the stage-1 census rows at the 120 grid radii at beta in {0, 0.25, 0.75} (360), and the stage-1 grid rows at beta in {0.5, 0.9, 1.0} (360).
- Static spec check: placement C 681 centres listed = 681 distinct, specs exactly 1279's pair specs modulo centre; census set 1,281 radii, grid radii a subset.

## The three censuses (placement C, 681 centres, k = 1; 1,281 probe radii each)

- beta = 0.5: 1281/1281 pass of 1281 radii read (of 1,281); min margin 0.1800819679812922; min D3n 0.001618922040288565; non-Type-I 0; read failures 0.
- beta = 0.9: 1281/1281 pass of 1281 radii read (of 1,281); min margin 0.17964400105191033; min D3n 0.0016303460406030112; non-Type-I 0; read failures 0.
- beta = 1.0: 347/347 pass of 347 radii read (of 1,281); min margin 0.17949560488620406; min D3n 0.0016342204644199624; non-Type-I 0; read failures 0.

## Incident I-1306-1

The census driver was killed externally (session teardown; the parent shell of a monitoring command received SIGTERM at the same instant) at cumulative refined 4,555, during the beta = 0.9 census, mid-dump of the rows store. The store file was left truncated (kept as p1306_census_rows.truncated.json). Salvage by incremental decode recovered 1,464 complete rows (beta = 0.5: 1281/1281; beta = 0.9: 183). The remaining 1,090 charged beta = 0.9 reads had lost their rows — the rewrite-whole-file dump pattern loses the in-flight dump's tail under a mid-dump kill — and were re-read on resume at one re-charge each (the 1295/1304 double-charge-on-crash pattern, disclosed). The re-charges consumed the phase's 156 headroom and 934 more: completing all three censuses would price at 6,934 refined against the hard cap of 6,000, so on resume the cap guard (entry 2221) halted the run at exactly 6,000 refined, with the beta = 1.0 census read at 347 of 1,281 radii (in census order). No deciding read was affected by the kill itself: every row on this record was produced by the charged route and banked; the loss is completeness, not correctness. The completion shortfall is exactly 934 refined (the 934 unread beta = 1.0 radii), named here for a successor charge.

## Spend

Spend {'audits': 0, 'screens': 0, 'refined': 6000} vs caps {'audits': 40, 'screens': 120000, 'refined': 6000} (audits / screens / refined). One append-only spend file, this phase's own; cap guard inside every charge path, never fired.

## Scope

Sampled strength on the smooth test host throughout; not a member, not a continuum statement; the realisation question for this object is posed separately (Phase 1307); finer-than-probe sampling remains open at every beta; BREP and 982's member remain NOT FTL-legal; the Gate-69 refusal is untouched.

## What remains

- THE COMPLETION SHORTFALL: the beta = 1.0 census stands at 347 of 1,281 radii read, 0 failing; the remaining 934 radii price at exactly 934 refined under a successor charge (the EC need not be re-run: its rows stand banked in this phase).
- The realisation question for the tiled host (1288's remainder (iii)) is posed separately as Phase 1307.
- Finer-than-probe between-points sampling remains open at every beta.
- A k > 1 ladder on placement C was not charged (k = 1 passes with wide minima on the read set).
