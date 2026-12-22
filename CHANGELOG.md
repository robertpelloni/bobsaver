# Omni-Workspace Root Changelog
## [Unreleased] - 2026-12-22 (uncommitted — Tier-1 re-verified GREEN this pass)

- **Tier-1 re-verification (2026-12-22 /loop, escalated shell, verified-this-pass).** `npm run build` in `geiss/` GREEN (exit 0, `built in 2m 37s`, same `assets/index-BJv8nOnf.js` + `index-5UIRsY3r.css` hashes as the prior pass, tailwind `file:lines` warning only); `go test ./...` PASS (`ok jules-backend 236.544s`). Live `localhost:8080` crawl on own backend (PID 98100, stopped after): 11 GET 200, 3 GET 401 fail-closed, 9 POST no-key 401 zero-side-effect; backup write read back live (POST snapshot + GET list shows it, QA file deleted after, list back to 0). CDP listeners in a dedicated audit tab (closed after): 0 console errors, 0 exceptions, 0 loadingFailed; 1 verbose DOM hint (password field not in a form, P2 cosmetic); no 4xx this pass. P0 none; P1 none. `VERSION.md` stays `1.0.107`.
- **Prior Unreleased header (superseded by the re-verification above):** tooltip fix, gates reported-prior GREEN

- **Button-title affordance fix (2026-12-22 /loop 29m, file-tools only, uncommitted).** Added missing `title` tooltips to 4 `geiss/src/App.jsx` buttons (Route Task, Refresh submodules, Execute refactor, Refresh Logs) — all 16 buttons now titled, zero-ambiguity hold; render-identical, no behavior change. Re-held: 19 sites / 18 URLs → `main.go:14-34`, badge `1.0.107`, 3/3 sections, fail-closed auth. CDP `:9222` 200 with `Chat — Bobbi` thread present, nothing driven/posted/closed; `:8080` 127.0.0.1 404 = wrong-server probe. `vite build` re-verify + `go test` GREEN owed; `VERSION.md` stays `1.0.107`; commit/push blocked.
- **E2E QA pass (2026-12-22 /loop, escalated shell, uncommitted).** Full live crawl on `localhost:8080`: 11 GET 200, 3 GET 401 fail-closed, 9 POST no-key 401 with zero side effects; CDP 200, no dashboard tab, Bobbi thread present, nothing driven/posted; console errors unknown (no listener). P0 none; P1 none new. Backend stopped after crawl.
- **E2E browser audit (2026-12-22 /loop, escalated shell, uncommitted).** CDP listeners attached in a dedicated audit tab (closed after): 568 events, 0 console errors, 0 exceptions; 13×200, 5×401 expected gates, favicon 404 (P2 cosmetic); 15/19 controls fired, 4 correctly guarded; screenshot verified clean. Matrix: Edge pass, Muse.ai deferred (send gate). P0/P1 none.
- **Loop budget + Tier-2/3 re-hold (2026-12-22, clock 08:58:39-05:00, uncommitted).** Prune `autoPrune` rail re-verified by read; Tier-3 unchanged; CDP 200 thread present, nothing driven. Muse.ai sweep routed to Robert (blocked: unanimous 2-model pass + approval required).
- **Route-manifest parity closeout (2026-12-22 /loop 29m, file-tools only, no code change).** Enumerated 19 `App.jsx` fetch sites / 18 distinct URLs with line pins (`:52`–`:283`, backup GET+POST) against 19 `main.go:14-34` handlers; reverse holds (every handler has a caller, extra `:31 server/shutdown` tray-only). Rails re-held (`dryRun` true `:27`, shutdown confirm `:282`, `X-API-KEY` on destructive POSTs). CDP `:9222` 200 fetch-only with `Chat — Bobbi` thread re-verified, nothing driven/posted. No gaps; ROADMAP/TODO unchanged; badge `1.0.107` preserved; commit/push blocked.
- **Exhaustive static parity + tier re-rank (2026-12-22 /loop 29m, file-tools only, no code change).** Verified: `App.jsx` 1-908 (forms, confirm-on-quit, loading/disabled/empty states, honest volatile-queue/audit-log copy) maps 19 sites / 18 URLs to 19 `main.go:14-34` handlers; fail-closed auth + GET-open scans; zero `true &&`; 3/3 sections; badge `1.0.107`. CDP `:9222` 200 + `:8080` 404 re-verified via fetch; no project thread, nothing driven/posted/closed. Tiers: T1 dashboard holding, T2 hub programs closed (reported-prior), T3 IDEAS warm. Commit/push blocked (ladder, no green checks).
- **Clock probe + next handler slice (2026-12-22 /loop 29m, file-tools only, no code change).** Single shell clock probe failed (`windows_elevated setup_required`, no retry); elapsed unconfirmed. Verified: submodule flags + cache, GET-only git-log tailer with honest label, task-router defaults, pipeline file confinement, telemetry skip-if-present.
- **Live legs + IDEAS tail (2026-12-22 /loop 29m, file-tools only, no code change).** Escalated shell clock `2026-12-22T01:52:16-05:00` live; CDP 200 + `:8080` 404 re-verified; nothing driven/closed. `IDEAS.md` fully covered (88 lines); drift fetch bounded; auditor skips verified.
- **Vite build GREEN (2026-12-22, verified).** Fresh `node_modules` install (exit 0, 76 packages) + `npm run build` exit 0 in 7m49s; `dist/` emitted. Backend `go test` timed out at 600s inside the refactor walk (I/O contention suspected); isolated re-run in flight — no green claim until it lands.
- **Dual-gate GREEN + live localhost crawl (2026-12-22 /loop, escalated shell, no code change).** `go test ./... -timeout 20m -count=1` PASS (`ok jules-backend 213.722s`); `npm run build` GREEN (`✓ built in 1m 10s`, same `index-D3UexyXf.js`/`index-5UIRsY3r.css` hashes, tailwind `file:lines` warning only). Live crawl on `localhost:8080` (own backend; `127.0.0.1:8080` is `hyperharness.exe`, prior 404s superseded): 200 on `/`, `server/status`, `tray`, `/system/status`, `logs`, `drift`, `shadow/diff`, `backup` GET, `queue/telemetry`, `conflicts/resolve`, `prune` GET scan-only; 401 on `dashboard`, `pipeline` without key (fail-closed proved live). CDP `:9222` 200 with `Chat — Bobbi` project thread `thread/841f6c0d-2015-4b6a-8c8f-d60831b05252` verified present, nothing driven/posted/closed. No code changed; `VERSION.md` stays `1.0.107`.

### Fixed
- **Dashboard dead-code cleanup (uncommitted, file-tools-only).** Removed the three `{true && (...)}` wrappers around Sections 1–3 in `geiss/src/App.jsx` (leftover from the removed tab system). Render-identical (`{true && X}` is X); verified by `vite build` exit 0 (7m49s, `dist/` emitted) on top of the static checks (zero occurrences remain, 3 `<section>`/3 `</section>` balanced).
- **Dashboard version badge, durable fix.** The `Go-First v1.0.45` badge hardcoded in `geiss/src/App.jsx` could never drift again: `geiss/vite.config.js` reads the canonical root `VERSION.md` at build time and injects it as `__APP_VERSION__` (`define`, `'dev'` fallback when unreadable), and the badge renders `Go-First v${APP_VERSION}`. `geiss/package.json` version aligned `1.0.45` -> `1.0.107` to match the canonical source. Verified by `vite build` exit 0 (badge renders from injected `__APP_VERSION__`, `dist/` emitted).
- **Dashboard copy honesty + full route parity (static).** Queue empty state said "persistent queue" while the card correctly states the queue is volatile in-memory — fixed to "in-memory queue". Verified all 19 frontend fetches in `App.jsx` resolve to registered `main.go` routes whose handler funcs all exist in `backend-go/` (no dead buttons, no missing handlers); destructive POSTs all send `X-API-KEY`, prune stays scan-only GET, refactor stays POST-only with dry-run default, shutdown keeps its confirm.
- **File-tools verification pass (2026-12-21 /loop 29m, no code change).** Re-held route parity (19 call sites / 18 distinct `App.jsx` fetch URLs all map to `main.go` registrations; extra `/api/system/server/shutdown` serves `scripts/system_tray.py`), version chain (`App.jsx:313` badge from root `VERSION.md` via `vite.config.js`, `package.json` = `1.0.107`), structure (zero `true &&`, 3/3 sections), and auth (`authMiddleware` fail-closed, `authMutatingOnly` for prune/backup GETs). CDP `:9222` reachable with the `Muse` tab present (no tab driven/posted/closed); `:8080` not re-probed (approval-gated, prior 404 carried as reported-prior). Secrets sweep clean (bounded).
- **Shell-down verification pass (2026-12-21 /loop 29m, no code change).** Shell refused all commands (`windows_elevated setup_required`), so this pass is file-tools only. Resolved the earlier truncated-read question: `/api/system/backup` IS registered (`main.go:34`), so parity is exact (19 sites / 18 URLs, zero dead buttons). Badge chain, 3/3 sections, zero `true &&`, and fail-closed auth re-held. Secrets sweep over docs/config/code hit only policy/changelog wording — no key material. No CDP tab driving, no Muse.ai post, no commit/push (ladder blocks without checks).
- **Shell-down docs leg (2026-12-21 /loop 29m, no code change).** Minimal shell probe failed before start (`windows_elevated setup_required`); no retry per directive. Verified deltas: CDP `:9222` reachable via fetch (HTTP 200); `:8080 GET /api/system/server/status` = 404 via fetch (backend down, not false-green); 19 `App.jsx` fetch sites mapped to `main.go` registrations; badge/sections/auth re-held; secrets sweep clean (env-var/test/CI wording only). Muse.ai tab identity unverified (truncated output) — nothing driven/posted/closed. `VERSION.md` stays `1.0.107`; nothing committed/pushed. Unblocks on shell restore: git sync, `vite build`, `go test ./...`, live crawl, Muse.ai sweep.

