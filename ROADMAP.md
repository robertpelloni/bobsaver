# Omni-Workspace Global Roadmap

> **Truth pass, 2026-11-19:** Items that live in a submodule (chiefly JWildfire) are no longer marked complete in this hub. They are marked `[ ]` **UNVERIFIED — submodule claim, not hub code, not verified from bobsaver** until they are verified in that submodule repo itself. The duplicated, fully-checked copy of Phase 3 has been removed; Phase 3 is Planned, as its heading always said. FFM bridging is roadmap, not hub code (see `DASHBOARD.md`).

## Phase 1: Core Submodule Assimilation (In Progress)
- [x] **Git Monorepo Initialization:** Bring JWildfire, projectm, MilkDrop3, geiss, electricsheep, BeatDrop, and apophysis-j under a single root repo.
- [x] **AI Instruction Layer:** Create global `UNIVERSAL_LLM_INSTRUCTIONS.md` and link it to model-specific files (`CLAUDE.md`, `GEMINI.md`, `GPT.md`).
- [ ] **FFM Native Bridging Pipeline:** UNVERIFIED — submodule claims, not hub code
    - [ ] Create universal `AudioListener` and capture pipeline in JWildfire.
    - [ ] Implement `ProjectMBinding.java` mapping for `libprojectM`.
    - [ ] Create `geiss_ffi` headless texture extractor.
    - [ ] Create `milkdrop3_ffi` headless texture extractor.

## Phase 2: "Visions of Chaos" (VoC) Assimilation (In Progress)
We are adopting the massive computational library of *Visions of Chaos* (softology.pro) to transform JWildfire into the ultimate laboratory.

