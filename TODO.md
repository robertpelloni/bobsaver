# Omni-Workspace Global TODO

> **Truth pass, 2026-11-19:** This list previously marked nearly every Visions of Chaos / FFM / ML item complete. Those items, if they exist at all, live in the **JWildfire submodule — not in this hub — and are UNVERIFIED from bobsaver**. They are unchecked below until verified in that repo itself. Only hub/dashboard work verified in this repo's own handoff record stays checked. Duplicate Phase 3 scaffolding entries have been de-duplicated.
>
> **Update, 2026-12-07:** The JWildfire skeleton blocker is resolved — full source tree recovered at `ef147c8b` (see CHANGELOG 1.0.46). The VoC engine files listed below (org.jwildfire.ca: Gray-Scott, Turing, Boids, Physarum, attractors, 3D CA) do exist in the recovered tree, but remain unchecked pending verification from inside the JWildfire repo.
>
> The original preamble — "tasks for AI agents to execute autonomously without pausing" — is **withdrawn**. Owner-gated items (submodule merges, re-pins, sync.ps1) must not be auto-run.


## Immediate Tasks (Current Sprint)
- [x] **Git Synchronization Scripts:**
    - Create a robust `scripts/sync_all.py` (or PowerShell) to traverse `apophysis-j`, `BeatDrop`, `electricsheep`, `geiss`, `MilkDrop3`, `projectm` and merge `robertpelloni` AI branches automatically.
    - *Result:* Successfully merged AI feature branches in BeatDrop and projectm using `-X theirs`.
- [x] **LLM Instruction Normalization:**
    - Rewrite `CLAUDE.md`, `GEMINI.md`, `GPT.md`, and `copilot-instructions.md` in all repos to contain ONLY the single line: `> PLEASE READ docs/UNIVERSAL_LLM_INSTRUCTIONS.md`. Remove redundancy.
