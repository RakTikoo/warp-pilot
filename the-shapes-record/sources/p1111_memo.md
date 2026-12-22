# Phase 1111 — Memo: THE v1.61.0 DISPATCH, EXECUTION

Executed under phase 1110's registration plus ledger entry
2185: Rakshit's plain-words go-ahead for route (a)
(2026-12-18 ~06:42 PT, "Do a. On your own") — git operations
inside ~/workspace/publishing-desk/warp-rel/ authorised
despite incident I-1110-1; execution delegated, no further
permission sought. The bundle and notes were not edited and
their contents were not re-verified (153/153 at 1110 stands);
the dispatch's own read-backs below are the verification.

## The dispatch, step by step (all times UTC, 2026-12-18)

1. **Bundle commit.** Desk clone confirmed clean and exactly
   at origin/main (6ffd602, the v1.60.0 README commit); no
   v1.61.0 tag existed. Bundle copied into
   `corrections-and-landings/` (154 files staged, all
   additions), committed in v1.60.0 form:
   **47c958185696c08d1d9c0367c5a001d075441eb8** —
   "Bundle: corrections-and-landings (ledger entries
   1994-2181, release v1.61.0)". Pushed; `git ls-remote`
   read-back: origin/main = 47c9581.
   Incident I-1111-1 (below) interrupted the first commit
   attempt before anything was written.
2. **GitHub release.** `gh release create v1.61.0` on target
   47c9581, title "v1.61.0 — The Corrections and the Landings
   (ledger entries 1994–2181)", notes from the approved draft
   file verbatim. Returned:
   https://github.com/RakTikoo/warp-pilot/releases/tag/v1.61.0
   (published 2026-12-18T14:44:44Z, not draft, not
   prerelease).
3. **Zenodo.** The GitHub–Zenodo integration archived the
   release automatically; the concept record already
   resolved to the new version at first check (~8 minutes),
   so the registered delete-and-re-create contingency was
   NOT needed. New version record 25387653, created
   2026-12-18T14:44:54Z, version v1.61.0, conceptdoi
   10.5281/zenodo.24425078.
   **Version DOI: 10.5281/zenodo.25387653.**
4. **README bullet.** The prepared bullet from the bundle's
   README_WHATSNEW.md (placeholders filled with the version
   DOI) inserted as one line at the top of the README's
   "What's new here" list; commit
   **0b8f7a7f1345f003e969fec6852375ae83b60385** —
   "README: What's new bullet for v1.61.0 (corrections and
   landings, DOI 10.5281/zenodo.25387653)". Pushed;
   ls-remote read-back: origin/main = 0b8f7a7, tag v1.61.0
   still at 47c9581 (the tag does not move with the README
   commit, as in v1.60.0's order).
5. **Read-back verification** (detail in
   p1111_readbacks.md):
   - (i) Stored tree: fresh zipball of tag v1.61.0 from
     GitHub — 154 files under corrections-and-landings/;
     sha256 against MANIFEST.md's set, computed on the
     stored bytes as served: **153/153 OK, zero failures**.
   - (ii) Release: API read-back — tag, name, target,
     published stamp; body **byte-identical** to the
     approved draft (3,057 chars each). Live page fetch
     confirms the title and the full notes on the page.
   - (iii) Zenodo: the archived zip downloaded — size
     38,382,263 bytes and md5
     11be7459fd4436a159599a3ae7c422eb both match the record
     exactly; extracted tree: 154 files, sha256 against the
     manifest **153/153 OK, zero failures**. The concept
     DOI resolves to the new version.
   - Live README via API: the v1.61.0 bullet is present and
     the new DOI occurs exactly once.

## Incident I-1111-1 — git identity unset in the desk clone (repaired in form)

The first commit attempt failed: the clone carried no
user.name/user.email, and git refused ("unable to
auto-detect email address"). Nothing was written (HEAD
unchanged; the subsequent push reported "Everything
up-to-date" against the old head). The clone's own history
records the desk identity — every prior bundle and README
commit is authored "Publishing Desk <desk@localhost>" — so
that exact identity was set repo-locally and the commit
re-ran. No content was affected; the staged tree was
unchanged between attempts.

## Note on the Zenodo record page

The Zenodo HTML record page returned HTTP 403 to the text
fetcher (bot protection); it was not retried. The Zenodo
read-back stands on the API record plus the archive
verification (size, md5, and full sha256 of the contents),
which is the stronger evidence.

## State at close

- GitHub: release v1.61.0 live on commit 47c9581; repo main
  at 0b8f7a7 (README bullet).
- Zenodo: version DOI 10.5281/zenodo.25387653 live under
  concept DOI 10.5281/zenodo.24425078.
- Spend: 7/20 audits, 0/2,000 screens, 0/500 refined.
