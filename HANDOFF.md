# Session Handoff

## Current summary (2026-12-07, v1.0.46)

### What happened this session
1. **JWildfire source-tree wipe RECOVERED** (the v1.0.45 blocker — now resolved):
   - Root cause confirmed: commit `6d851b50` ("chore: sync uncommitted changes") deleted 5,216 files / 2.18M lines (all of `src/org` + `resources/org`) on the master line. Merge `e2539122` — which the root PINNED — cemented the loss while its message framed it as "keep deletions of MainEditorFrame/TinaController". Those two files were wipe casualties, not design decisions (ARCHITECTURE.md still synchronizes through TinaController; `308e1f8d` modified both). Third instance of the documented wipe class (cf. ddc #277, Simply-Love-SM5 #336).
   - Recovery: union merge of healthy `main` (00476234, full 5,773-file tree + VoC engines) with `308e1f8d` (full tree + JavaFX Transformations modernization: ARCHITECTURE.md, Camera/LayersTabControllerFX, camera_tab/layers_tab.fxml). Post-wipe doc deltas (AGENTS/CLAUDE env-injection blocks, README alpha banner) adopted. Both HANDOFF records (VoC-analysis + JavaFX-modernization) unioned — no content lost. `main` = `master` = jules branch = `ef147c8b`, all pushed. Root pin updated off the gutted commit.
2. **projectm unified at `17d28ec75`**: local main was 45 behind origin/main, which already contained the jules-ffb00a99 work (GraphicsBackend.hpp, renderer/audio fixes) + build-artifact cleanup. master's README "UNBRANDED VIBES" banner retained via union (badges retargeted to main). master + jules-1661493 reverse-merged. All pushed.
3. **bobmani staged-deletion footgun**: 73 files (6,001 deletions incl. .gitmodules, Cargo.toml, all docs) staged-but-uncommitted in MilkDrop3's nested bobmani submodule — the exact "deletion marker" pattern from the Protocol Sync Guardrail. Backed up to `backups/bobmani-staged-deletions-20261207-235704.patch` and reverted nondestructively. bobmani pointer then advanced `8a88f84` -> `33c73d7` (87 commits; tree health 35->37 verified per guardrail) and committed in MilkDrop3.
4. **Remaining jules branches**: apophysis-j both branches reverse-merged (CHANGELOG conflicts unioned; maven.yml keeps "Build and Test" name + both fat/thin artifact patterns, 7d retention); MilkDrop3 jules branch fast-forwarded (`borg` gitlink removal was intentional — `84b0671`, renamed to tormentnexus); electricsheep's 3 branches verified 0 unique commits. geiss has no jules branches; its aios/fwber WIP left untouched (live work).
5. **Docs governance**: CHANGELOG double-header fixed (stranded H1 moved to top), VERSION.md -> 1.0.46, README/ROADMAP/TODO blocker notes updated to "RESOLVED".

### Key lessons for successor models
- **Never trust a merge commit message over the tree diff.** `e2539122`'s message named 2 files; the actual loss was 5,216. Always `git diff --stat` merge^2..merge and count tree files before accepting a "keep deletions" resolution.
- **`git cherry` patch-equivalence does not mean content equivalence** — add-then-delete sequences hide in it. JWildfire local main's commits were all patch-equivalent to origin/main, yet the trees differed by 2.18M lines because of the later wipe.
- When merging a line that deleted files the other line kept, git silently auto-deletes unmodified files. Use `git merge --no-commit` + `git checkout <good-side> -- .` to force the union, then verify `git diff` between result and good side is empty.
- The wipe signature to watch for: a "chore: sync uncommitted changes" / "auto checkpoint" commit touching thousands of files with near-total deletions. Tree-health check (top-level entries vs first parent, must not drop below half) before any push of a merge result.


### Addendum (2026-12-08, v1.0.47/v1.0.48) — all 1.0.46 "next steps" closed
1. **JWildfire build-verified**: `gradle compileJava` BUILD SUCCESSFUL (37m44s) over the recovered 2,096-file tree. Blocker found on the way: the cached Gradle 8.8 dist was missing **15 jars** (corrupt extraction — `ModuleRegistry`, `ant`, `ivy` failures were all this one cause). Restored from official `gradle-8.8-bin.zip` (in backups/, gitignored — 132MB exceeds GitHub's 100MB limit; the push rejection taught us that). Nondestructive: only missing jars added.
2. **Tree-health pre-push guard automated** in `scripts/sync_all.py` (rules 1-2 of the Protocol Sync Guardrail): `check_merge_source` (refuse empty / <50% trees), `verify_merge_result` (post-merge tree-check + rollback via `reset --keep`, SHA recoverable in reflog), `verify_push_safety` (final gate on unpushed merges). Probes use rev-list parent SHAs — never `HEAD^1` (caret is cmd.exe's escape char). 10/10 tests in `scripts/test_sync_all.py`.
3. Windows gotchas hit this session: MSYS `fork` failures under memory pressure (retry works); `ProcessStartInfo` needs `WorkingDirectory` set explicitly (PowerShell's location is NOT inherited by spawned processes); heredoc delimiter typos can silently mangle shell scripts — always verify file contents after scripted writes.

**Still owner-gated / open**: geiss nested aios/fwber WIP disposition (telemetry); VoC engine claims in ROADMAP/TODO need in-repo verification; IDEAS.md/MEMORY.md/DEPLOY.md/VISION.md content refresh was not done this pass (structure exists, content audit pending).

---

### Open items / next steps
- ~~Verify the recovered JWildfire tree actually compiles~~ DONE 2026-12-08 (v1.0.47).
- ~~Fold `test_sync_all.py` into the sync tooling + tree-health guard~~ DONE 2026-12-08 (v1.0.48).
- VoC engine claims in ROADMAP/TODO remain UNVERIFIED pending in-repo verification (files exist in the recovered tree).
- geiss nested aios/fwber WIP disposition is owner-gated (telemetry).
- IDEAS.md / MEMORY.md / DEPLOY.md / VISION.md content audit pending.


---

## Prior summary (2026-11-19, v1.0.45) — superseded 2026-12-07

- bobsaver is a submodule hub with essentially no application code of its own (see `README.md`). The only hub-native work in the record below is the single-page dashboard in `geiss/src/App.jsx`, its pure-Go backend, and `scripts/system_tray.py`.
- **Blocker:** JWildfire master is a skeleton — `src/` has 8 files vs 2,137 on the branch carrying the real tree; `tina/base` was mass-deleted in 6d851b50, a restore attempt was reverted, and a merge was aborted 2026-11-17. Owner decision pending: promote the branch tree to master, or keep master docs-only. Do not piecemeal-restore.
- projectM: stuck interactive rebase aborted 2026-11-17; main restored, `vendor/projectm-eval` still modified at last record.
- Native visualizers (projectM, MilkDrop3, geiss C++, electricsheep) are submodule pointers, not built in any hub session. `VoC/` is data only.
- Owner-gated, do not auto-run: JWildfire / projectM merge and rebase resolution, telemetry disposition for nested aios/fwber, `sync.ps1`.
- Everything below this summary is the **archived lane log, 2026-11-14 to 2026-11-17**. It records blocked pushes, aborted merges, dirty pointers, and session-local state (PIDs, cron IDs, local paths) that are **historical, not current state**. Do not act on it as if it were live.

---

## Archived lane log (2026-11-14 to 2026-11-17, historical)

## Summary (1.0.42, 2026-11-14)
- Dashboard: single page in geiss/src/App.jsx covering every backend route; see CHANGELOG 1.0.42.
- Backend: pure-Go (no cgo/sqlite), go test ./... passes; server_control.go provides tray/dashboard status+shutdown.
- Tray: scripts/system_tray.py (pystray GUI when available, else CLI) -> Open Dashboard / Check Server Status / Tail Recent Logs / Quit Servers & Exit.
- Run: cd geiss; npm run build; cd backend-go; go run .  (serves ../dist on :8080). Heavy processes at BelowNormal priority.
- Coordination: identify as [muse-wonder-1.0 in Muse Code in C:\Users\hyper\workspace\bobsaver on laptop]; Edge CDP 9222 checked at runtime (see final report).
- Cron: autopilot loop 82fa7a59 every 15 min (permanent, skips while a run is active).

## Known gaps
- JWildfire/native visualizers (projectm, MilkDrop3, geiss C++, electricsheep) are submodule pointers; not built in this hub session.
- VoC/ is data only (includes credentials.toml - do not commit secrets from it).
- Submodule pointers were already modified/dirty on arrival; not blindly committed.
## Sync state (2026-11-14)
- Root main: ahead 2 (v1.0.42 commits), push blocked - GITHUB_TOKEN invalid (401). Renew via gh auth login.
- geiss main: ahead 2, behind 5 upstream - fetch/merge also blocked by same auth.
- Local branch jules-17743220499720909756-2032f7d7: no diff vs main (already merged); remote dashboard-consolidation branch merged in 32684413.
- Other submodule pointers (JWildfire, MilkDrop3, apophysis-j, electricsheep, projectm) were dirty/detached on arrival - left untouched, not committed.
- npm install: registry reachable but TLS (ERR_SSL_TLSV1_ALERT_PROTOCOL_VERSION) makes fetches crawl (~130s each); frontend build pending node_modules.
- Security: ~/.npmrc holds an npm auth token - rotate it; it surfaced in a local session log.

## Nested submodules (2026-11-14)
- geiss nested aios/bobmani/borg/fwber all initialised and Synchronized (fwber needed --depth 50; full clone fails). borg re-pinned earlier (stale pin). Dashboard merged upstream v1.0.40 + strict single-page; both shutdown route families live.

## 2026-11-16 1.0.43 handoff [muse-wonder-1.0 in Muse Code in C:/Users/hyper/workspace/bobsaver on laptop]
Backend pure Go (no sqlite), bun frontend, root VERSION.md=1.0.43 source of truth. Do NOT run sync.ps1; dirty JWildfire/projectm/aios/fwber left untouched pending owner decisions. See geiss/MANUAL.md.

## 1.0.44 (2026-11-16)
- Workflow consolidation (1.0.43) pushed: geiss 6c40ee5, root a2a3ff3d. This cycle: backup [] fix, shadow warning-line fix, card relocation, suite 62.6s green, backend PID 40668 on :8080 (BelowNormal, session-scoped).
- OWNER-GATED (do not auto-run): aios/fwber telemetry disposition (fwber still dirty), JWildfire UU merge, projectm rebase, AI-branch deletions, sync.ps1. See workflow synthesis in session log.
- Edge CDP 9222: two muse.ai Bobbi threads; no gemini/chatgpt tabs present. Identity: [muse-wonder-1.0 in Muse Code in C:\Users\hyper\workspace\bobsaver on laptop].

## Telemetry stash + fwber advance (2026-11-17)
- aios + fwber telemetry-stub injections preserved as stash@{0} in each repo ('telemetry-stub injection 2026-11-14 (preserved by muse-wonder-1.0 autopilot)'); restore with git -C geiss/<repo> stash pop, or drop after owner review.
- fwber pointer advanced f3417993 -> 55130b326 (fwber lane main, v2.3.108). geiss fd3a9bc, root a5f11c7.

## Conflict triage (2026-11-17)
- projectm: aborted stuck interactive rebase (pick d2831fede onto ba052dcc6, UU vendor/projectm-eval); main restored at d2831fede [ahead1, behind2], vendor/projectm-eval still modified.
- JWildfire: merge of origin/jules-9169863700792038266 into master ABORTED by muse-wonder-1.0: conflicts in HANDOFF.md (union-resolvable) PLUS src/org/jwildfire/create/tina/swing/MainEditorFrame.java + TinaController.java (lane code, not mechanical). Master restored clean at 76e74136. Owner/lane to complete that merge.

## Branch cleanup (2026-11-17)
- Deleted fully-merged (0 unique commits, verified by rev-list) AI branches: root jules-17743220499720909756 + jules-dashboard-consolidation-v1041 (local+remote), geiss jules-4513212691906134133 + jules-ui-improvements-7018479838332640361 + chore/init-core-docs-v1 (local+remote). Both repos now carry only main.

## JWildfire compile root cause (2026-11-17)
- master HEAD has 0 files under src/org/jwildfire/create/tina/base (jules branch: 99). Commit 6d851b50 'sync uncommitted changes' deleted the whole base package + Delphi/ + Denoiser DLLs - looks like an accidental mass-deletion in a sync commit, not a refactor. 28 errors are all in the 6 merged *ControllerFX files referencing tina.base/TinaController. Decision: restore tina/base (+TinaController) from 308e1f8d/6d851b50^ OR drop the 6 ControllerFX files. Compile log: %TEMP%\jwildfire-compile.log.

## JWildfire restore attempt reverted (2026-11-17)
- Restore of tina/base+TinaController from 308e1f8d attempted, compile still failed (mathlib/animate/edit/palette/variation also missing), restore fully reverted - master clean at e2539122.
- TRUE SCOPE: master HEAD src/ has 8 files; branch 308e1f8d src/ has 2137. Master is a skeleton (docs/config); the real code tree lives on the jules branch (and local main ahead-11). Owner decision: promote branch tree to master, or keep master docs-only. Do not piecemeal-restore.

### Addendum (2026-12-08, v1.0.49/v1.0.50) — verification + UI wiring complete
1. **VoC engine claims VERIFIED in-repo** (v1.0.49, c2318826): all 16 engines in `JWildfire/src/org/jwildfire/ca/` exist and compile — CA (Elementary 1D, Conway 2D, Cyclic, Hodgepodge, Turing, 3D CA/Life), ABM (Boids, Physarum), Fluid (LBM D2Q9), Math (Lorenz/Rossler). Confirmed missing: Particle Life, SPH, 3D LBM (D3Q19). OBJ/MTL export partial (PointCloudOBJWriter only). ROADMAP.md/TODO.md now carry evidence-graded status instead of "UNVERIFIED — submodule claim".
2. **VoC Engine Lab UI** (v1.0.50, JWildfire a5706a24, root 2cb6bbef): `org.jwildfire.ca.ui` package — `VoCEngineAdapters` (uniform render contract over grid/3D/ABM/fluid/attractor engines), `VoCEnginePanel` (engine picker + generated parameter forms with labels/tooltips + live preview + Run/Step/Randomize), `VoCEngineFrame` registered in the JWildfire window menu (`WindowPrefs.WINDOW_VOC_ENGINE_LAB`). Gray-Scott gained `setFeedRate`/`setKillRate` for live tuning. Contract tests: `VoCEngineContractTest` (7 tests) in `test/src/org/jwildfire/ca/`.
3. **Real bug found by the new tests**: `TuringPatternEngine.getAverage` used `(x + dx + width) % width` for toroidal wrap — negative index when kernel radius >= grid width (latent `ArrayIndexOutOfBoundsException`; never fired at default sizes). Fixed with `Math.floorMod`. Lesson: the engines were ported with wrap-around math validated only at default sizes — small-grid test sizes are how you find this class of bug.
4. **GRADLE_USER_HOME GOTCHA (root cause of the recurring dist corruption)**: this machine overrides `GRADLE_USER_HOME=C:\Users\hyper\scoop\apps\gradle\current\.gradle`, so `./gradlew` resolves its distribution at `scoop/apps/gradle/current/.gradle/wrapper/dists/gradle-8.8-bin/...` — **NOT** the default `~/.gradle/wrapper/dists`. The v1.0.47 repair (15 jars) went to the default path (pristine); the build still failed because the scoop-side copy was missing **23 lib jars** (gradle-core, groovy, guava, kotlin-stdlib, ivy, jackson, jgit...). Fixed by restoring from `backups/gradle-8.8-bin.zip`. If Gradle ever fails with `NoClassDefFoundError: ModuleRegistry` / "Cannot find JAR 'ant'" / UnknownModuleException, check the GRADLE_USER_HOME-resolved dist path FIRST, and diff its `lib/` against the official zip.
5. Windows gotchas confirmed this cycle: bash `/tmp` is invisible to native python (write temp files under the repo or `%TEMP%`); `read` tool is required before `edit` (bash `sed` reads don't count); `ProcessStartInfo` needs explicit `WorkingDirectory`.

### Addendum (2026-12-08, v1.0.84-v1.0.88) — Engine Lab polish + Particle Life GPU seam
1. **Engine Lab series closed** (tasks #45-#49): fluid metrics overlay (1.0.84), audio-reactive mode (1.0.85), preset gallery generator (1.0.86), Particle Life OpenCL seam (1.0.87, JWildfire `bbe93e0b`), opt-in GPU engine-loop wiring (1.0.88, JWildfire `24b87209`). Full suite at 1.0.88: **180 tests / 0 failures / 5 skipped** (the 5 = GPU-parity assumption guards, see item 2).
2. **OpenCL machine report — read before any future GPU work here**: this machine's NVIDIA stack (`nvopencl64.dll`, CUDA 13.0.98) hard-crashes the JVM with EXCEPTION_ACCESS_VIOLATION at `clSetKernelArg` — uncatchable in Java. `ParticleLifeGpu.availabilityMessage()` therefore probes in a **crash-isolated child JVM** (`ParticleLifeGpuProbe`); parity tests skip honestly and the CPU path is authoritative. GOTCHA: never call `CL.create()` explicitly — LWJGL's `CL` class auto-creates the ICD on class load (`OPENCL_EXPLICIT_INIT` defaults false) and an explicit `create()` always throws "OpenCL has already been created". Also: `org.lwjgl:lwjgl-opencl` publishes **no** natives jars on Maven for any platform (404) — it loads the system OpenCL library; only core `lwjgl::natives-windows` was needed.
3. **Task #49 (v1.0.88)**: `ParticleLifeEngine.step()` gained an opt-in GPU path — `setGpuAcceleration` is probe-gated and never-throws, a denied request leaves the CPU path bit-exact, any CL error mid-run drops back permanently. `VoCEnginePanel` gained a **GPU accel** toggle (Particle Life 2D only, resets on engine switch, denial dialog shows the probe diagnostic). `ParticleLifeGpuWiringTest` (5 contracts) + `ParticleLifeEngine.copyStateFrom` (package-private state snapshot used by the equivalence tests).
4. **Windows toolchain gotchas (new)**: `cmd /c start /belownormal /wait` invoked from git-bash **hangs console runs** (2x 15-minute timeouts this session; the identical suite ran direct via `./gradlew test` in 1m45s) — never use `start` under a bash pipeline; throttle via PowerShell `Start-Process -RedirectStandardOutput` if needed. A hung gate leaves an orphaned test worker holding ~900MB — kill by exact PID (`taskkill //PID <n> //F`; git-bash needs the double-slash escape). `wmic process where processid=` returns empty on this box (deprecated); use PowerShell `Get-CimInstance` with a single-quoted bash string so `$_` survives.
5. **VERSION.md governance gap closed**: root `VERSION.md` is the single version source but was left stale at 1.0.86 by the 1.0.87 close-out. It is now 1.0.88 — bump it in EVERY close-out alongside CHANGELOG.
6. **Repo hygiene done this pass** (per the merge protocol): JWildfire `jules-9169863700792038266` and `master` verified 0 unique commits vs `main` (fully contained — nothing to merge, left in place per retention policy); no `upstream` remote exists on either repo, so upstream fork-sync is N/A (merging wildi75/JWildfire HEAD would be a large deliberate merge — owner decision).

**Next in the queue** (from IDEAS.md): ~~LBM/SPH OpenCL kernels + GPU-vs-CPU benchmarks~~ **LBM 2D DONE v1.0.94 + LBM 3D (D3Q19) DONE v1.0.99** (`LatticeBoltzmannGpu` stream+collide kernels + engine wiring + GPU accel toggle for both 2D engines + GPU-vs-CPU benchmark harness; **v1.0.99**: `LatticeBoltzmann3DGpu` collide/stream/macro kernels mirroring `LatticeBoltzmann3DEngine.step()` exactly (complementary-branch gather — no last-writer arbitration needed, unlike D2Q9) + crash-isolated `LatticeBoltzmann3DGpuProbe` + engine seam + 4 parity/determinism/benchmark tests + GPU accel toggle extended to LBM3D (fixed a latent blind-cast CCE in the toggle dispatch); **SPH kernel DONE v1.0.100** — `SphGpu` density/force/integrate kernels mirroring `SphFluidEngine.step()` exactly (CPU-built CSR neighbor lists in the engine's own walk order: a GPU hash rebuild with atomics would be nondeterministic and break parity + the determinism contract; the O(n) hash build stays CPU-side, the O(n·k) force math is the GPU win) + `SphGpuProbe` crash-isolated smoke + engine seam + 4 parity/determinism/benchmark tests + GPU accel toggle now covers all four engines (Particle Life 2D, LBM 2D, LBM 3D, SPH). All GPU parity suites skip honestly on this machine's broken NVIDIA OpenCL stack — a driver update turns every one of them into live evidence); ~~Easy Movie Maker ML hookup~~ **DONE v1.0.91** (FILM/RIFE file-level frame interpolation: `MovieFrameInterpolation`/`MlFrameInterpolator` + Interpolate Frames... button); Easy Movie Maker audio hookup ~~(SpectrumTimeline -> motion curves)~~ **DONE v1.0.92** (`SpectrumMotionCurves` + Audio to Curves... button); ~~VoC preset format bridge~~ **DONE v1.0.93** (`VoCPresetBridge`: .HPM/.BOI clean-field mappings + VoC import.../export... buttons); ~~engine timeline recorder (frames/WebM)~~ **DONE v1.0.89** (PNG frames + GIF, WebM **DONE v1.0.102** as `WebmEncoder`, an honest ffmpeg wrapper over the `CommandRunner` seam (availability probe with named diagnostic + GIF fallback, failed encodes delete partial output, exit-0-with-no-file is loud; **Export WebM...** button beside the recorder; 7 fake-runner contract tests)); ~~flame/animation OBJ sequences~~ **DONE v1.0.90** (heightfield + point cloud + frame sequences, Ke emission MTL); ~~OpenXR per-eye frame loop~~ **DONE v1.0.95 (headless core)** (`XrFrameLoop` per-eye orchestration + `XrStereoMath` FOV projections + `StereoSbsRenderer` SBS stereo PNG + Stereo SBS... button; runtime-gated remainder: GL binding + swapchain acquisition, needs a headset); Electric Sheep IPFS modernization **DONE v1.0.98 (phases 1+2)** (phase 1 `IpfsCid`/`HttpIpfsTransport`/`IpfsGenomeMirror` read-only verified genome mirror + Fetch genome (IPFS)... button; phase 2 verified `put`/`publish` content-addressed before AND after the hop + `DecentralizedClient` genome/frame exchange (`ipfs:<cid>` payloads resolve through the verified mirror, `submitFrameByCid` sends CID-referenced `result-cid` results, legacy inline paths untouched = daemon-down never takes the client offline) + Publish genome (IPFS)... button; **phase 3 DONE v1.0.101** — `IpfsFrameArchive` verified multi-frame/AV archives: ordered frame sequences as content-addressed blocks + a strict JSON manifest under one manifest CID (every layer verified: frames before+after publish, manifest-then-frames on fetch — a poisoned mirror cannot reorder/swap/substitute silently), Publish frames (IPFS)... / Fetch frames (IPFS)... buttons, 9 contract tests (298 total / 0 failures / 15 skips); the whole IPFS roadmap line is now complete); ~~apophysis-j archive conversion + 3 formula dispositions~~ **DONE v1.0.97** (archive/reference module: `ARCHIVE.md` + README banner; dispositions were settled v1.0.75 — Moebius covered-superset, Secant ingested as `SecantFunc`, Move covered by affine translation; owner-gated remainder: GitHub repo-archive flag); TinaController decomposition **slice 1 DONE v1.0.103** — the field-edit dispatch cluster (9 slider/textfield handlers sharing one guard/write/refresh shape + the palette-`modified` reflection 3x) extracted to `TinaFieldEdits` behind `ViewState`/`Session` seams, controller keeps thin delegations with original signatures, 8 contract tests pin the preserved quirks (palette paths guard flame-only, xform edits need no layer, resets read fresh-model defaults); **slice 2 DONE v1.0.104** (the four editor table models -> `TinaTableModels` over a 22-method `Hooks` seam: plain/final/background row arithmetic, xaos transpose semantics, palette cascade order all test-pinned for the first time; quirks preserved+pin tests: layers edits land on the current layer, UNSET ColorType defaults at render, empty weight input becomes 0); next slices: refresh orchestration, file/mutation dispatch.