- [x] **Visions of Chaos - Comprehensive Analysis:** VERIFIED 2026-12-08 in JWildfire repo — `VOC_ANALYSIS.md` exists (76 lines), `INTEGRATION_PLAN.md` present.
- [x] **Visions of Chaos - Cellular Automata Scaffold:** VERIFIED 2026-12-08 — `org.jwildfire.ca` package with `CellularAutomataEngine` interface, `ElementaryCAEngine` (1D), `ConwayLifeEngine` (2D) exist and compile.
- [x] **Visions of Chaos - Complex CA:** VERIFIED 2026-12-08 — `HodgepodgeEngine`, `CyclicCAEngine`, `TuringPatternEngine` all exist and compile.
- [x] **Visions of Chaos - 3D CA:** VERIFIED 2026-12-08 — `CellularAutomata3DEngine`, `Life3DEngine` exist and compile.
- [x] **Visions of Chaos - Physarum:** VERIFIED 2026-12-08 — `abm/PhysarumEngine.java` exists and compiles.
- [x] **Visions of Chaos - Strange Attractors:** VERIFIED 2026-12-08 — `math/AttractorEngine`, `LorenzAttractorEngine`, `RosslerAttractorEngine` exist and compile.
- [x] **Visions of Chaos - Reaction Diffusion:** VERIFIED 2026-12-08 — `GrayScottEngine.java` exists and compiles.
- [x] **Visions of Chaos - Boids:** VERIFIED 2026-12-08 — `abm/BoidEngine.java` exists and compiles.
- [x] **Visions of Chaos - 3D Hub:** DONE v1.0.56 — OBJ/MTL export shipped: `ca/export/VoCObjExporter.java` writes OBJ + MTL for 3D CA voxels, 2D cells and attractor polylines; Export OBJ button in Engine Lab. (Phase 4's broader "all generative outputs" scope tracked in ROADMAP.)
- [x] **FFM Native Bridge Implementation (Geiss):** DONE v1.0.68 — `org.jwildfire.visualizer.geiss.GeissBinding` (Java 21 FFM) + `native/jw_geiss_bridge.cpp` (extern C init/frame-capture stub, stable `jw_geiss_*` ABI); 3 tests incl. g++ compile-and-call smoke. `geiss/main.cpp` is a Win32 screensaver (~9.5k lines), not a library — the stub is the endpoint layer its render core plugs into later; the owner-gated geiss tree untouched. (Was "UNVERIFIED — submodule claim, not hub code".)
    - [x] Examine `geiss/main.cpp` or equivalent entry point. DONE v1.0.68 (read-only examination).
    - [x] Expose `extern "C"` rendering functions for initialization and frame capture. DONE v1.0.68 (`jw_geiss_init`/`jw_geiss_capture` in `native/jw_geiss_bridge.cpp`).
    - [x] Create `GeissBinding.java` in `JWildfire/src/org/jwildfire/visualizer/geiss/`. DONE v1.0.68.

## Short Term tasks
- [x] **VoC Engine UI Wiring:** DONE v1.0.50 — `VoCEngineFrame`/`VoCEnginePanel`/`VoCEngineAdapters` in `org.jwildfire.ca.ui`, registered in the window menu as "VoC Engine Lab". Engine picker, generated parameter forms (labels + tooltips), live preview, Run/Step/Randomize. Contract tests added (`VoCEngineContractTest`). Fixed TuringPatternEngine toroidal-wrap AIOOBE found by the tests. *Remaining niceties: none open from the v1.0.50 list — ~~preset save/load~~ DONE v1.0.51, ~~full 3D volume rendering~~ DONE v1.0.52 (MIP).*

- [x] Update `README.md` in root to point to the new `VISION.md` and `DASHBOARD.md`.
- [x] Connect the new `AudioListener` Pub/Sub model in JWildfire to the existing Swing-based Music Visualizer to ensure backward compatibility during the JavaFX rewrite. DONE v1.0.61 — `GLFWVisualizerRunner` implements `AudioListener` (push + cached buffers, null-guard), same contract as the JavaFX controller; 3 headless dispatch tests.
- [x] **Visions of Chaos - 3D LBM:** IMPLEMENTED v1.0.55 — `fluid/LatticeBoltzmann3DEngine.java` (D3Q19, BGK collision, bounce-back walls, sphere obstacle), Engine Lab volume MIP preview. (Was "VERIFIED MISSING": `LatticeBoltzmannEngine.java` is D2Q9-only.)
- [x] Extract the local FFT processing code from `AudioCapture.java` into a standalone modular service (`create/tina/audio/AudioSpectrumService.java`, v1.0.60) so that it can be applied to recorded `.wav`/`.mp3` files (for `Easy Movie Maker`), not just live microphone inputs. `AudioCapture` delegates to it; `SpectrumTimeline` carries frame timing.

## Backlog / Needs Refactoring
- [x] Re-examine the `JWildfire/src/org/jwildfire/transform/` package. Prepare it for the mass ingestion of `apophysis-j` fractal formulas. Create a mapping document to identify which formulas exist in both, and which are unique to Apophysis. DONE v1.0.62 — `APOPHYSIS_MAPPING.md` (JWildfire root): 38/41 formulas exact-name shared; 3 near-covered (Moebius↔mobius family, Secant↔secant2, Move↔affine/shift); framing corrected (formulas live in `create/tina/variation/`, `transform` is image ops; registration point `VariationFuncList.java`).
- [ ] The `projectm` submodule's upstream has released version 4.1.x. Evaluate merging the `origin/v4.1.x` branch into `master` to gain the new `projectm_pcm_add_float` optimizations. (Evaluated, huge merge conflicts, aborted for now to keep focus on VoC and JavaFX.)
- [x] **FFM Native Bridge Implementation (MilkDrop3):** DONE v1.0.67 — `org.jwildfire.ffm.MilkDropBinding` (Java 21 FFM) + `native/jw_md_bridge.cpp` (extern C headless stub, stable `jw_md_*` ABI); 3 tests incl. a real g++ compile-and-call smoke. Note: the MilkDrop3 workspace holds no engine C++ (docs + Python) — the stub is the endpoint layer a future engine plugs into. (Was "UNVERIFIED — submodule claim, not hub code".)
    - [x] Create `MilkDropBinding.java` via Java 21 FFM. DONE v1.0.67.
    - [x] Create native C++ stub `jw_md_bridge.cpp` to expose headless endpoints. DONE v1.0.67 (build instructions in file header).
- [x] **ML Orchestration Scaffolding (Phase 3):** DONE v1.0.63–1.0.66 — hub code landed in `org.jwildfire.ml` (RPC bridge + venv manager + FILM/RIFE and F5-TTS/Zonos wrappers); the Python-side model services remain to be stood up. (Was "UNVERIFIED — submodule claim, not hub code (greenfield — VERIFIED ABSENT 2026-12-08)".)
    - [x] Implement `PythonRPCBridge.java` to act as the communication layer with local Python virtual environments running Stable Diffusion / Audio generative tasks. DONE v1.0.63 — implemented as `org.jwildfire.ml.PythonRpcMlBridge` (plus `MlBridge`/`MlTensor`/`MlJson`): HTTP/JSON loopback RPC, 7 headless mock-server tests. ONNX Runtime impl left as a documented future `MlBridge`.
    - [x] Implement Python virtual environment manager (`PythonEnvironmentManager.java`) to handle the setup and lifecycle of `voc_base`, `voc_sd` environments from Java. DONE v1.0.64 — `org.jwildfire.ml.PythonEnvironmentManager` (+ `EnvSpec`/`EnvHandle`/`CommandRunner` seam): idempotent venv create + stamped pip installs, phantom-creation check, 8 headless tests.
<!-- Truth pass 2026-11-19: an exact duplicate of this block appeared again below; removed. 2026-12-08: the second near-duplicate block (PythonEnvironmentManager) merged here. -->

- [x] **Visions of Chaos - Particle Life (3D):** IMPLEMENTED v1.0.57 — `abm/ParticleLife3DEngine.java` (asymmetric attraction matrix in a toroidal volume, all-axis true-modulo wrap + velocity caps), Engine Lab volume MIP preview + particle-cloud OBJ export.

- [x] **Visions of Chaos - Smoothed Particle Hydrodynamics (SPH):** IMPLEMENTED v1.0.54 (single-phase core) + v1.0.59 (multiphase: two miscible fluids with per-phase properties and cohesion mixing) — `fluid/SphFluidEngine.java`, Engine Lab entry.

- [x] **Video Interpolation Pipeline (Phase 3):** DONE v1.0.65 (model-call layer) — FILM/RIFE integration via `org.jwildfire.ml.VideoInterpolationWrapper`. (Was "UNVERIFIED — submodule claim, not hub code".) *Follow-up DONE v1.0.91 (file-level hookup):* `org.jwildfire.ml.MovieFrameInterpolation` (PNG-sequence -> interpolated sequence: exact contract n + (n-1)*factor frames at alphas j/(factor+1); failed runs leave no half-sequence) + `MlFrameInterpolator` (ARGB <-> [3,H,W] channel-first tensors over FILM/RIFE, honest "frame interpolation unavailable" diagnostics — never fake frames) + **Interpolate Frames...** button in Easy Movie Maker; 7 contract tests. *Direct in-render frame interpolation remains open.*
    - [x] Integrate local video interpolation tools (FILM, RIFE) by creating `VideoInterpolationWrapper.java` using the `PythonEnvironmentManager` and `PythonRPCBridge` scaffolding to support Easy Movie Maker. DONE v1.0.65 — `org.jwildfire.ml.VideoInterpolationWrapper` over the RPC bridge (params-aware infer, packed [2,...] frame pair + alpha); 4 headless wire-contract tests. File-level Easy Movie Maker hookup DONE v1.0.91 (see above: `MovieFrameInterpolation`/`MlFrameInterpolator` + Interpolate Frames... button).

- [x] **Audio & Speech Architecture (Phase 3):** DONE v1.0.66 (model-call layer) — F5-TTS/Zonos integration via `org.jwildfire.ml.SpeechGenerationWrapper`. (Was "UNVERIFIED — submodule claim, not hub code".)
    - [x] Implement `SpeechGenerationWrapper.java` using `PythonEnvironmentManager` and `PythonRPCBridge` to interface with F5-TTS/Zonos. DONE v1.0.66 — `org.jwildfire.ml.SpeechGenerationWrapper` over the RPC bridge (text/speed params on the widened `Map<String,?>` channel); 4 headless wire-contract tests.

- [x] **Electric Sheep Network Revival (Phase 4):** DONE v1.0.71 (client layer) — `org.jwildfire.electricsheep.DecentralizedClient`: NIO socket job polling + frame result submission with a line-delimited JSON protocol; 8 headless mock-server tests. (Was "UNVERIFIED — submodule claim, not hub code".) *Follow-up: tracking server side + fractal job definition format.*
    - [x] Implement `DecentralizedClient.java` to handle NIO socket connections, polling for fractal rendering jobs, and submitting finished frame results to the tracking server. DONE v1.0.71.

- [x] **Advanced ML Features (Phase 3):** DONE v1.0.69–1.0.70 — audio-reactive StableDiffusionWrapper + DatasetGenerator shipped in `org.jwildfire.ml`. (Was "UNVERIFIED — submodule claim, not hub code (greenfield)".)
    - [x] Extend `StableDiffusionWrapper.java` to support "Real-time Latent Space Audio Reactivity" using FFT spectrum arrays to perturb generation parameters. DONE v1.0.69 — truth note: the class was verified absent, so `org.jwildfire.ml.StableDiffusionWrapper` was CREATED and extended together; `AudioReactiveParams.fromSpectrum` maps bass→cfg / treble→steps / mid→seed deterministically; 5 headless tests.
    - [x] Implement `DatasetGenerator.java` to procedurally generate massive datasets of synthetic images and captions for fine-tuning custom SDXL/Flux LoRAs. DONE v1.0.70 — `org.jwildfire.ml.DatasetGenerator`: deterministic streaming image+caption pair generation with `manifest.jsonl` pairing; 5 headless tests (byte-identical reproducibility, pairing, validation).

- [x] **UI/UX Enhancements:** OpenXR prototype DONE v1.0.72.
    - [x] Build an OpenXR bridge prototype (`OpenXRBridge.java`) to render 3D elements (Mandelbulbs, 3D CA) natively in VR/XR headsets via LWJGL. DONE v1.0.72 — `org.jwildfire.visualizer.xr.OpenXRBridge`: instance/system lifecycle + stereo view config via LWJGL OpenXR 3.3.3, graceful no-headset degradation (5 tests). *Follow-up: per-eye frame loop (session/swapchain/XR_KHR_opengl_enable) to feed engine frames to the compositor.* **Per-eye frame loop DONE (headless core) v1.0.95** — `XrFrameLoop` (wait/begin/locate/acquire/render/release/end/submit orchestration over seams mapping 1:1 to the runtime calls; begun-frames-always-end failure contract), `XrStereoMath` (OpenXR FOV-angle asymmetric-frustum projections + IPD eye placement), `StereoSbsRenderer` (engine geometry -> side-by-side stereo PNG with real horizontal parallax) + **Stereo SBS...** Engine Lab button. 21 new contract tests. *Remaining runtime-gated: GL graphics binding + swapchain image acquisition (`XR_KHR_opengl_enable`), needs a headset + GL context, plugs in behind `XrFrameLoop.FrameSession` unchanged.*

- [x] **Dashboard (1.0.42):** consolidate all backend routes onto one value-ordered page; fix backend build (drop dead sqlite) and register pipeline/refactor/server routes so tray quit works.
- [ ] Build/run native submodules (projectm/MilkDrop3/geiss C++) and JWildfire hub; verify FFM bindings end-to-end. *Verified non-gated parts (2026-12-08, v1.0.73): JWildfire hub builds and assembles end-to-end (shadowJar `JWildfire-9.03-SNAPSHOT-all.jar`, all new packages included); FFM bindings verified end-to-end via g++ compile-and-call smokes (v1.0.67 MilkDrop, v1.0.68 Geiss). REMAINING (owner-gated): building/running the native submodule trees (projectm/MilkDrop3/geiss C++) — those working trees hold intentionally-dirty WIP and are not to be touched without the owner.*
- [ ] Add auth to read-only-but-sensitive scans if backend is ever exposed beyond localhost.

- [x] 1.0.43 synthesis: fail-closed auth, contract fixes, honest automation, unified shutdown, version/docs truth (see geiss/MANUAL.md). Open owner decisions: aios/fwber telemetry disposition, JWildfire/projectm merge/rebase resolution (do not run sync.ps1).

## Current Program Status (2026-12-08, v1.0.105)
- [x] **Export tooling program:** DONE — PNG frames + GIF (v1.0.89), flame/frame-sequence OBJ/MTL (v1.0.90), WebM via honest ffmpeg wrapper (v1.0.102).
- [x] **GPU acceleration program:** DONE (opt-in seams + permanent CPU fallback) — Particle Life, LBM 2D, LBM 3D, SPH OpenCL offload (v1.0.94–1.0.100). Parity suites skip honestly on this machine's broken NVIDIA OpenCL stack; a driver update activates them.
- [x] **IPFS migration program (Electric Sheep):** DONE all 3 phases (v1.0.98–1.0.101) — verified content-addressed storage with poisoned-mirror rejection.
- [x] **TinaController decomposition program:** DONE slices 1–4 (v1.0.103–1.0.107: `TinaFieldEdits`, `TinaTableModels`, `TinaPaletteOps`, `TinaKeyDispatch`) — 35 contract tests over previously-untestable editor logic. Program closed; undo-flow orchestration judged below the value threshold.
- [x] **Docs-content truth pass:** DONE v1.0.105 — ROADMAP claims re-verified in-repo (FlameObjExporter / IPFS / GPU seams / decomposition confirmed; a stale "flocking/boids" handoff claim checked and correctly excluded), MEMORY.md refreshed (first since 2026-04-22), VISION truth-pass header updated.
- [ ] **Owner-gated:** apophysis-j GitHub archive flag; geiss nested WIP disposition; native submodule builds (projectm/MilkDrop3/geiss C++).
- [ ] **Runtime-gated:** NVIDIA driver update (activates GPU parity suites + benchmarks); OpenXR GL binding + swapchain (needs a headset).