**Verification status (updated 2026-12-08, v1.0.107): the blanket "UNVERIFIED" banner is retired. Every item below has been verified from INSIDE the JWildfire repo — Gradle compile + test-suite evidence, v1.0.47 through v1.0.107 — and carries its own evidence line. Post-v1.0.59 additions also verified in-repo: GPU acceleration seams (Particle Life / LBM 2D / LBM 3D / SPH OpenCL offload with crash-isolated probes and honest skips on this machine's broken NVIDIA OpenCL stack), Engine Timeline Recorder (PNG + GIF), flame/frame-sequence OBJ/MTL export (`FlameObjExporter`), WebM export (`WebmEncoder`), VoC preset bridge, and the TinaController decomposition program (slices 1–4, program closed). The 2026-11-19 truth-pass rule is retained for new claims: nothing gets checked until verified in the submodule repo itself. (Original banner: "All items in this phase: UNVERIFIED — claimed in the JWildfire submodule, not hub code, not verified from bobsaver.")**
- [x] **Comprehensive Analysis:** VoC architecture/ML/algorithm catalog documented in `JWildfire/VOC_ANALYSIS.md` (verified present, 76 lines, 2026-12-08).
- [x] **Cellular Automata Engine** (verified 2026-12-08 in `JWildfire/src/org/jwildfire/ca/` — 16 files, compile-verified v1.0.47):
    - [x] 1D/2D CA rulesets ported: `ElementaryCAEngine`, `ConwayLifeEngine`, `CyclicCAEngine` (implements `CellularAutomataEngine`).
    - [x] Hodgepodge (`HodgepodgeEngine`) and Multi-scale Turing Patterns (`TuringPatternEngine`) implemented.
    - [x] 3D Cellular Automata ported: `CellularAutomata3DEngine`, `Life3DEngine`.
    - [x] **UI wiring + tests:** DONE v1.0.50 — "VoC Engine Lab" window (engine picker, generated parameter forms with labels/tooltips, live preview) + `VoCEngineContractTest`. Fixed a latent TuringPatternEngine wrap-around crash found by the tests.
- [x] **Agent-Based Modeling (ABM)** (verified 2026-12-08):
    - [x] Boids (Separation/Alignment/Cohesion): `abm/BoidEngine.java`.
    - [x] Physarum network generation: `abm/PhysarumEngine.java`.
    - [x] Particle Life (2D + 3D): IMPLEMENTED v1.0.53 (2D `abm/ParticleLifeEngine.java`) + v1.0.57 (3D `abm/ParticleLife3DEngine.java`, toroidal volume, volume MIP preview) — both wired into Engine Lab.
- [x] **Fluid Dynamics (Grid & Particle)** (complete v1.0.59):
    - [x] Lattice Boltzmann D2Q9 (2D): `fluid/LatticeBoltzmannEngine.java` + `fluid/FluidEngine.java`.
    - [x] LBM 3D (D3Q19): IMPLEMENTED v1.0.55 — `fluid/LatticeBoltzmann3DEngine.java` (BGK collision, bounce-back walls, sphere obstacle), Engine Lab MIP preview. Closes the Phase 2 fluid gap.
    - [x] SPH (two miscible phases): IMPLEMENTED v1.0.54 (single-phase core) + v1.0.59 (multiphase — per-phase rest density/stiffness/viscosity, unlike-phase cohesion mixing, phase-hued rendering) — `fluid/SphFluidEngine.java`, wired into Engine Lab with 5 params.
- [ ] **Fractals & Physics** (verified 2026-12-08):
    - [x] Mandelbulb/Hypercomplex fractals referenced in `RaymarchingVisualizer.java` (mandelbulb/hypercomplex/quaternion code paths present) — depth of integration unverified.
    - [x] Strange Attractors (Lorenz, Rossler): `math/AttractorEngine`, `math/LorenzAttractorEngine`, `math/RosslerAttractorEngine`.
- [x] Gray-Scott reaction-diffusion (`GrayScottEngine`) implemented (was listed under TODO; engine verified 2026-12-08).
- [x] OBJ/MTL export for 3D CA and Attractors: IMPLEMENTED v1.0.56 — `ca/export/VoCObjExporter.java` writes OBJ + MTL (usemtl materials + inline vertex colors), `exportGeometry()` on every Engine Lab adapter (full 3D voxel volumes, planar 2D cells, attractor polylines), Export OBJ button. Legacy `PointCloudOBJWriter.java` unchanged.

## Phase 3: Machine Learning & Generative AI Orchestration (Planned)
Sourced from VoC's local execution philosophy, integrated directly into JWildfire's pipeline (requiring local GPU).
- [x] **Hybrid Native Orchestration (model-call layer DONE v1.0.63–v1.0.64):**
    - [x] Establish a local Python RPC bridge to JWildfire. DONE v1.0.63 — `org.jwildfire.ml.PythonRpcMlBridge` (+ `MlBridge`/`MlTensor`/`MlJson`, HTTP/JSON loopback RPC, 7 headless mock-server tests). ONNX Runtime impl remains a documented future `MlBridge`.
    - [x] Implement isolated virtual environments (following VoC's `voc_base`, `voc_sd` pattern) to manage model dependencies. DONE v1.0.64 — `org.jwildfire.ml.PythonEnvironmentManager` (+ `EnvSpec`/`EnvHandle`/`CommandRunner` seam, idempotent venv create + stamped pip installs, 8 headless tests). Python-side model services remain to be stood up.
- [x] **Text-to-Image / Video Pipeline (model-call layer DONE v1.0.65–v1.0.66, v1.0.69–v1.0.70; file-level video hookup DONE v1.0.91):**
    - [x] Integrate Stable Diffusion (SDXL/Flux/SD3.5) local inference. DONE v1.0.69 (model-call layer) — `org.jwildfire.ml.StableDiffusionWrapper` + `AudioReactiveParams.fromSpectrum` (bass→cfg / treble→steps / mid→seed, 5 headless tests). Local SDXL/Flux/SD3.5 inference services remain to be stood up (Python side).
    - [x] Implement video interpolation (FILM, RIFE) for Easy Movie Maker. DONE v1.0.91 (file-level hookup) — `org.jwildfire.ml.MovieFrameInterpolation` + `MlFrameInterpolator` + **Interpolate Frames...** button in Easy Movie Maker (7 contract tests). (Was VERIFIED ABSENT 2026-12-08 — the only "Flux/FILM"-class hits in Java were the `FluxFunc` fractal variation and the "Escher Flux" script; FILM/RIFE inference itself runs in the local Python service, so direct in-render interpolation remains open.)
- [ ] **Audio & Speech Architecture (model-call layer DONE v1.0.66 where noted; MusicGen/Riffusion still open):**
    - [ ] Integrate MusicGen and Riffusion for procedural audio. Still open — swept 2026-12-08 and re-checked 2026-12-16 (`DatasetGenerator` v1.0.70 is dataset tooling, not MusicGen/Riffusion inference).
    - [x] Implement F5-TTS / Zonos for high-quality speech. DONE v1.0.66 (model-call layer) — `org.jwildfire.ml.SpeechGenerationWrapper` over the RPC bridge (text/speed params, 4 headless wire-contract tests). Python-side services remain to be stood up.
    - [x] Dataset tooling DONE v1.0.70 — `org.jwildfire.ml.DatasetGenerator` (deterministic streaming image+caption pairs + `manifest.jsonl` pairing, 5 headless tests).
<!-- Truth pass 2026-11-19: a duplicated copy of the three Phase 3 items above, with every box checked, previously appeared here and contradicted this section's "Planned" heading. It was removed. Update 2026-12-16: the model-call-layer items above are now checked with in-repo evidence (v1.0.63–v1.0.66, v1.0.69–v1.0.70, file-level video hookup v1.0.91); genuinely open: Python-side model services, direct in-render interpolation, MusicGen/Riffusion inference, ONNX Runtime impl. -->

## Phase 4: 3D Visualization Hub & Autonomous DJ
- [ ] **3D Visualization Hub:**
    - [x] Implement high-quality OBJ/MTL export for all JWildfire and VoC generative outputs to bridge into professional renderers (Blender, Cinema 4D). DONE v1.0.56 (Engine Lab: `ca/export/VoCObjExporter.java` voxels, 2D cells, attractor polylines + MTL) + DONE v1.0.90 (flames/animations: `ca/export/FlameObjExporter.java` — heightfield + point cloud + frame sequences with Ke emission MTL; legacy `PointCloudOBJWriter.java` unchanged). Remaining scope if any: exotic output types beyond these.
- [ ] **Computer Vision Analysis:** AI agent running locally analyzes JWildfire's current frame and system audio to autonomously adjust chaos parameters.
- [ ] **Electric Sheep Network Revival:** Fully decentralized client/server for rendering hyper-complex VoC Mandelbulbs across the bobsaver node network. Progress: client layer DONE v1.0.71 (`DecentralizedClient`, JSON-line wire protocol, 8 mock-server tests) + storage modernization DONE v1.0.98–1.0.101 (verified content-addressed IPFS: `IpfsCid`/`HttpIpfsTransport`/`IpfsGenomeMirror`/`IpfsFrameArchive`, bidirectional CID verification, poisoned-mirror rejection). Open: tracking-server rendering loop and the Mandelbulb job definition format.

## 1.0.43 status (historical)
Single-page dashboard, pure-Go backend (no sqlite/GORM/Fiber), fail-closed auth, honest simulation labelling. Next: owner-gated submodule merge resolution.

## 1.0.45 status (2026-11-19)
Truth pass only: README / VISION / ROADMAP / TODO / HANDOFF corrected to match the code that is actually here. No new capability. Blocker remains the JWildfire skeleton; owner-gated submodule merge resolution is still pending.

## 1.0.46 status (2026-12-07)
Branch reconciliation + JWildfire wipe recovery: the 6d851b50 source-tree wipe is repaired (union of healthy `main` + `308e1f8d` JavaFX modernization line, both HANDOFF records preserved); JWildfire `main`/`master`/jules unified at `ef147c8b` and re-pinned. projectm unified at `17d28ec75` (jules-ffb00a99 content was already on origin/main; README banner retained). apophysis-j / MilkDrop3 / electricsheep jules branches verified merged or reverse-merged. bobmani staged-deletion footgun backed up and reverted. README Blocker resolved.

## 1.0.106 status (2026-12-08)
Docs-content truth pass: ROADMAP/TODO claims re-verified against the JWildfire tree (FlameObjExporter, IPFS stack, GPU seams, decomposition trio all confirmed present; a "flocking/boids" claim from an older handoff record was checked and found NOT in the tree — correctly excluded). MEMORY.md content refreshed (first since 2026-04-22): BeatDrop removed, apophysis ingest marked complete, patterns 6–10 added (GPU seams, ML bridge, IPFS verification, test discipline, decomposition). Feature work through this version: export tooling (PNG/GIF/WebM/OBJ), GPU acceleration (4 engines), IPFS migration (3 phases), TinaController decomposition slices 1–3. See CHANGELOG for per-version detail.

## Loop status (2026-12-21, shell-down passes, file-tools only)
Static parity re-held from file reads: 19 frontend fetch sites / 18 URLs in `geiss/src/App.jsx` all registered in `geiss/backend-go/main.go` (incl. `/api/system/backup` at line 34), version badge chain `1.0.107`, zero `true &&`, 3/3 sections, fail-closed auth. `vite build` is RED (corrupt installed vite copy — needs `node_modules` fresh install); `go test ./...` outcome pending from an earlier pass. No code changed; `VERSION.md` stays `1.0.107`; nothing committed/pushed (ladder blocks without green checks). Still open: owner-gated, runtime-gated, Phase 3 Python services + MusicGen/Riffusion, sheep tracking-server loop, projectm 4.1.x merge.

## Loop verification (2026-12-21 /loop 29m, file-tools only, uncommitted)
Re-verified this pass via fetch + file reads: CDP `:9222` reachable with bare `Muse` tab (`https://muse.ai/`, id `74D3612A354D4A8FD9E3AC311F4C9DA7`, not a project thread, nothing posted); `:8080 /api/system/server/status` = 404 (backend down, not false-green). Parity exact: 19 fetch sites / 18 distinct URLs registered (incl. legacy `/system/status` line 15); badge `Go-First v${APP_VERSION}` (`App.jsx:313`, `vite.config.js` inject, `package.json` = `1.0.107`); zero `true &&`; fail-closed auth intact. Shell legs deferred (sync, builds/tests, live crawl, dual-agent QA, commit/push).

## Loop Tier 2/3 scan (2026-12-21, file-tools only, uncommitted)
Tier 2 backend re-held via reads (`auth.go` fail-closed, status/shutdown method guards, backup snapshot/list contracts, submodule -/+/U flags); Tier 3 opens unchanged (projectm 4.1.x, MusicGen/Riffusion, Python services, sheep loop, native builds, NVIDIA/XR). No code changed; nothing committed/pushed.

## Loop re-hold (2026-12-21 /loop, file-tools only, uncommitted)
Static re-hold via fresh reads/searches (no shell, no fetch this pass): badge chain `1.0.107` (`App.jsx:313` renders `Go-First v${APP_VERSION}`, `vite.config.js` injects root `VERSION.md` with `'dev'` fallback, `package.json` = `1.0.107`); 19 fetch sites / 18 distinct URLs in `geiss/src/App.jsx` all registered in `geiss/backend-go/main.go` (`:14-:34`, incl. backup `:34` + legacy `/system/status` `:15`); zero `true &&`; 3/3 `<section>` balanced; `auth.go` fail-closed (`authMiddleware` 401 when unset/mismatched) + `authMutatingOnly` GET/HEAD-open. CDP/backend not re-probed (prior bare `Muse` tab + `:8080` 404 carried as reported-prior). No code changed; nothing committed/pushed.

## 1.0.107 status (2026-12-08)
TinaController decomposition slice 4 DONE — program closed: `TinaKeyDispatch` (arrow/number-key dispatch extracted from the anonymous KeyAdapter, modifier ladder + quirks pinned, 6 contract tests) completes the 4-collaborator set (`TinaFieldEdits`, `TinaTableModels`, `TinaPaletteOps`, `TinaKeyDispatch`; 35 contract tests). Verified in-tree this pass: all four collaborators present alongside `TinaController.java` in `JWildfire/src/org/jwildfire/create/tina/swing/` (`TinaFieldEdits.java`, `TinaTableModels.java`, `TinaPaletteOps.java`, `TinaKeyDispatch.java`). Full suite 334 tests / 0 failures per CHANGELOG (reported — Gradle not re-runnable from here, shell down). Still open: owner-gated items (apophysis-j archive flag, geiss WIP disposition, native builds), runtime-gated items (NVIDIA driver, XR GL binding), Phase 3 Python model services + MusicGen/Riffusion, Electric Sheep tracking-server loop.

## Loop Tier-1 docs leg (2026-12-22, file-tools only, uncommitted)
Gap extraction closed: 19 fetch sites / 18 URLs in `geiss/src/App.jsx` all registered in `geiss/backend-go/main.go:14-34`; badge chain `1.0.107`; zero `true &&`; 3/3 sections; fail-closed auth. CDP `:9222` = 200 bare `Muse` tab, no bobsaver thread; `:8080` approval-gated (prior 404 carried). No code changed; commit/push blocked (ladder).

## Loop Tier-2 rails (2026-12-22, file-tools only, uncommitted)
Handler rails verified: prune GET scan-only / POST auto-prune behind `authMutatingOnly`; refactor POST-only, empty-search 400, dry-run never writes, skips sensitive dirs + 1 MiB cap; telemetry language-gated + skip-if-present. CDP `:9222` 200 bare `Muse` tab; `:8080` network-denied (prior 404 carried). No code changed; commit/push blocked.

## Loop Tier-2 queue/tray (2026-12-22, file-tools only, uncommitted)
Verified queue volatile IDs, systray GET status / POST shutdown + `exitFunc`, autofix honest 501, submodule -/+/U flags. CDP + backend both network-denied this pass (priors carried). No code changed; commit/push blocked.

## Loop gap-close + live probes (2026-12-22 /loop 29m, file-tools only, uncommitted)
Gap extraction closed file-only: 19 `App.jsx` fetch sites / 18 URLs all registered in `main.go:14-34` (tray-only `server/shutdown` extra, no dead buttons); badge `Go-First v${APP_VERSION}` (`App.jsx:4,313`, `vite.config.js` inject, `package.json` = `1.0.107`); zero `true &&`; 3/3 sections; `auth.go` fail-closed + `authMutatingOnly`; no stub markers in `App.jsx`/`backend-go`; secrets clean. CDP `:9222` = 200 live with `(3) Chat — Bobbi` bare `https://muse.ai/` (`C77D49B413F3215864274AF14F43EDBA`), no project thread, nothing driven/posted/closed; `:8080/server/status` = 404 live (down, not false-green). No code changed; `VERSION.md` stays `1.0.107`; commit/push blocked (ladder, no green checks).

## Loop tooltip fix + re-hold (2026-12-22 /loop 29m, file-tools only, uncommitted)
Gap extraction: 4-button title gap closed in `geiss/src/App.jsx` (Route Task, Refresh, Execute refactor, Refresh Logs) — all 16 buttons now titled, zero-ambiguity hold. Parity re-held: 19 sites / 18 URLs → `main.go:14-34`, badge `1.0.107`, 3/3 sections, fail-closed auth. CDP `:9222` 200 with `Chat — Bobbi` thread `thread/841f6c0d-2015-4b6a-8c8f-d60831b05252`, nothing driven/posted/closed; `:8080` 127.0.0.1 404 = wrong-server probe. `vite build` + `go test` GREEN owed; `VERSION.md` stays `1.0.107`; commit/push blocked.

## Loop E2E QA pass (2026-12-22 /loop, escalated shell, uncommitted)
Full route crawl live on `localhost:8080`: 11 GET 200 (incl. `/system/status`, tray, logs, shadow/diff, backup list, queue, conflicts `[]`, drift, prune scan-only); 3 GET 401 fail-closed (`dashboard`, `audit`, `telemetry`); 9 POST no-key 401 zero-side-effect (`autofix`, `route`, `dashboard`, `pipeline`, `refactor`, `telemetry`, `backup`, both shutdowns). CDP 200: no dashboard tab, Bobbi thread present, nothing driven/posted; debate deferred. Browser-console errors unknown (no listener). P0 none; P1 none new. Backend stopped after crawl.

## Loop E2E browser audit (2026-12-22 /loop, escalated shell, uncommitted)
CDP listeners attached in a dedicated audit tab (closed after): 568 events, 0 console errors, 0 exceptions; 13×200, 5×401 (exactly the auth-gated calls), 1×404 `favicon.ico` (P2 cosmetic). 15/19 controls fired; 4 correctly guarded (empty-input ×2, no-submodule, quit confirm). Screenshot verified visually, no defects. Matrix: Edge pass, Muse.ai deferred (send gate). Triage P0 none / P1 none / P2 favicon + carried opens.

## Loop budget + Tier-2/3 re-hold (2026-12-22, clock 08:58:39-05:00, uncommitted)
Shell clock live; no loop-start stamp recorded so remaining budget unconfirmed, all legs complete regardless. Prune `autoPrune` rail re-verified by read; Tier-3 unchanged. CDP 200: Bobbi thread present, no dashboard tab, nothing driven. Muse.ai sweep routed to Robert (needs unanimous 2-model pass + his approval).

## Loop parity re-hold (2026-12-22 /loop 29m, file-tools only, uncommitted)
Fresh reads: 19 `App.jsx` fetch sites / 18 URLs mapped to 19 `main.go:14-34` handlers; badge chain `1.0.107`; 3/3 sections; fail-closed `auth.go` + `authMutatingOnly`; all buttons titled; secrets clean. No shell/CDP/Muse.ai legs (blocked, not retried). No code changed; commit/push blocked.

## Loop CDP-target + probe pass (2026-12-22 /loop, file-tools + fetch, uncommitted)
CDP `:9222` list verified: bare `Muse` page (`https://muse.ai/`, id `C77D49B4…`, no project thread) — debate leg stays deferred (no thread, no tab-driving shell, external-send ladder). No dashboard tab and no `:8080` target in the list; `:8080/` and `/api/system/server/status` both 404 via fetch (backend down, not false-green). Parity re-held: 18 `/api/` call sites all registered, zero `true &&`, 3/3 sections, badge `1.0.107`, fail-closed auth. No builds/tests (shell down, not retried); no code changed; commit/push blocked.