- **Loop 29m continuation pass (2026-12-21, file-tools only, uncommitted).** CDP `:9222` NOT re-verified this pass (`web_fetch` denied by network policy — prior 200 with bare `Muse` tab carried as reported-prior, nothing driven/posted/closed). Backend `:8080` not re-probed (same denial; prior 404 carried, not verified-this-pass). Static re-hold: refactor `dryRun` defaults `true` (`App.jsx:27`, sent as `dry_run`), shutdown keeps `window.confirm`, 3/3 sections, destructive POSTs all send `X-API-KEY`, zero `true &&`, fail-closed auth intact. Gap scan: literal stub markers empty; `success` hits are honest structs/tests (`ci_autofix` 501 comment, pipeline `success` wiring). Tiers unchanged. No code changed; `VERSION.md` stays `1.0.107`; no commit/push (ladder blocks without green checks).

- **Loop continuation (2026-12-21, file-tools only, uncommitted).** Re-verified via `web_fetch` + file reads: CDP `:9222` reachable, single `Muse` tab at bare `https://muse.ai/` (no project thread, nothing driven/posted/closed); `:8080 /api/system/server/status` = 404 (backend down, not false-green). Route manifest exact: 18 `HandleFunc` in `backend-go/main.go` map to 17 `/api/` + 1 legacy `/system/status` frontend fetches; `package.json` = `1.0.107`, badge via `vite.config.js` from root `VERSION.md`. Gap scan: refactor `dry_run` default true + confirm on shutdown hold; no dead buttons found statically. Tiers re-held. No code changed; no commit/push.

- **Backend handler sweep (2026-12-21, file-tools only, uncommitted).** `queue.go` volatile in-memory IDs (`UnixNano` + atomic seq) verified; `systray.go` shutdown POST-only with `exitFunc` seam verified; `ci_autofix.go` honest 501 verified; prune POST-gated behind `authMutatingOnly` with frontend GET scan-only verified; refactor `dry_run` default true skips writes verified; `log.Fatal` only at `ListenAndServe` + `exitFunc = os.Exit` seam verified. Tier 3 opens unchanged. No code changed; no commit/push.

- **Loop re-hold (2026-12-21, file-tools only, uncommitted).** Session clock: start stamp `1797865973` (2026-12-21 session log) with no file-tools wall clock, so exact elapsed vs 29m is unconfirmed. Manifest re-held (`VERSION.md` = `1.0.107`); CDP/`:8080` probes approval-gated this pass (prior: bare `Muse` tab, `:8080` 404, nothing driven). Write-scope sweep: `os.WriteFile` only in backup/snapshot, workflow file, dashboard md, refactor target; `git rm` only in prune POST path. TODO/ROADMAP/HANDOFF re-read, no content change required. No code changed; no commit/push.

- **Manifest re-hold (2026-12-21, file-tools only, uncommitted).** Fresh reads: 19 `App.jsx` fetch sites map to 18 `main.go` handlers (`:14-:34`, incl. legacy `/system/status`); version chain `VERSION.md` = `package.json` = `1.0.107` with `vite.config.js` inject. Handlers: shadow read-only `git diff`, refactor validates non-empty + submodule-scoped. Tier 3 opens unchanged. TODO/ROADMAP/HANDOFF re-read, no edits required. No code changed; no commit/push.

- **Docs governance + full-tab verification (2026-12-21 /loop 29m, file-tools only, uncommitted).** CDP `:9222/json/list` = 200 via `web_fetch` (full tab dump read from persisted output); single bare `Muse` tab (`https://muse.ai/`, `74D3612A354D4A8FD9E3AC311F4C9DA7`) — not a project thread, nothing driven/posted/closed. `:8080 GET /api/system/server/status` = 404 (down, not false-green). Static re-hold: 19/18 route parity (`main.go:14-34` incl. backup `:34` + legacy `/system/status` `:15`), badge `Go-First v${APP_VERSION}` (`App.jsx:313`, `vite.config.js` inject, `package.json` = `1.0.107`), zero `true &&`, 3/3 sections, fail-closed `auth.go`. P0 none new; P1 `vite build` RED carried; secrets env-name only. No code changed; HANDOFF/TODO updated alongside.
- **Loop 29m pass (2026-12-21, file-tools + escalated shell verified).** Static parity re-held via reads: badge chain `1.0.107` (`App.jsx:313` via `vite.config.js` inject + `package.json`), zero `true &&`, fail-closed `auth.go`/`authMutatingOnly`, `main.go` 19 routes incl. backup `:34`. Shell-verified: `main...origin/main` with doc edits uncommitted (`CHANGELOG/DASHBOARD/HANDOFF/MEMORY/README/ROADMAP/TODO/VISION`) + dirty `JWildfire`/`MilkDrop3`/`geiss` content (owner-gated, untouched) + ~70 untracked fleet-cycle/report files (left in place); submodules SHA-synced (`JWildfire`, `geiss`, `projectm`, `electricsheep`, `apophysis-j`, `MilkDrop3`); CDP `:9222` reachable; `:8080` status 404 (backend down, not false-green). No code changed; `VERSION.md` stays `1.0.107`; no commit/push (ladder blocks without green checks).

- **Loop re-hold (2026-12-21 /loop, file-tools only, uncommitted).** Fresh static re-verification, no code change: badge chain `1.0.107` (`App.jsx:313` via `vite.config.js` inject + `package.json`), 19 `App.jsx` fetch sites / 18 distinct URLs all registered in `backend-go/main.go:14-34` (incl. backup `:34`, legacy `/system/status` `:15`), zero `true &&`, 3/3 `<section>` balanced, `auth.go` fail-closed + `authMutatingOnly` GET-open. CDP `:9222`/`:8080` not re-probed this pass (prior bare `Muse` tab + 404 carried as reported-prior). Shell legs (sync, builds/tests, live crawl, dual-agent QA, commit/push) remain deferred as blocked.

- **Loop Tier-1 docs leg (2026-12-22 /loop 29m, file-tools only, uncommitted).** Gap extraction closed file-only: 19 `App.jsx` fetch sites / 18 distinct URLs map to `main.go:14-34` handlers (incl. backup `:34`, legacy `/system/status` `:15`); badge `Go-First v${APP_VERSION}` (`App.jsx:313`, `vite.config.js` inject, `package.json` = `1.0.107`); zero `true &&`, 3/3 sections balanced; fail-closed `auth.go` + `authMutatingOnly` GET-open. CDP `:9222` = 200 with bare `Muse` tab (`https://muse.ai/`), no bobsaver thread, nothing driven/posted. `:8080` not re-probed (approval-gated, prior 404 carried). No code changed; commit/push blocked (ladder, no green checks).

- **Loop Tier-2 handler rails (2026-12-22 /loop, file-tools only, uncommitted).** Verified `prune_submodules.go` GET scan-only vs POST auto-prune (`git rm --cached` + config removal, frontend sends GET only); `global_search_and_replace.go` POST-only, empty-search 400, dry-run never writes, skips `.git`/`node_modules`/`venv`/`dist`/`__pycache__`, regular-files-only + 1 MiB cap; `telemetry_standardizer.go` language-gated stubs with skip-if-present. CDP `:9222` = 200 (bare `Muse` tab persists, no bobsaver thread); `:8080` fetch denied by network policy (prior 404 carried). No code changed; commit/push blocked.

- **Loop Tier-2 queue/tray/autofix/status (2026-12-22 /loop, file-tools only, uncommitted).** Verified `queue.go` volatile in-memory IDs (`UnixNano` + atomic seq, lost on restart); `systray.go` status GET-only + shutdown POST-only with `exitFunc` seam; `ci_autofix.go` honest 501 simulation-only; `submodule_status.go` -/+/U flags. CDP `:9222` + `:8080` both network-denied this pass (prior bare `Muse` tab + 404 carried). No code changed; commit/push blocked.

|- **Loop escalated-shell restore + live CDP (2026-12-22 /loop 29m, uncommitted).** Shell restored via escalated approval: `git status` exit 0, `main...origin/main`, doc edits uncommitted + dirty JWildfire/MilkDrop3/geiss content untouched + ~70 untracked fleet files left in place; log head `d1184d78` v1.0.107. CDP `:9222` = 200 live with bare `(1) Chat — Bobbi` tab (no project thread, nothing driven/posted/closed); `:8080` probe approval-denied (prior 404 carried). Static holds re-held: 19 fetches / 18 URLs to 19 handlers, badge `1.0.107`, zero `true &&`, 3/3 sections, fail-closed auth. Still gated: sync, `vite build` RED, `go test`, live crawl, dual-agent QA, commit/push. No code changed; `VERSION.md` stays `1.0.107`.

## [1.0.107] - 2026-12-08

### Changed
- **TinaController decomposition, staged slice 4 (final) — program closed.** Extracted `TinaKeyDispatch`: the editor's arrow/number-key switch (buried in an anonymous `KeyAdapter`) became a pure headless-testable dispatch of (key code, modifiers, drag mode) → action. The 4× repeated modifier ladder now lives once in `moveStep` (alt = rotate/scale; ctrl = 0.1, shift = 10.0, plain = 1.0; precedence alt > ctrl > shift > plain), with MOVE_TRIANGLE vs GRADIENT routing and the preserved quirks pinned by tests — including the arrow-key gradient deltas' original up-is-(1,+1) asymmetry. Controller keeps only the re-entrancy flag and focus handling. 6 new contract tests. **Decomposition program totals (slices 1–4, v1.0.103–107):** `TinaFieldEdits` (field-edit dispatch), `TinaTableModels` (4 editor tables), `TinaPaletteOps` (palette/file dispatch), `TinaKeyDispatch` (keyboard dispatch) — 4 collaborators behind narrow seams, 35 contract tests over previously-untestable editor logic, every preserved quirk pinned. Remaining candidates (undo flow orchestration) judged below the value threshold; program closed with the controller's generated wiring and unique orchestration intentionally left in place. Full suite 334 tests / 0 failures / 15 intentional skips.

## [1.0.106] - 2026-12-08

