# [PROJECT_MEMORY]

# Omni-Workspace (Bobsaver Monorepo) Memory & Architectural Analysis

> **Content refresh 2026-12-08 (v1.0.105):** this file had been stale since 2026-04-22. All patterns below re-verified against the source tree this date. BeatDrop removed (upstream repo deleted). Apophysis ingest is complete. Claims kept to what exists in-repo.

## Overview
The Bobsaver project is a multi-module monorepo built around **JWildfire** as the central hub. The vision is to transform JWildfire from a fractal flame editor into a universal laboratory for generative art, physics simulation, artificial life, and machine learning visualization.

This is achieved through the **"Visions of Chaos" (VoC) Assimilation Strategy** (features, algorithms and models from Softology's VoC ported into JWildfire's Java architecture) and **Hybrid Native Orchestration** (external native C/C++ visualizers bridged via the Java 21 FFM API).

## Repository Structure (Submodules)
- **JWildfire**: The central Java hub (Swing UI of record; a JavaFX modernization line exists in history but Swing is where the editor lives today).
- **apophysis-j**: Original Java port of Apophysis. Formula ingest into JWildfire is **complete (41/41)**; the repo is kept as an archive/reference module (`ARCHIVE.md`, `APOPHYSIS_MAPPING.md`).
- **projectm**: C++ cross-platform MilkDrop implementation. FFM bridge endpoint exists (`ProjectMBinding`).
- **MilkDrop3**: Direct X successor. FFM bridge endpoint exists (`MilkDropBinding` + `native/jw_md_bridge.cpp` stub). Workspace holds docs + Python only — no engine C++.
- **geiss**: Classic Geiss visualizer. FFM bridge endpoint exists (`GeissBinding` + `native/jw_geiss_bridge.cpp` stub). `main.cpp` is a Win32 screensaver (~9.5k lines), not a library; nested aios/fwber WIP is owner-gated (read-only rule).
- **electricsheep**: Distributed fractal rendering client — revived via `DecentralizedClient` (JSON-line wire protocol) and a verified IPFS storage layer (see pattern 8).
- (BeatDrop: dropped — upstream remote deleted.)

## Core Architectural Patterns

### 1. Hybrid Native Orchestration (Java FFM Bridge)
Legacy C++ visualizers are bridged without JNI/JNA overhead via the **Java 21 FFM API**.
- **Pattern**: one `XYZBinding.java` per engine (`MilkDropBinding`, `GeissBinding`), using `Linker.nativeLinker()` + `SymbolLookup` over stable `extern "C"` ABIs (`jw_md_*`, `jw_geiss_*`).
- **Degradation contract**: missing/failed natives raise `NativeBridgeException` with a named diagnostic — the app never crashes and never fakes frames.
- **Reality check**: the bindings are endpoint stubs today (compile-and-call smoke tested via g++); real engine cores plug in behind the same ABI. Building the native trees is owner-gated (dirty WIP).

### 2. Audio Pipeline (Pub/Sub)
Audio drives reactive parameters across visualizers.
- `AudioSpectrumService` (v1.0.60) owns FFT extraction (factored out of `AudioCapture`) so recorded `.wav`/`.mp3` files work like live input.
- `AudioCapture` manages the hardware stream and delegates; visualizers implement `AudioListener` and receive PCM + spectrum broadcasts.
- `SpectrumTimeline` carries frame timing; `SpectrumMotionCurves` (v1.0.92) turns spectra into Easy Movie Maker motion curves ("Audio to Curves...").

### 3. Visions of Chaos (VoC) Integration Framework
VoC engines are rebuilt inside `JWildfire/src/org/jwildfire/ca/` (~20 engine classes/interfaces as of v1.0.105): CA (1D/2D/3D: Elementary, Conway, Cyclic, Hodgepodge, Turing, Gray-Scott), ABM (Boids, Physarum, Particle Life 2D+3D), fluid (LBM D2Q9 + D3Q19, SPH single- and multi-phase), math (Lorenz/Rossler attractors).
- **Design rule**: engines are UI-decoupled — `step()`/`tick()` + raw state arrays, rendered by whatever surface.
- **Engine Lab**: `VoCEngineAdapters` gives a uniform render contract over heterogeneous engine APIs; `VoCEnginePanel` supplies the picker, generated parameter forms (labels + tooltips), ~30fps preview, presets (28 curated), timeline recording, OBJ/MTL/WebM export buttons, param search, share codes, false-color heatmap + fluid metrics overlay, audio-reactive mode.
- **Determinism contract**: engines seed from `java.util.Random`; accelerated paths must reproduce CPU results within tolerance.

### 4. 3D / Media Export Hub
JWildfire generates geometry and video for external renderers (Blender, Cinema 4D):
- `VoCObjExporter` + `ObjGeometry`: OBJ + MTL (usemtl + inline vertex colors) for 3D CA voxels, 2D cells, attractor polylines.
- `FlameObjExporter`: flame/frame-sequence OBJ/MTL (heightfield + point cloud + frame sequences, Ke emission materials).
- `EngineTimelineRecorder`: numbered PNG frames + pure-Java animated GIF.
- `WebmEncoder` (v1.0.102): honest ffmpeg wrapper over the `CommandRunner` seam — availability probe with named diagnostic (GIF stays the no-dependency fallback), failed encodes **delete partial output**, exit-0-with-no-file is a named error.

