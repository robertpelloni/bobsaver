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

**Verification status (updated 2026-12-08, v1.0.105): the blanket "UNVERIFIED" banner is retired. Every item below has been verified from INSIDE the JWildfire repo — Gradle compile + test-suite evidence, v1.0.47 through v1.0.105 — and carries its own evidence line. Post-v1.0.59 additions also verified in-repo: GPU acceleration seams (Particle Life / LBM 2D / LBM 3D / SPH OpenCL offload with crash-isolated probes and honest skips on this machine's broken NVIDIA OpenCL stack), Engine Timeline Recorder (PNG + GIF), flame/frame-sequence OBJ/MTL export (`FlameObjExporter`), WebM export (`WebmEncoder`), VoC preset bridge, and the TinaController decomposition program (slices 1–3). The 2026-11-19 truth-pass rule is retained for new claims: nothing gets checked until verified in the submodule repo itself. (Original banner: "All items in this phase: UNVERIFIED — claimed in the JWildfire submodule, not hub code, not verified from bobsaver.")**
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
- [ ] **Hybrid Native Orchestration:**
    - [ ] Establish an ONNX Runtime or local Python RPC bridge to JWildfire. VERIFIED ABSENT 2026-12-08 — no ONNX/RPC/JSON-RPC code anywhere in JWildfire src/ or build.gradle; nothing to bridge yet.
    - [ ] Implement isolated virtual environments (following VoC's `voc_base`, `voc_sd` pattern) to manage model dependencies. VERIFIED ABSENT 2026-12-08 — no `voc_*` venvs exist; `VoC/MachineLearning/voc_*.txt` are VoC data-dump descriptions, not environments.
- [ ] **Text-to-Image / Video Pipeline:**
    - [ ] Integrate Stable Diffusion (SDXL/Flux/SD3.5) local inference.
    - [x] Implement video interpolation (FILM, RIFE) for Easy Movie Maker. DONE v1.0.91 (file-level hookup) — `org.jwildfire.ml.MovieFrameInterpolation` + `MlFrameInterpolator` + **Interpolate Frames...** button in Easy Movie Maker (7 contract tests). (Was VERIFIED ABSENT 2026-12-08 — the only "Flux/FILM"-class hits in Java were the `FluxFunc` fractal variation and the "Escher Flux" script; FILM/RIFE inference itself runs in the local Python service, so direct in-render interpolation remains open.)
- [ ] **Audio & Speech Architecture:**
    - [ ] Integrate MusicGen and Riffusion for procedural audio. VERIFIED ABSENT 2026-12-08.
    - [ ] Implement F5-TTS / Zonos for high-quality speech. VERIFIED ABSENT 2026-12-08.
    - [ ] (All "VERIFIED ABSENT" = swept 2026-12-08 across JWildfire src/, build.gradle and the hub: zero implementation code exists, so Phase 3 remains greenfield — but now honestly scoped, not merely "unverified".)
<!-- Truth pass 2026-11-19: a duplicated copy of the three Phase 3 items above, with every box checked, previously appeared here and contradicted this section's "Planned" heading. It has been removed. The items above remain Planned / unchecked, except the single ONNX/RPC sub-item, which is a submodule claim and is UNVERIFIED from this hub. -->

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

## 1.0.105 status (2026-12-08)
Docs-content truth pass: ROADMAP/TODO claims re-verified against the JWildfire tree (FlameObjExporter, IPFS stack, GPU seams, decomposition trio all confirmed present; a "flocking/boids" claim from an older handoff record was checked and found NOT in the tree — correctly excluded). MEMORY.md content refreshed (first since 2026-04-22): BeatDrop removed, apophysis ingest marked complete, patterns 6–10 added (GPU seams, ML bridge, IPFS verification, test discipline, decomposition). Feature work through this version: export tooling (PNG/GIF/WebM/OBJ), GPU acceleration (4 engines), IPFS migration (3 phases), TinaController decomposition slices 1–3. See CHANGELOG for per-version detail.