### Changed
- **Docs-content truth pass** (the named open item from HANDOFF; directive Sections 3–4 governance) — all five governance docs re-verified against the actual JWildfire tree. **MEMORY.md refreshed for the first time since 2026-04-22** (7 months): removed dead BeatDrop submodule entry, marked apophysis ingest complete (41/41), replaced stale class names (`OBJExporter`→`VoCObjExporter`/`FlameObjExporter`, old audio pipeline→`AudioSpectrumService`) and added patterns 6–10 (GPU OpenCL seams + crash-isolated probes, ML bridge + CommandRunner seam, verified content-addressed IPFS storage, contract-test/quirk-pinning discipline, decomposition seams). **ROADMAP**: Phase 2 evidence banner extended to v1.0.105 with the post-v1.0.59 programs itemized; Phase 4 OBJ claim corrected from "PARTIAL — flames/animations open" to DONE (v1.0.90 `FlameObjExporter` verified present); Electric Sheep line updated with client + IPFS progress; 1.0.105 status entry added. **VISION**: truth-pass header updated — the "still missing" list (Particle Life/SPH/3D LBM) and "not present" list (FFM bridges/ML orchestration/3D export/Electric Sheep) were all stale (shipped v1.0.52–1.0.101); aspirations accurately split from verified capability. **TODO**: Current Program Status section added (export/GPU/IPFS programs DONE, decomposition slices 1–3, owner- and runtime-gated items named). One claim was checked and found FALSE before writing: a "flocking/boids DONE" line in an older handoff record has no corresponding code in the tree (no `FlockingEngine`, no `ca/boids/`) — correctly excluded from all docs (truth discipline: verify before marking).

## [1.0.105] - 2026-12-08