### 5. Fractal Variation Extensibility
Variations extend `VariationFunc` and implement `transform` on `XYZPoint`. **Apophysis-J ingest is complete (41/41 formulas)** — dispositions: Moebius covered-superset, Secant ported as `SecantFunc`, Move covered by affine translation (`APOPHYSIS_MAPPING.md`). Registration point: `VariationFuncList`.

### 6. GPU Acceleration (OpenCL seams)
The CPU remains authoritative; GPU paths are opt-in offload with permanent CPU fallback.
- **Seams mirror `step()` math exactly** (`ParticleLifeGpu`, `LatticeBoltzmannGpu`, `LatticeBoltzmann3DGpu`, `SphGpu`) for CPU/GPU parity within 1e-3.
- **Determinism trap**: GPU atomics break determinism — neighbor structure is built CPU-side (CSR lists in the engine's own walk order) and uploaded; only the O(n·k) force math runs on GPU.
- **Crash-isolated probes** (`*GpuProbe`, child JVM): this machine's NVIDIA OpenCL stack segfaults the JVM at `clSetKernelArg` — uncatchable in Java, so availability is probed in a disposable child process. All GPU parity suites skip honestly (`Assumptions`) until the driver is fixed.

### 7. ML Bridge (`org.jwildfire.ml`)
Local-model orchestration over a loopback RPC (no cloud APIs):
- `MlBridge` interface + `PythonRpcMlBridge` (HTTP/JSON), `MlJson` (hand-rolled JSON, no new deps), `PythonEnvironmentManager` (venv lifecycle: `voc_base`, `voc_sd`), `CommandRunner` seam (injectable — the same seam `WebmEncoder` uses).
- Wrappers: `VideoInterpolationWrapper` (FILM/RIFE), `SpeechGenerationWrapper` (F5-TTS/Zonos), `StableDiffusionWrapper` + `AudioReactiveParams` (FFT → cfg/steps/seed), `DatasetGenerator` (deterministic image+caption streams).
- **Degradation contract**: bridge failure = loud named error, never fake output.

### 8. Verified Content-Addressed Storage (IPFS, Electric Sheep)
`IpfsCid`, `HttpIpfsTransport`, `IpfsGenomeMirror` (read-only verified mirror), `IpfsFrameArchive` (ordered frame blocks + strict JSON manifest under one manifest CID).
- **Verification at every hop**: CID checks before AND after publish; fetch verifies frames before + after manifest resolution — a poisoned mirror cannot reorder/swap/substitute silently.
- Legacy inline paths stay untouched so daemon-down never takes the client offline.

### 9. Test & Quality Discipline
- Contract tests with fakes at every seam (`FakeRunner`, `FakeHooks` records); golden tolerant tests for renders; ~328-test Gradle suite is the release gate (Java LSP is non-functional here — Gradle is the truth).
- **Preserved-quirk pinning**: behavior-identical refactors pin surprising original behavior (guard asymmetries, row-vs-current-layer writes, cascade orderings) so nothing gets "fixed" silently.
- Crash-isolated child-process probes for uncatchable native failures.

### 10. Controller Decomposition (in progress)
`TinaController` (~7,100 lines) is being sliced into testable collaborators behind narrow seams (`ViewState`/`Session`/`Hooks`), delegating with original signatures so generated call sites stay untouched:
- `TinaFieldEdits` (field-edit dispatch), `TinaTableModels` (4 editor tables), `TinaPaletteOps` (palette/file dispatch) — slices 1–3 done (v1.0.103–105). Remaining candidates: mouse/key interaction handlers, undo flow.

## Development Rules & AI Coordination
- **`UNIVERSAL_LLM_INSTRUCTIONS.md`**: all submodules link to this central file for consistent agent behavior.
- **Documentation first**: `TODO.md`, `ROADMAP.md`, `CHANGELOG.md`, `VERSION.md`, `HANDOFF.md` updated before concluding a sprint; version string lives only in `VERSION.md`.
- **Truth discipline**: nothing gets marked done until verified in the submodule repo itself (2026-11-19 truth-pass rule); "VERIFIED ABSENT" sweeps are recorded as evidence.
- **No build artifacts** committed; incremental commits with the version number in the message.
- **Owner-gated trees are read-only**: geiss nested WIP, native submodule builds, sync.ps1-style automation must not be auto-run.

## Short-Term Trajectory
1. Finish the TinaController decomposition (interaction handlers / undo flow) or close it at diminishing returns.
2. Docs governance: keep the truth-pass freshness of VISION/ROADMAP/TODO/MEMORY (this refresh is that pass).
3. Owner-gated: apophysis-j GitHub archive flag, geiss WIP disposition, native submodule builds.
4. Runtime-gated: NVIDIA driver update (unlocks the GPU parity suites + benchmarks), OpenXR GL binding (needs a headset).
5. Phase 3 Python model services (Stable Diffusion, MusicGen, TTS) behind the existing `MlBridge` RPC remain greenfield.