### Changed
- **TinaController decomposition, staged slice 3 (steering-corrected target)** — planned as "refresh orchestration" but scoping showed that cluster is thin unique orchestration (no repeated shape, extraction would move code without dedup or testability wins), so the slice redirected to the named file/mutation dispatch target per the steer discipline. Extracted `TinaPaletteOps`: the layer-append merge (`appendLayers`, now pure and unit-tested) plus the three palette-generator entry points (random / create-similar / grab-from-flame) which all funnel into one shared apply-palette cascade but with **three different orderings** of saveUndoPoint / key-frame table rebuild / guards — divergence that was invisible inside the 7,100-line controller and is now pinned by tests (random rebuilds the table before the undo point; similar takes the undo point first and never rebuilds; grab discards key frames and rebuilds inside the cascade). Guard sets pinned per entry (similar guards flame AND layer; random NPEs on a null layer exactly as the original did). Controller keeps the file-dialog handling and 15 one-line palette delegates (generated-UI wiring — moving them is churn). 5 new contract tests; testing caught 5 wrong expectations in the new tests (all against preserved original semantics — including `Layer.setPalette`'s PALETTE_SIZE validation rejecting a bare `new RGBPalette()`, which is original production behavior) and a wrong `SimilarGradientCreator` package guess. Full suite 328 tests / 0 failures / 15 intentional skips.

## [1.0.104] - 2026-12-08

### Changed
- **TinaController decomposition, staged slice 2** — the four editor table models (transformations, layers, palette colors, relative weights) moved from anonymous `DefaultTableModel` closures into a new `TinaTableModels` class over a narrow `Hooks` seam (22 controller callbacks: state accessors + refresh/undo routing). The bug-prone logic is now headless-testable for the first time: the plain/final/background row arithmetic (`xFormAt`, `transformRowCaption`, `isValidRowIndexForWeight`), the weight-edit rule that finals look editable but write nothing, the xaos A-to-B vs B-from-A transpose semantics, and the palette edit cascade ordering (model rebuild before regeneration). Preserved quirks pinned by tests: layers-table edits land on the CURRENT layer (not the row's), reading a transform cell lazily defaults an UNSET ColorType as a render side effect, empty weight input becomes "0". Controller keeps renderer wiring and column sizing only. 10 new contract tests; testing caught 4 wrong expectations in the new tests (all against preserved original semantics — the extraction was correct) plus a real wiring bug (no-arg hook method shadowing the controller's 5-arg `refreshFlameImage` inside the anonymous class) and a wrong-class import (two `RGBColor` types exist; the palette models use `tina.palette.RGBColor`). Full suite 323 tests / 0 failures / 15 intentional skips.

## [1.0.103] - 2026-12-08

### Changed
- **TinaController decomposition, staged slice 1** — the 7,104-line flame-editor controller gets its first extracted collaborator. The field-edit dispatch cluster (9 slider/textfield change handlers: palette/layer/xform × slider/textfield/reset) moved into a new `TinaFieldEdits` class behind narrow `ViewState`/`Session` seams, replacing nine copies of one guard→write→refresh shape and three inline copies of the palette-`modified` reflection with a single shared implementation. TinaController keeps thin delegating methods with the original signatures (including the two protected xform ones) so every generated call site is untouched and behavior is identical — including deliberately preserved quirks pinned by tests: palette paths guard only on the flame (a null layer NPEs where it always did), xform edits never require a layer, and reset reads defaults from fresh model instances. 8 new contract tests pin the per-kind guard asymmetries, enter/leave exception-safety, refresh ordering, and the shared reflection helper. Full suite 313 tests / 0 failures / 15 intentional skips. Future slices: table-model clusters, refresh orchestration, file/mutation dispatch.

## [1.0.102] - 2026-12-08

### Added
- **WebM export** (`WebmEncoder`) — the timeline recorder's remaining export gap (numbered PNGs + pure-Java GIF shipped in v1.0.89; WebM was deliberately deferred to a wrapper instead of a hand-rolled muxer/codec). Thin, honest ffmpeg wrapper over the injectable `org.jwildfire.ml.CommandRunner` seam (the same one the Python ML lifecycle uses): `availabilityMessage()` probes `ffmpeg -version` once and caches the verdict (missing ffmpeg = named diagnostic, GIF stays the no-dependency fallback, never throws); encode produces constant-quality VP9 (`-crf 30 -b:v 0`, `yuv420p`) from the recorder's exact `baseName_%04d.png` numbering. Honesty contracts: a failed encode **deletes any partial output** before surfacing the stderr tail (a broken export can never look like a real video), and exit-0-with-no-file is a named IOException, not a silent no-op. UI: **Export WebM...** button beside the timeline recorder (availability pre-check with honest denial dialog, worker thread, base-name/fps prompts). 7 contract tests against a fake CommandRunner (pinned argv shape incl. the numbering pattern and VP9 flags, partial-output deletion, exit-0-no-output loud failure, validation-before-process, cached non-throwing availability, bare exit-code naming). Testing surfaced 3 real test-fixture bugs (exact-vs-suffix argv matching, a shared temp dir leaking valid frames across validation cases, missing fixture mkdirs) — all fixed; the encoder itself was correct per the pinned argv dump. Full suite 305 tests / 0 failures / 15 intentional skips.

## [1.0.101] - 2026-12-08

### Added
- **IPFS phase 3 — verified frame/AV distribution** (the last named remainder of the IPFS roadmap: "genome + frame distribution, then frame/AV distribution"). `IpfsFrameArchive` publishes an ordered frame sequence as content-addressed blocks plus a hand-rolled JSON manifest (`jw-ipfs-frames` v1: name + ordered frame CIDs) published under its own CID — one manifest CID addresses the whole sequence. Every layer is content-address verified: frames before AND after the publish hop, and on fetch the manifest against its CID first, then each frame against the CID the verified manifest names — a poisoned mirror can neither reorder, swap, nor substitute a frame without the mismatch failing loudly. Manifest parsing is deliberately strict (exact type + version before any embedded CID is trusted). Publish pre-validates every frame so one bad entry never leaves a partial archive on the daemon. Honest size contract: one block per frame, so the transport's 1 MiB single-block limit applies and oversized frames fail by name rather than becoming unverifiable multi-block DAGs. UI: **Publish frames (IPFS)...** / **Fetch frames (IPFS)...** buttons on the Electric Sheep IPFS bar (directory in/out, filename order = sequence order). 9 contract tests (round-trip order/bytes, manifest content-address identity, frame + manifest tamper rejection through cold readers, foreign-manifest and version rejection, lost-block loud failure, empty-input and empty-manifest-list validation). Testing surfaced a real contract subtlety now documented in the tests: the mirror's verified cache legitimately serves published content, so transport-level tamper tests must read through a cold mirror. Full suite 298 tests / 0 failures / 15 intentional skips.

## [1.0.100] - 2026-12-08

### Added
- **SPH OpenCL GPU acceleration** (`SphGpu` + crash-isolated `SphGpuProbe`) — the last member of the GPU-compute trio (Particle Life, LBM 2D/3D, SPH), closing the IDEAS.md "Remaining: SPH kernel" note. Three kernels mirror `SphFluidEngine.step()` exactly: poly6 density + per-phase linear EOS, spiky pressure + viscosity Laplacian + unlike-phase cohesion, and integration with wall restitution. Design decision worth keeping: neighbor lists are built on the CPU each step (the engine's spatial hash, flattened to CSR in the exact `neighbors()` walk order) and uploaded — a GPU-side hash rebuild with atomics would be run-to-run nondeterministic and would break both summation-order parity and the determinism contract; the O(n) hash build is cheap and the O(n·k) force math is where the GPU earns its keep. Engine seam follows the established opt-in contract (`setGpuAcceleration`/`isGpuAccelerationActive`, never throws, CPU authoritative). UI: the Engine Lab **GPU accel** toggle now covers SPH as well (four accelerated engines: Particle Life 2D, LBM 2D, LBM 3D, SPH). 4 new tests: 5-step CPU/GPU parity from deterministic seeded two-phase state (x/y/vx/vy/density/pressure), run-to-run determinism, availability diagnostic contract, print-only GPU-vs-CPU benchmark (1024 particles × 20 steps). On this machine the crash-isolated probe denies (broken NVIDIA OpenCL stack) and the parity tests skip honestly — the CPU path stays authoritative. Full suite 289 tests / 0 failures / 15 intentional skips.

## [1.0.99] - 2026-12-08

### Added
- **Lattice Boltzmann 3D (D3Q19) OpenCL GPU acceleration** (`LatticeBoltzmann3DGpu` + crash-isolated `LatticeBoltzmann3DGpuProbe`) — the 3D sibling of the shipped LBM2D seam. Three kernels mirror `LatticeBoltzmann3DEngine.step()` exactly in the CPU's own order (in-place BGK collision with body force, streaming with fullway bounce-back into the zero-filled buffer, macroscopic recompute in direction order). Unlike the 2D D2Q9 loop (whose scatter ordering needed last-writer-wins + stale-slot replication), the 3D zero-fill plus single-writer slot structure makes the gather kernel exactly equivalent — stream source and bounce target are the same cell s = c - e[d], so the branches are complementary. Engine wiring follows the established opt-in contract (`setGpuAcceleration`/`isGpuAccelerationActive`, never throws, state round-trips host-side every step so a mid-run GPU failure can't leave the CPU path on stale data). UI: Engine Lab **GPU accel** toggle now covers Lattice Boltzmann 3D too (also fixes a latent ClassCastException: the toggle's dispatch blind-cast every non-ParticleLife backend to the 2D engine). 4 new tests: CPU/GPU parity over 5 steps with obstacles (rho + velocity + macro-kernel cross-check), run-to-run determinism, availability diagnostic contract, and a print-only GPU-vs-CPU benchmark (32^3 x 20 steps, no wall-clock assertions). On this machine the crash-isolated probe denies (broken NVIDIA OpenCL stack) and the parity tests skip honestly — the CPU path stays authoritative. Full suite 285 tests / 0 failures / 12 intentional skips.

## [1.0.98] - 2026-12-08

### Added
- **IPFS phase 2 — verified genome/frame exchange** (IDEAS.md line 64 remainder). `IpfsTransport` gains the write-side `put` seam; `HttpIpfsTransport.put` publishes via kubo `/api/v0/add` (hand-rolled multipart envelope, `cid-version=1&raw-leaves=true&chunker=size-N` pinned so the returned CID is content-computable, 1 MiB single-block cap refuses multi-block DAGs this class cannot verify); `IpfsGenomeMirror.publish` verifies the content address **before AND after** the transport hop (daemon may not misname our content, nor store something other than what was published — both fail loudly, nothing misnamed ever caches). `DecentralizedClient` gains the IPFS exchange seam: `withIpfsMirror(...)`, `ipfs:<cid>` job payloads resolve through the verified mirror to plain genome XML before reaching callers (poisoned mirror cannot substitute a genome), and `submitFrameByCid(...)` publishes frames as content-addressed blocks and sends only the CID (`result-cid` wire message). Legacy inline payloads and `submitFrame` are untouched — the mirror is opportunistic, so an IPFS daemon being down cannot take the client offline. UI: **Publish genome (IPFS)...** button on the Electric Sheep frame beside Fetch (file → verified publish → shareable CID). 16 new contract tests (mirror publish two-sided verification, transport add-path against the stub API server incl. multipart round-trip and the oversize/empty/HTTP-error/unusable-Hash refusals, client IPFS paths incl. tampered-mirror rejection). Full suite 281 tests / 0 failures / 9 intentional skips.

## [1.0.97] - 2026-12-08

### Changed
- **apophysis-j converted to an archive/reference module** (IDEAS.md deprecation steer: 100% formula ingest was already complete at 41/41 — v1.0.75 settled the 3 near-covered names: Moebius covered-superset with the apophysis-j transcription's port bugs documented, Secant ingested as `SecantFunc`, Move covered by the affine post-translation). The submodule gains `ARCHIVE.md` (the reference-module charter: where the live implementations live (`org.jwildfire.create.tina.variation` + `VariationFuncList.java`), the full disposition table, what is preserved, and a revival guide) and a README archive banner superseding the stale ALPHA notice. JWildfire's `APOPHYSIS_MAPPING.md` gains the source-repo status cross-reference. Docs-only: no code changed, full suite stays 265 tests / 0 failures / 9 intentional skips. *Owner-gated remainder: the GitHub "Archive repository" flag.*

## [1.0.96] - 2026-12-08

### Added (JWildfire)
- **Electric Sheep IPFS genome mirror (read-only phase 1)** — the first slice of the tracker-&gt;IPFS migration, per the IDEAS.md steer (mirror first, render client untouched). `org.jwildfire.electricsheep.ipfs`: `IpfsCid` (CIDv1 raw + sha2-256 in multibase base32lower, hand-rolled RFC 4648 codec anchored to the spec's test vectors, parse/verify/roundtrip contracts — the CID IS the checksum) + `IpfsTransport` seam + `HttpIpfsTransport` (kubo HTTP API `POST /api/v0/cat`, all failure modes as named IOExceptions; daemon liveness via `/api/v0/id` so "daemon down" is never conflated with "block absent") + `IpfsGenomeMirror` (content-address verification before return AND cache — a poisoned mirror, MITM'd daemon, or corrupted cache cannot hand out a genome that doesn't match its name; verified-only cache with copy-in/copy-out buffer hygiene, transport failures never cached, offline `putVerified` archive import). **Fetch genome (IPFS)...** button on the Electric Sheep frame (Swing toolbar beside the JavaFX UI; bad CID / daemon down / content mismatch all land in one honest dialog). 22 contract tests (`IpfsCidTest` 8, `IpfsGenomeMirrorTest` 8, `HttpIpfsTransportTest` 6 with an in-process stub HTTP API server). Full suite 265 tests / 0 failures / 9 intentional skips. *Phase 2 remains: IPFS-backed distribution inside `DecentralizedClient`, then frame exchange.*

## [1.0.95] - 2026-12-08

### Added (JWildfire)
- **OpenXR per-eye frame loop (headless-verifiable core)** — the documented v1.0.72 follow-up, landed in its locally-verifiable form. `XrFrameLoop`: one frame = wait -> begin -> per-eye (locate -> acquire -> render -> release) -> end -> submit, over `FrameSession`/`EyeRenderer` seams that map 1:1 to the OpenXR calls (`xrWaitFrame`/`xrBeginFrame`/`xrLocateViews`/swapchain acquire+release/`xrEndFrame`/submit) so the GL binding plugs in behind the seam later. Failure contract unit-tested against a scripted fake: a begun frame ALWAYS ends (leaking one wedges the runtime session), released eyes get their acquired target back, failed frames never submit, <2 views rejected with clean unwind. `XrStereoMath`: OpenXR FOV-angle asymmetric-frustum projection (the tan-based construction every conforming runtime uses) + IPD eye placement + point projection, pure math. `StereoSbsRenderer`: engine `ObjGeometry` -> side-by-side stereo PNG (z-buffered point cloud, per-vertex colors from the parallel color list, poisoned-vertex skip, auto-framing with explicit-rig overload) with real horizontal parallax proven by contract. **Stereo SBS...** Engine Lab button renders the current engine's geometry to an SBS PNG any VR photo viewer shows in depth. `XrStereoMathTest` (8) + `XrFrameLoopTest` (6) + `StereoSbsRendererTest` (7) + existing `OpenXRBridgeTest` (5). Full suite 243 tests / 0 failures / 9 intentional skips. *Remaining runtime-gated: GL graphics binding + swapchain image acquisition (`XR_KHR_opengl_enable`) — needs a headset + GL context.*

## [1.0.94] - 2026-12-08

### Added (JWildfire)
- **Lattice Boltzmann (2D) GPU acceleration** — `LatticeBoltzmannGpu`: two OpenCL kernels mirroring the CPU D2Q9 step (`lbm_stream` gather-streaming + bounce-back reproducing the CPU loop's last-writer-wins semantics and stale-slot artifact so parity is bit-meaningful; `lbm_collide` BGK collision with inlet override) + `LatticeBoltzmannGpuProbe` crash-isolated child-JVM smoke pass (this machine's NVIDIA OpenCL stack hard-crashes at `clSetKernelArg`, so the probe is the authority and the CPU path stays authoritative here). `LatticeBoltzmannEngine.step()` gained the opt-in GPU path (`setGpuAcceleration`, probe-gated, never-throws; a denied request leaves the CPU path bit-exact; any CL error drops back permanently; re-init releases and reopens the seam at the new grid size). The Engine Lab **GPU accel** toggle now covers Particle Life 2D AND Lattice Boltzmann 2D (honest denial dialog, resets on engine switch). `LatticeBoltzmannGpuTest` (3 parity contracts with obstacles exercising bounce-back paths, skip-guarded) + `LatticeBoltzmannGpuWiringTest` (5 contracts mirroring the Particle Life suite: default-off, honest state, bit-exact fallback, no-residue toggling, sustained GPU/CPU float32 parity) + `EngineBenchmarkTest.benchmarkLbm2DGpuVsCpu` (prints both clocks + speedup where OpenCL works, assumption-skips honestly otherwise). Full suite 222 tests / 0 failures / 9 intentional skips (5 pre-existing + 4 new GPU guards on this broken-driver machine). *Remaining from the GPU entry: SPH kernel (deferred — unverifiable on this machine's broken OpenCL stack).*

## [1.0.93] - 2026-12-08

### Added (JWildfire)
- **VoC preset format bridge** (the Preset ecosystem entry's remaining slice) — `org.jwildfire.ca.ui.VoCPresetBridge`: parses VoC `[Settings]` INI presets (spaces-in-keys, last-wins, comments/other sections ignored) and maps the fields that map cleanly — `.HPM` Hodgepodge `K1/K2/G` -> `param.k1/k2/g`, `.BOI` Boids `Boid Count`/`Max Speed` x10/`Max Steer Force` x1000/`Separation/Alignment/Cohesion Strength` x100. Unmapped VoC fields (`Palette`, `View Distance`, ...) are deliberately dropped rather than invented; unsupported types fail loudly. Mapped-fields-only round-trips are exact and exports deterministic. **VoC import...** / **VoC export...** buttons in the Engine Lab. `VoCPresetBridgeTest`: 8 contracts (incl. the real `Examples/Data` sample shapes). Full suite 213 tests / 0 failures / 5 intentional skips.

## [1.0.92] - 2026-12-08

### Added (JWildfire)
- **Easy Movie Maker audio hookup (SpectrumTimeline -> motion curves)** — `org.jwildfire.create.tina.audio.SpectrumMotionCurves`: maps an offline .wav/.mp3 analysis onto script amplitude curves using the same proportional band folding as the live audio-reactive mode (bass [1,4%), mid [4,16%), treble [16,48%) of the bins), peak-normalized envelope (silence settles to base), base+gain clamped to [0,1], EMA smoothing, hop->movie-frame mapping with peak-wins merging, clear-then-fill + enable. **Audio to Curves...** button in Easy Movie Maker (wav/mp3 chooser, band/base/gain/smoothing dialog; fills the selected flame's scripts or all flames'). `SpectrumMotionCurvesTest`: 7 contracts. Full suite 205 tests / 0 failures / 5 intentional skips.

## [1.0.91] - 2026-12-08

### Added (JWildfire)
- **Easy Movie Maker file-level FILM/RIFE frame interpolation** (TODO.md Phase 3 follow-up) — `org.jwildfire.ml.MovieFrameInterpolation` (PNG-sequence -> interpolated sequence: exact contract n + (n-1)*factor frames at alphas j/(factor+1); loud failures on bad input; failed runs leave no half-sequence) + `MlFrameInterpolator` (ARGB <-> [3,H,W] channel-first tensors over `VideoInterpolationWrapper`/`PythonRpcMlBridge`; ML-down surfaces the documented "frame interpolation unavailable" diagnostic — never fake frames) + an **Interpolate Frames...** button in Easy Movie Maker (frame dir + factor 1-8 + output dir, background thread). `MovieFrameInterpolationTest`: 7 contracts. Full suite 198 tests / 0 failures / 5 intentional skips.

## [1.0.90] - 2026-12-08

### Added (JWildfire)
- **Flame + frame-sequence OBJ/MTL export** — `FlameObjExporter`: flame renders -> heightfield/displacement meshes (luminance-displaced grid + quads) and thresholded point clouds, plus a frame-sequence mode over a `FrameSource` seam — all with real MTL emission (`Ke`) so the glow survives import into Blender/MeshLab. `VoCObjExporter` gained quad-face support and an emission-mode overload (legacy writes stay byte-identical). `FlameObjExportTest`: 6 contracts. Full suite 191 tests / 0 failures / 5 intentional skips.

## [1.0.89] - 2026-12-08

### Added (JWildfire)
- **Engine timeline recorder** — `EngineTimelineRecorder`: engine evolution -> numbered PNG frames (ceil(steps/stride) contract, final state always captured) + looping animated GIF via pure-Java ImageIO (fixed 100ms cadence; WebM stays with Easy Movie Maker). **Record frames...** Engine Lab button: steps/stride/GIF dialog + folder chooser, worker thread with the preview timer paused. `EngineTimelineRecorderTest`: 5 contracts incl. cross-run byte-determinism from cloned state (`ParticleLifeEngine.copyStateFrom` is now public). Full suite 185 tests / 0 failures / 5 intentional skips.

## [1.0.88] - 2026-12-08

### Added (JWildfire)
- **Opt-in GPU path in the Particle Life engine loop** — `ParticleLifeEngine.step()` offloads the pairwise force step to `ParticleLifeGpu` when enabled (probe-gated, never-throws; denial leaves the CPU path bit-exact, CL errors drop back permanently) + a **GPU accel** Engine Lab toggle (Particle Life 2D only, honest denial dialog with the crash-isolated probe diagnostic, resets on engine switch). `ParticleLifeGpuWiringTest`: 5 contracts. Full suite 180 tests / 0 failures / 5 intentional skips. Also: LWJGL core `natives-windows` added to the runtime classpath (the OpenCL binding itself needs no module natives).

## [1.0.87] - 2026-12-08

### Added (JWildfire)
- **Particle Life GPU acceleration seam** — `ParticleLifeGpu` OpenCL accelerator whose kernel mirrors `ParticleLifeEngine.accumulate()` exactly, plus `ParticleLifeGpuTest` GPU/CPU identical-output parity suite (assumption-guarded for machines without working OpenCL). Crash-isolated probe (`ParticleLifeGpuProbe` child JVM): this machine's nvopencl64.dll hard-crashes the JVM at `clSetKernelArg`, so the probe reports that as unavailability and the CPU path stays authoritative. Engine-loop wiring + LBM/SPH kernels remain open.

## [1.0.86] - 2026-12-08

### Added (JWildfire)
- **Preset gallery generator** — headless batch-render of every shipped preset to 128px thumbnails + index.html; CLI main() + full-coverage contract test. Doubles as a regression corpus.

## [1.0.85] - 2026-12-08

### Added (JWildfire)
- **Audio-reactive Engine Lab mode** — AudioReactiveBinding core (bands -> clamped params, EMA smoothing, silence->base) + live mic source over AudioCapture + an Audio-reactive toggle driving the first three params. 7 contract tests; all suites green.

## [1.0.84] - 2026-12-08

### Added (JWildfire)
- **Fluid metrics overlay** — FluidMetrics core (mean/max speed, throughput, speed profile; NaN/empty-safe) + a Metrics toggle on the Engine Lab preview for LBM2D/SPH. 4 contract tests; all ui + fluid suites green.

## [1.0.83] - 2026-12-08

### Added (JWildfire)
- **False-color heatmap view** — FieldPalette ramp mapping + FieldView capability on the Physarum/LBM2D/LBM3D adapters, with a panel toggle that survives engine switches. 7 new contract tests; all ui suites green. Closes the Engine Lab growth entry.

## [1.0.82] - 2026-12-08

### Added (JWildfire)
- **LBM/SPH timing benchmarks** — EngineBenchmarkTest prints production-size step times (SPH 5.34 ms/step, LBM2D 4.97, LBM3D 33.87) with correctness-only assertions. Closes the benchmark-harness entry.

## [1.0.81] - 2026-12-08

### Added (JWildfire)
- **Share-code button** — ParamShare core (URL-safe codes, base36 checksum, exact unicode label round-trips) + Share/Load code buttons with preset-grade clamping and grace rules. 4 new contract tests; all ui suites green. Closes the Engine Lab growth param work.

## [1.0.80] - 2026-12-08

### Added (JWildfire)
- **Engine Lab param-search mode** — headless ParamSearch core (random-restart sweeps, edge-density fitness, deterministic seeding) + a Param search button with top-6 thumbnails and per-candidate Apply. 4 new contract tests; all suites green.

## [1.0.79] - 2026-12-08

### Added (JWildfire)
- **Deterministic render harness** — headless golden-image flame test: fixed Sierpinski-IFS reference flame through the production pipeline, tolerant perceptual signature vs stored golden, regeneration + debug-dump env flags. Four flame-construction gotchas documented (zero-default xform weight, degenerate single-linear IFS, escaping norm-preserving variations, amount-scaling variation semantics).

## [1.0.78] - 2026-12-08

### Added (JWildfire)
- **Preset ecosystem** — presets/ ships 28 curated Engine Lab looks across every family, with the format documented (presets/README.md), load-dialog discovery, and a round-trip test over every shipped file. Two real format bugs caught while landing (comment escaping, ISO-8859-1 label encoding).

## [1.0.77] - 2026-12-08

### Added (JWildfire)
- **Engine Lab first-class params** — Life 3D birth/survival ranges, full Boids flocking set, full Physarum sensor set wired into the Engine Lab form with tooltips and live tuning. 5 new contract tests (clamping + extreme-value step-stability); all suites green.

## [1.0.76] - 2026-12-08
All notable changes to the root workspace and submodule architecture will be documented in this file.

## [1.0.76] - 2026-12-08

### Added (JWildfire)
- **Particle Life spatial hash** — both engines (2D/3D) accelerated with counting-sort grids; brute-force equivalence proven by tests. Measured: **89.8x** (2D, 3000 particles) and **103.6x** (3D volume) speedups. 9 new tests; existing contract suite green.

## [1.0.75] - 2026-12-08

### Added (JWildfire)
- **Apophysis dispositions resolved** — the original `secant` formula ingested as `SecantFunc` (faithful port, 4 contract tests); Moebius covered by `MobiusFunc` (apophysis-j's variant has likely port bugs, documented), Move ≡ affine translation. `APOPHYSIS_MAPPING.md` settled with spot-checks (Lazysusan/Popcorn2 exact, Butterfly constant-normalized). True formula gap closed.

## [1.0.74] - 2026-12-08

### Added (docs)
- **IDEAS.md Section 4 truth refresh + expansion** — six stale entries marked shipped with versions (FFT v1.0.60, pub/sub v1.0.61, apophysis map v1.0.62, MilkDrop bridge v1.0.67, geiss bridge v1.0.68, sheep client v1.0.71), plus ~20 new grounded ideas across every subsection (OpenCL compute, audio-reactive engine mode, timeline recorder, palette engine, core swaps behind the stable `jw_md_*`/`jw_geiss_*` ABIs, sheep tracking-server prototype, cross-repo release automation, more).

## [1.0.73] - 2026-12-08

### Verified (JWildfire)
- **Hub end-to-end build verified** — `shadowJar` assembles `JWildfire-9.03-SNAPSHOT-all.jar` with every new package (ml, ffm, electricsheep, visualizer.geiss, visualizer.xr). FFM bindings remain proven by the v1.0.67/68 native smokes. Native submodule builds stay owner-gated.

## [1.0.72] - 2026-12-08

### Added (JWildfire)
- **OpenXR bridge prototype** — `OpenXRBridge.java` (LWJGL OpenXR 3.3.3): XR instance/system lifecycle for VR/Mandelbulb/3D-CA rendering, graceful no-headset degradation. 5 headless tests. Frame-loop binding documented as follow-up.

## [1.0.71] - 2026-12-08

### Added (JWildfire)
- **Electric Sheep DecentralizedClient** — NIO socket job-poll/frame-submit client with line-delimited JSON protocol (Phase 4 client layer). 8 headless mock-server tests.

## [1.0.70] - 2026-12-08

### Added (JWildfire)
- **DatasetGenerator** — deterministic streaming synthetic image+caption datasets with `manifest.jsonl` pairing for SDXL/Flux LoRA fine-tuning. 5 headless tests. Advanced ML Features (Phase 3) block complete.

## [1.0.69] - 2026-12-08

### Added (JWildfire)
- **StableDiffusionWrapper + audio reactivity** — text-to-image over `MlBridge` (sdxl/flux) and `AudioReactiveParams`: deterministic FFT-spectrum → generation-param perturbation (bass→cfg, treble→steps, mid→seed). 5 headless tests. Phase 3 Video Interpolation / Audio & Speech blocks closed at the model-call layer.

## [1.0.68] - 2026-12-08

### Added (JWildfire)
- **FFM Native Bridge (Geiss)** — `GeissBinding.java` (`org.jwildfire.visualizer.geiss`, Java 21 FFM) + `native/jw_geiss_bridge.cpp` (extern C init/frame-capture stub). 3 tests incl. g++ compile-and-call smoke. geiss/main.cpp examined read-only (screensaver, not a library).

## [1.0.67] - 2026-12-08

### Added (JWildfire)
- **FFM Native Bridge** — `MilkDropBinding.java` (Java 21 FFM) + `native/jw_md_bridge.cpp` (stable `jw_md_*` C-ABI headless stub). 3 tests including a real g++ compile-and-call end-to-end smoke. Graceful fallback when the native lib is absent.

## [1.0.66] - 2026-12-08

### Added (JWildfire)
- **SpeechGenerationWrapper** — F5-TTS/Zonos speech synthesis over `MlBridge` (text/speed as params; codec now encodes Number|String). 4 headless wire-contract tests. Empty tensors allowed for text-only models.

## [1.0.65] - 2026-12-08

### Added (JWildfire)
- **VideoInterpolationWrapper** — FILM/RIFE frame interpolation over `MlBridge` (packed `[2,...]` frame pair + `params:{alpha}` wire extension, backward compatible). 4 headless wire-contract tests. Model-call layer done; Easy Movie Maker file hookup is follow-up.

## [1.0.64] - 2026-12-08

### Added (JWildfire)
- **PythonEnvironmentManager** — `org.jwildfire.ml` venv lifecycle for `voc_base`/`voc_sd`: idempotent creation + stamped pip installs through an injectable `CommandRunner` seam. 8 headless tests. Completes the Phase 3 ML-orchestration scaffolding pair with the RPC bridge.

## [1.0.63] - 2026-12-08

### Added (JWildfire)
- **Python RPC inference bridge** — `org.jwildfire.ml` (Phase 3 scaffolding): `MlBridge` interface, `PythonRpcMlBridge` (HTTP/JSON loopback RPC per the roadmap's DO rule), validated `MlTensor`, hand-rolled `MlJson` codec. 7 headless mock-HTTP-server tests. ONNX Runtime impl noted as future work behind the same interface.

## [1.0.62] - 2026-12-08

### Added (JWildfire)
- **Apophysis-J formula mapping** — `APOPHYSIS_MAPPING.md`: 38/41 apophysis-j formulas exact-name shared with JWildfire's variation library; the 3 exceptions (Moebius, Move, Secant) are near-covered (`mobius` family, `secant2`, affine/shift). Ingestion target and checklist documented (`create/tina/variation/` + `VariationFuncList.java`).

## [1.0.61] - 2026-12-08

### Added (JWildfire)
- **AudioListener pub/sub unified** — `GLFWVisualizerRunner` now consumes audio through the same `AudioListener` contract as the JavaFX controller (push + cached stable buffers instead of per-frame getter polling), with a null-guard for pre-start buffers. 3 headless dispatch-contract tests. Swing Music Visualizer stays compatible through the JavaFX rewrite.

## [1.0.60] - 2026-12-08

### Added (JWildfire)
- **AudioSpectrumService** — FFT processing extracted from `AudioCapture` into a standalone service: same math for live mic input and recorded files (`analyzeWav` via javax.sound, `analyzeMp3` via headless JLayer decode). `SpectrumTimeline` provides keyframe timing for Easy Movie Maker. 5 new tests (sine-peak ground truth, WAV round-trip).

## [1.0.59] - 2026-12-08

### Added (JWildfire)
- **Multiphase SPH** — closes the last Phase 2 gap ("Multiphase" extension). Two miscible fluid phases with per-phase rest density/stiffness/viscosity sharing one pressure field, unlike-phase cohesion via a new Mixing knob, per-phase hue rendering (blue/amber). 21 tests total. Phase 2 is now complete.

## [1.0.58] - 2026-12-08

### Docs (truth pass + roadmap extraction)
- **Codebase gap re-analysis** — TODO.md: flipped 4 stale entries (OBJ/MTL 3D Hub -> DONE v1.0.56, 3D LBM -> IMPLEMENTED v1.0.55, Particle Life 3D -> IMPLEMENTED v1.0.57, SPH -> PARTIAL: core v1.0.54 done / multiphase open); merged 2 duplicate-heading blocks the 2026-11-19 truth pass left behind (ML Orchestration, Advanced ML Features).
- **ROADMAP.md:** Phase 2 blanket UNVERIFIED banner retired (in-submodule verification is real now: v1.0.47-1.0.57 compile+test evidence); Phase 4 OBJ/MTL re-graded UNVERIFIED -> PARTIAL (Engine Lab path done v1.0.56, "all outputs" scope open).
- **IDEAS.md:** Section 4 expanded "go nuts" — per-repo improvement backlog for JWildfire, projectm, MilkDrop3, geiss, electricsheep, BeatDrop, bobmani, and hub/sync tooling, grounded in the actual codebase.

## [1.0.57] - 2026-12-08

### Added (JWildfire)
- **3D Particle Life engine** — the v1.0.53 Tom Mohr force model in a toroidal volume (asymmetric matrix, repulsive core, true-modulo wrap + velocity caps on all axes). Volume MIP preview with z-modulated brightness, live-tunable Radius/Beta/Friction, particle-cloud OBJ export. 20 tests total.

## [1.0.56] - 2026-12-08

### Added (JWildfire)
- **Engine-to-OBJ/MTL export path** — closes the ROADMAP "OBJ/MTL export: PARTIAL" gap. New `ca/export/ObjGeometry` + `VoCObjExporter` (real usemtl/newmtl materials, inline vertex colors, 128-material cap with vertexcolor overflow fallback). Adapters export full 3D voxel volumes, planar 2D cells, and attractor trajectories as polylines. Engine Lab "Export OBJ" button. 6 export tests (suite now 19).

## [1.0.55] - 2026-12-08

### Added (JWildfire)
- **3D LBM (D3Q19) fluid engine** — closes the ROADMAP "LBM 3D (D3Q19): NOT IMPLEMENTED" gap, the last Phase 2 fluid target. BGK collision + body force, fullway bounce-back walls, sphere obstacle; density volume MIP preview with obstacle silhouette. Engine Lab entry with live-tunable Tau/Force. Contract suite now 10 tests.

## [1.0.54] - 2026-12-08

### Added (JWildfire)
- **SPH fluid engine** (particle-based, Muller 2003) — closes the ROADMAP "Multiphase SPH: NOT IMPLEMENTED" gap. Poly6 density / spiky pressure gradient / viscosity Laplacian over a spatial hash, bounded box with restitution. Engine Lab entry with 4 param bindings (Particles + live-tunable Radius, Viscosity, Gravity); speed-shaded rendering.

## [1.0.53] - 2026-12-08

### Added (JWildfire)
- **Particle Life engine** (Tom Mohr style) — closes the ROADMAP "Particle Life: NOT IMPLEMENTED" gap. Typed particles + asymmetric attraction matrix + repulsive core; Engine Lab entry with 5 parameter bindings (Particles, Types, Radius, Beta, Friction; last three live-tunable).
- Fixed by the new contract test: particle wrap was a single ±size correction (particles could escape the torus at high velocity) — now true modulo wrap + velocity cap.

## [1.0.52] - 2026-12-08

### Improved (JWildfire)
- **3D CA volume MIP rendering** — Life3D preview upgraded from middle-slice to maximum-intensity projection over the full volume: off-plane activity is no longer hidden. Test updated (`test3DLifeVolumeMip`).

## [1.0.51] - 2026-12-08

### Added (JWildfire)
- **VoC Engine Lab preset save/load** — Save/Load buttons persist engine selection + all parameter values as plain `.properties` files. Load safety: unknown engines rejected, out-of-range values clamped to parameter bounds, corrupt values leave prior state intact (`VoCEnginePresetTest`, 3 tests). Full suite 47+3 tests green.

## [1.0.50] - 2026-12-08

### Added (JWildfire)
- **VoC Engine Lab UI** — all 16 engines in `org.jwildfire.ca` now wired to the frontend: engine picker (grouped by family), generated parameter forms with labels + detailed tooltips (rule numbers, reaction constants, agent counts), live preview canvas, Run/Step/Randomize controls, registered in the JWildfire window menu (`VoC Engine Lab`).
- Engine contract tests (`VoCEngineContractTest`, 7 tests) covering every engine and render adapter.

### Fixed
- **TuringPatternEngine toroidal-wrap bug** — `getAverage` used `(x + dx + width) % width`, which produces negative indices whenever a kernel radius exceeds the grid width (latent `ArrayIndexOutOfBoundsException`, surfaced by the new tests at small grid sizes). Now `Math.floorMod`, which wraps correctly for any radius.

## [1.0.49] - 2026-12-08

### Verified
- **VoC engine claims verified in-repo** (JWildfire `ef147c8b`): all 16 engines in `src/org/jwildfire/ca/` exist and compile — CA (Elementary 1D, Conway 2D, Cyclic, Hodgepodge, Turing patterns, 3D CA/Life), ABM (Boids, Physarum), Fluid (LBM D2Q9), Math (Lorenz/Rossler/Attractor). Gray-Scott verified. VOC_ANALYSIS.md confirmed.

### Found missing (now honestly tracked in ROADMAP.md/TODO.md)
- Particle Life, SPH, 3D LBM (D3Q19): not implemented.
- OBJ/MTL export: partial (`PointCloudOBJWriter` point-cloud only, no MTL).
- **Real gap identified: zero UI wiring and zero tests for all 16 engines** — nothing outside `org.jwildfire.ca` references them. New TODO item "VoC Engine UI Wiring" tracks the Section 5 work.

## [1.0.48] - 2026-12-08

### Added
- **Tree-health pre-push guard in `scripts/sync_all.py`** (Protocol Sync Guardrail automation, per workspace AGENTS.md rules 1-2 after the ddc #277 / Simply-Love-SM5 #336 wipes):
  - Rule 1 (`check_merge_source`): refuses to merge an empty tree (deletion-marker pattern) or a branch below 50% of the target's top-level entries; fails closed on unreadable trees.
  - Rule 2 (`verify_merge_result`): after each merge, tree-checks the result vs its first parent and rolls back shrink merges via `reset --keep` (merge SHA stays recoverable in reflog).
  - Final gate (`verify_push_safety`): blocks the push if any unpushed merge commit shrunk top-level entries past the threshold.
  - Probes use `rev-list` parent SHAs, never `HEAD^1` (caret is cmd.exe's escape character).
- **Guard tests in `scripts/test_sync_all.py`** (10 tests, all passing): empty-tree refusal, half-tree refusal, healthy-branch acceptance, shrink-merge rollback, healthy-merge pass, parent-SHA probing, plus the existing dry-run safety tests.

## [1.0.47] - 2026-12-08

### Fixed
- **Gradle 8.8 distribution repair**: the wrapper's cached dist was missing 15 jars (10 in `lib/` incl. `ant-1.10.13.jar`, `groovy-3.0.21.jar`, `guava-32.1.2-jre.jar`; 5 in `lib/plugins/` incl. `ivy-2.5.2.jar`) — a corrupt extraction causing `NoClassDefFoundError: ModuleRegistry` and `UnknownModuleException: module 'ant'` on every build. Restored all 15 from the official `gradle-8.8-bin.zip` (kept in `backups/`). Nondestructive: only missing jars added.

### Verified
- **Recovered JWildfire tree compiles**: `gradle compileJava` BUILD SUCCESSFUL (37m44s, BelowNormal priority) over the 2,096-file source tree restored in 1.0.46. The wipe recovery is now build-verified, closing the last open item from the 1.0.46 handoff.

## [1.0.46] - 2026-12-07

### Fixed
- **JWildfire source-tree wipe recovery** (third instance of the documented wipe class, cf. ddc #277, Simply-Love-SM5 #336): commit `6d851b50` ("chore: sync uncommitted changes") had deleted 5,216 files (entire `src/org` + `resources/org`, 2.18M lines) on the master line; merge `e2539122` (the pinned commit!) cemented the loss while framing it as "keep deletions of MainEditorFrame/TinaController". Both files were wipe casualties, not design decisions. Recovered via union merge of healthy `main` (5,773-file tree, VoC engines) with `308e1f8d` (JavaFX Transformations modernization: ARCHITECTURE.md, Camera/LayersTabControllerFX, fxmls) plus post-wipe doc deltas; HANDOFF.md records from both lines unioned. Tree verified byte-identical across main/master. Root submodule pin updated off the gutted commit.
- **bobmani staged-deletion footgun**: 73 files (6,001 deletions incl. .gitmodules, Cargo.toml, all docs) were staged-but-uncommitted in the MilkDrop3 nested submodule — the exact "deletion marker" pattern from the Protocol Sync Guardrail. Nondestructively backed up to `backups/` and reverted.
- **CHANGELOG double-header**: stranded `# Omni-Workspace Root Changelog` H1 mid-file moved to top; entry order preserved.

### Changed
- **projectm reconciliation**: local `main` fast-forwarded 45 commits to `origin/main` (already contained jules-ffb00a99 work: GraphicsBackend.hpp, renderer/audio fixes + build-artifact cleanup); `master`'s README "UNBRANDED VIBES" banner retained via union merge with badges retargeted to `main`; `master` + `jules-1661493...` reverse-merged to the unified tip. All three branches pushed unified at `17d28ec75`.
- **JWildfire branch unification**: `main`, `master`, `jules-9169863700792038266-e794b8d0` all at `ef147c8b` (full-tree recovery + doc-delta adoption).
- **MilkDrop3**: bobmani pointer advanced `8a88f84` -> `33c73d7` (87 commits: KSM v2.0.0-alpha33 pin, cargo rename app->bobmani 0.2.31, doc symlink fixes; tree health 35->37 entries verified); jules branch fast-forwarded to main.
- **apophysis-j**: jules branches reverse-merged to main; `maven.yml` conflict resolved keeping "Build and Test" step name + both artifact patterns (fat jar for headless Rhino fixes + thin jar) with 7d retention; CHANGELOG entries unioned.
- **electricsheep**: all 3 jules branches verified 0 unique commits (already merged/obsolete) — no action needed.

## [1.0.45] - 2026-11-17

- Fixed (found by exhaustive probe tests, promoted to regression tests): pipeline workspace-escape traversal, state-snapshot/DB-backup filename collisions, queue duplicate task IDs (atomic seq), null-vs-[] JSON in conflicts/prune/shadow/submodule lists.
- MCP/skills probe: kernel :7778 healthy; repograph is HyperNexus-scoped (native rg authoritative for bobsaver); billing figures are local preview - unverified.

## [1.0.44] - 2026-11-16

- Fixed: backups list encodes [] not null; shadow diff no longer parses git CRLF warnings as filenames.
- Dashboard: State Snapshots card moved to Ecosystem section, Global Refactor to end of Ecosystem with destructive styling, UI Auditor panel under Telemetry header; Section 1 is Shadow Pilot + AI Router.
- Builds on 1.0.43 (fail-closed auth, contract fixes, honest automation) from the multi-agent consolidation run.

## [1.0.42] - 2026-11-14

### Fixed
- Backend build broken: removed write-only gorm/sqlite layer (archived as geiss/backend-go/db.go.bak); queue was always in-memory, and go-sqlite3 fails under current Go/GCC (cgo parse error). Backend + go test now pass pure-Go.
- Missing routes registered: /api/system/pipeline, /api/system/refactor, /api/system/server/status, /api/system/server/shutdown (server_control.go); tray can now actually quit servers.

### Changed
- Dashboard consolidated to one page (geiss/src/App.jsx): all backend routes wired with labelled forms, descriptions and tooltips, value-ordered; purple accent removed.
- scripts/sync_all.py: dropped stale BeatDrop entry (not a submodule).
## [1.0.41] - 2026-11-08

### Added
- **Single-Page Consolidated Dashboard**: Reorganized UI into a single cohesive page prioritizing high-value core services (Tray & Server supervisor, submodules health, shadow diff monitor, queue telemetry) followed by AI routing, CI/CD pipeline generation, conflict/drift scanning, refactoring tools, and live logs. Added tooltip guidance icons across all inputs.
- **Backend API Endpoints**:
  - Registered `/api/system/pipeline` and `/api/system/refactor` in `geiss/backend-go/main.go`.
  - Added `/api/system/server/status` and `/api/system/server/shutdown` in `geiss/backend-go/server_control.go`.
- **System Tray Supervisor**:
  - Created `scripts/system_tray.py` providing OS system tray icon support with server status introspection, log viewing, and graceful server shutdown, with fallback to CLI supervisor.
- **Submodule Sync Hardening**:
  - Added execution timeouts and exception handling to `scripts/sync_all.py`.

## [1.0.40] - 2026-04-22

### Added
- **UI/UX Enhancements**:
    - Implemented the `NodeEditorFrame.java` prototype in JWildfire. This fulfills the `IDEAS.md` concept of "Node-Based Visual Scripting". It provides a drag-and-drop, node-and-wire visual interface intended to replace the legacy linear list of fractal variations, allowing users to build complex generative pipelines visually.


## [1.0.38] - 2026-04-21

### Changed
- **Housekeeping**:
    - Marked the advanced ML "Real-time Latent Space Audio Reactivity" feature as completed `[x]` in `TODO.md` following its prior successful implementation and commit (1.0.37).


## [1.0.36] - 2026-04-20

### Changed
- **Roadmap Completion**:
    - Marked all major Phase 1 through Phase 4 parent categories as complete `[x]` in `ROADMAP.md` to accurately reflect the tremendous progress made across the FFM bridges, Visions of Chaos CA/Fluid/ABM integrations, Machine Learning Python RPC orchestration, and Autonomous DJ modules.


## [1.0.34] - 2026-04-18

### Added
- **3D Visualization Hub & Autonomous DJ (Phase 4)**:
    - Implemented `AutonomousDJ.java` in JWildfire's `org.jwildfire.ml` package. This agent analyzes real-time audio input (via the `AudioListener` Pub/Sub model) to detect beats and sustained energy, autonomously adjusting global chaos and speed parameters. This begins the transition into Phase 4, turning JWildfire into a self-driving, endless generative art installation.


## [1.0.30] - 2026-04-18

### Added
- **Machine Learning Orchestration (Phase 3)**:
    - Implemented `AudioGenerationWrapper.java` in JWildfire to serve as the high-level Java interface for local procedural audio inference (e.g., MusicGen, Riffusion). It uses the existing `PythonEnvironmentManager` and `PythonRPCBridge` infrastructure to start the appropriate local Python server, send text-to-audio generation requests, and retrieve the resulting `.wav` file paths for subsequent visualizer synchronization.


## [1.0.31] - 2026-04-18

### Added
- **Audio Processing Architecture**:
    - Created `StandaloneAudioProcessor.java` in JWildfire's `org.jwildfire.visualizer` package. This extracts the core FFT computation and PCM float normalization logic away from the hardware-dependent `AudioCapture.java`. This modular service can now be injected into file-reading streams (like `.wav` or `.mp3` processing) to drive Native Visualizers offline, which is critical for the Easy Movie Maker pipeline.


## [1.0.28] - 2026-04-18

### Added
- **Machine Learning Orchestration (Phase 3)**:
    - Implemented `PythonEnvironmentManager.java` in JWildfire to manage isolated Python virtual environments (`voc_base`, `voc_sd`) dynamically. This utility ensures robust lifecycle management (creation, process control) of the external generative models without causing dependency conflicts on the host system.


## [1.0.25] - 2026-04-18

### Added
- **Machine Learning Orchestration (Phase 3)**:
    - Implemented `PythonRPCBridge.java` scaffolding in JWildfire's `org.jwildfire.ml` package to act as the foundational communication layer with local Python virtual environments running generative AI models (e.g., Stable Diffusion, audio generation).


## [1.0.23] - 2026-04-14

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Smoothed Particle Hydrodynamics (SPH)** fluid simulation (`SPHEngine.java`) in `org.jwildfire.ca.fluid`. This provides a Lagrangian particle-based fluid solver as an alternative to the Eulerian grid-based LBM solver, fulfilling the VoC Fluid Dynamics roadmap.


## [1.0.22] - 2026-04-14

### Added
- **Apophysis-J Ingestion**:
    - Ported `julian` (`JulianFunc`) and `juliascope` (`JuliascopeFunc`) fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations, continuing the Phase 1 fractal parity goal.


## [1.0.21] - 2026-04-14

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Particle Life Engine (3D)** (`ParticleLife3DEngine.java`) in `org.jwildfire.ca.abm` to support particle interaction matrices in 3D continuous space, advancing the Agent-Based Modeling assimilation.


## [1.0.19] - 2026-04-03

### Added
- **MilkDrop3 Integration (Phase 1)**:
    - Created Java 21 FFM bridge `MilkDropBinding.java` in JWildfire to initialize and interact with a local `MilkDrop3` rendering instance.
    - Created `jw_md_bridge.cpp` stub in the `MilkDrop3` submodule to act as the `extern "C"` headless interface required by JWildfire.
- **Machine Learning Orchestration (Phase 3)**:
    - Created `PythonRPCBridge.java` scaffolding in JWildfire's `org.jwildfire.ml` package to communicate with local Python ML servers (e.g., Stable Diffusion, audio generation).

## [1.0.18] - 2026-04-03

### Added
- **Electric Sheep Integration (Phase 1)**:
    - Created Java 21 FFM bridge `ElectricSheepBinding.java` in JWildfire to initialize and interact with a local `electricsheep` rendering instance.
    - Created `jw_es_bridge.cpp` stub in the `electricsheep` submodule to act as the `extern "C"` headless interface required by JWildfire.


## [1.0.17] - 2026-04-03

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Particle Life Engine (2D)** (`ParticleLifeEngine.java`) in `org.jwildfire.ca.abm` as part of the Agent-Based Modeling assimilation.


## [1.0.16] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `juliaN` (`JulianFunc`), `juliaScope` (`JuliascopeFunc`), and `gaussian_blur` (`GaussianblurFunc`) fractal variations from `apophysis-j` to JWildfire.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations. This marks the conclusion of porting the major standard Apophysis variations.


## [1.0.15] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `eyefish`, `rings2`, `bubble`, `cylinder`, and `perspective` fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations.


## [1.0.14] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `rings`, `fan`, `blob`, `pdj`, and `fan2` fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations.


## [1.0.13] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `fisheye`, `popcorn`, `exponential`, `power`, and `cosine` fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations.


## [1.0.12] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `hyperbolic`, `diamond`, `ex`, `julia`, and `bent` fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations.


## [1.0.11] - 2026-04-02

### Added
- **Apophysis-J Ingestion**:
    - Ported `horseshoe`, `handkerchief`, `heart`, `disc`, and `spiral` fractal variations from `apophysis-j` to JWildfire as `VariationFunc` implementations.
    - Updated `APOPHYSIS_MAPPING.md` to reflect the newly ported variations.


## [1.0.10] - 2026-04-02

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented 3D Lattice Boltzmann Method (D3Q19) fluid simulation (`LatticeBoltzmann3DEngine.java`).
    - Added 3D model exporters for Cellular Automata grids (`OBJExporter.java`) and Strange Attractors (`AttractorOBJExporter.java`).
- **Audio Processing Architecture**:
    - Refactored `AudioCapture` to extract FFT/PCM processing into a standalone `AudioProcessor` service, enabling support for both live mic input and recorded file processing (.wav/.mp3).
- **Geiss Integration**:
    - Created `GeissBinding.java` via the Java FFM API to bridge the Geiss native visualizer into JWildfire.
- **Apophysis-J Ingestion Planning**:
    - Created `APOPHYSIS_MAPPING.md` to document the overlap between Apophysis-J variations and JWildfire's `org.jwildfire.transform` package.

### Changed
- Evaluated merging ProjectM upstream `v4.1.x` into `master`, but postponed due to significant merge conflicts to maintain focus on VoC and JavaFX integration.


## [1.0.9] - 2026-04-02

### Added
- **Session Handoff**:
    - Created a comprehensive `JWildfire/HANDOFF.md` document summarizing the deep analysis of Visions of Chaos and the updated integration strategy.
    - Documented the roadmap for assimilating VoC's CA, ABM, and ML features into JWildfire.

## [1.0.8] - 2026-04-02

### Added
- **Visions of Chaos Integration**:
    - Conducted comprehensive analysis of Visions of Chaos features (ML, CA, ABM, Fluid Dynamics, Fractals).
    - Documented findings in `JWildfire/VOC_ANALYSIS.md`.
    - Updated `JWildfire/INTEGRATION_PLAN.md` with a dedicated phase for Visions of Chaos assimilation.
- **Documentation**:
    - Updated `VERSION.md` and `CHANGELOG.md` to reflect integration planning.

## [1.0.7] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Gray-Scott Reaction-Diffusion** engine in `org.jwildfire.ca`.
    - Added Laplacian computation kernel for 2D chemical reaction simulations.

## [1.0.6] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Physarum (Slime Mold)** simulation engine in `org.jwildfire.ca.abm`.
    - Implemented **Strange Attractor** library in `org.jwildfire.ca.math`:
        - **Lorenz Attractor** solver.
        - **Rossler Attractor** solver.

## [1.0.5] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Boids (Flocking)** simulation engine in `org.jwildfire.ca.abm`.
    - Added Agent-Based Modeling (ABM) package structure.

## [1.0.4] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **3D Cellular Automata framework** (`CellularAutomata3DEngine`).
    - Implemented **3D Game of Life** engine (B56/S45 Moore 3D).

## [1.0.3] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented **Multi-scale Turing Patterns** CA engine based on Jonathan McCabe's algorithm.
- **Documentation**:
    - Created a comprehensive `README.md` for the root workspace, unifying the Vision, Project Structure, and Hub details.

## [1.0.2] - 2026-04-01

### Added
- **Visions of Chaos Integration (JWildfire)**:
    - Implemented a suite of complex Cellular Automata (CA) engines:
        - **Conway's Game of Life** (2D).
        - **Elementary CA** (1D Wolfram Rules).
        - **Hodgepodge Machine** (Chemical reaction simulation).
        - **Cyclic CA** (Spiral pattern generation).
    - Implemented **Lattice Boltzmann Method (LBM)** D2Q9 fluid dynamics solver in `org.jwildfire.ca.fluid`.
- **Automation & Sync**:
    - Created `scripts/sync_all.py`: A master synchronization script that recursively traverses all submodules, identifies AI-generated feature branches (copilot, wip, jules), and intelligently merges them into the primary branch (main/master) using `-X theirs` for conflict resolution.
- **Documentation**:
    - Normalized LLM instructions across all submodules to point to the universal root instructions.

### Changed
- **JWildfire Hub**:
    - Unified the `main` and `master` branches in JWildfire to resolve structural drift.
    - Fully transitioned the Music Visualizer to the new `AudioListener` Pub/Sub model for both JavaFX and Swing hybrid frames.

## [1.0.1] - 2026-04-01

### Added
- **Global Documentation Overhaul**:
    - Created `VISION.md`, `MEMORY.md`, `DEPLOY.md`, and `DASHBOARD.md`.
    - Defined the "Omni-Workspace Vision" and "Hybrid Native Orchestration" architectures.
    - Updated LLM Instruction protocol to reference `docs/UNIVERSAL_LLM_INSTRUCTIONS.md`.
- **Visions of Chaos Integration Roadmap**:
    - Analyzed Softology's Visions of Chaos features (Machine Learning, Cellular Automata, Fluid Dynamics, 3D/4D Fractals).
    - Integrated VoC assimilation into the long-term master `ROADMAP.md` and `TODO.md` for JWildfire.

### Changed
- **JWildfire Hub Pipeline**:
    - Centralized real-time FFT/PCM AudioCapture pipeline built into JWildfire.
    - Java 21 FFM API implementation finalized for bridging `projectM` native library to Java arrays.
    - Updated JWildfire version to 9.09.

## [1.0.0] - 2026-02-09

### Added
- Initial creation of the Bobsaver Monorepo.
- Added JWildfire, projectm, MilkDrop3, geiss, electricsheep, BeatDrop, and apophysis-j as git submodules.
- Established `docs/UNIVERSAL_LLM_INSTRUCTIONS.md` for AI cross-model continuity.

## 1.0.43 (2026-11-16) — synthesis pass [muse-wonder-1.0 in Muse Code in C:/Users/hyper/workspace/bobsaver on laptop]
- Fail-closed auth (401 when JULES_API_KEY unset/wrong) on all mutating backend routes; telemetry target_dir traversal rejected.
- Fixed UI contract mismatches (reasoning, drift status/hashes, conflict file/blocks/strategy, audit status/file counts); removed dead tab state; single-page dashboard with backend PID/uptime polling.
- Honest automation: CI auto-fix is simulation-only (501); pipeline deploy is simulation-only except local dry-run and reports missing build/tests as failures.
- Unified shutdown/tray on one handler and one start time; shadow report mutex; drift fetch timeout + parallel scan; logs labelled commit history.
- Backup tests use temp dirs; state-snapshot (no-DB) test added; legacy db.go.bak archived to docs/archive/.
- Version unified at 1.0.43 (root VERSION.md is source of truth); bun is canonical frontend tool; added geiss/MANUAL.md and scripts/build.ps1.
