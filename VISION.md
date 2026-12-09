# Omni-Workspace Global Vision & Design Architecture

> **ASPIRATIONAL — PARTIALLY REALIZED (truth pass, updated 2026-12-08, v1.0.105)**
>
> Everything below remains a stated ambition, not a roadmap of record. Verified state as of v1.0.105 (2026-12-08):
>
> - bobsaver root: `scripts/` sync tooling (with tree-health guards), submodule pointers, VoC *data* dump.
> - **VoC engine assimilation: largely DONE and verified in-repo** (evidence v1.0.47–v1.0.105): ~20 engine classes/interfaces in `JWildfire/src/org/jwildfire/ca/` — CA (1D/2D/3D incl. Hodgepodge/Turing/Gray-Scott), ABM (Boids, Physarum, Particle Life 2D+3D), fluid (LBM D2Q9 + D3Q19, SPH single- and multi-phase), attractors — all wired to the "VoC Engine Lab" window (parameter forms + live preview + presets + timeline recorder + OBJ/MTL/WebM export + param search + share codes), with GPU acceleration seams for 4 engines and contract/golden tests. Still aspirational: full VoC catalog breadth (e.g. hypercomplex fractal depth), autonomous DJ.
> - JWildfire: recovered from the 2026-12 wipe (v1.0.46), full tree, build-verified (v1.0.47), all branches unified.
> - **Verified in-repo since the last pass**: FFM native-bridge endpoints (`MilkDropBinding`/`GeissBinding` + C stubs, g++ smoke-tested — engine cores still to plug in), ML orchestration hub code (`org.jwildfire.ml`: RPC bridge, venv manager, FILM/RIFE + F5-TTS/Zonos + StableDiffusion wrappers, dataset generator — Python model services still to stand up), 3D export hub (`VoCObjExporter`/`FlameObjExporter`/`EngineTimelineRecorder`/`WebmEncoder`), Electric Sheep client + verified IPFS storage (`DecentralizedClient`, `IpfsCid`/`HttpIpfsTransport`/`IpfsGenomeMirror`/`IpfsFrameArchive`).
> - **Still aspirational**: autonomous DJ, computer-vision auto-parameterization, Python-side model services, native engine cores behind the FFM stubs, decentralized rendering loop.
>
> Do not cite the sections below as current capability beyond what this header states.

---
## Ultimate Goal
The Bobsaver project is a colossal ambition to create the ultimate generative art, physics simulation, artificial life, and machine learning visualization environment. It serves as a unified laboratory where code, algorithms, and deep learning models converge into a singular, highly extensible platform.

## The Core: JWildfire as the Central Hub
At the center of this universe is **JWildfire**, originally a Java-based fractal flame editor. We are transforming JWildfire from a static image generator into a dynamic, real-time multimedia orchestration engine.

### Strategic Pillars

#### 1. The "Visions of Chaos" (VoC) Assimilation
Softology's "Visions of Chaos" is the most comprehensive collection of generative algorithms ever assembled, but it is locked within a monolithic Delphi application. Our goal is to liberate and port its entire algorithmic catalog into JWildfire's cross-platform Java ecosystem.
*   **Physics & Fluids:** Lattice Boltzmann Methods (LBM), Smoothed-Particle Hydrodynamics (SPH), Reaction-Diffusion (Gray-Scott, Turing).
*   **Artificial Life:** Cellular Automata (1D-5D, Hodgepodge, Cyclic), Agent-Based Modeling (Boids, Physarum, Particle Life).
*   **Fractals & Attractors:** Hypercomplex 3D/4D fractals (Mandelbulb) and Strange Attractors (Lorenz, Rossler).

#### 2. Machine Learning Orchestration (Local Execution)
Following the VoC philosophy, we refuse to rely on paid cloud APIs. JWildfire will orchestrate local generative AI models using dedicated Python virtual environments (`voc_base`, `voc_sd`).
*   **Visual Generation:** Stable Diffusion (SDXL, Flux), DeepDream, Video Interpolation (FILM, RIFE).
*   **Audio Generation:** MusicGen, Riffusion, F5-TTS, Zonos.
*   **Mechanism:** `PythonRPCBridge.java` serves as the communication layer, allowing the Java application to drive Python-based inference seamlessly.

#### 3. Hybrid Native Orchestration (The Visualizer Bridge)
We are resurrecting the golden age of Winamp visualizers and integrating them into our modern engine.
*   **The Problem:** Engines like ProjectM, MilkDrop3, Geiss, and Electric Sheep are written in C/C++ and rely on DirectX/OpenGL.
*   **The Solution:** We aggressively utilize the **Java 21 FFM (Foreign Function & Memory) API**. We create headless `extern "C"` endpoints in the native libraries and map them directly to off-heap `MemorySegment` buffers in Java (`ProjectMBinding`, `MilkDropBinding`, `GeissBinding`).
*   **Audio Pub/Sub:** A centralized `AudioProcessor` ingests microphone or file data, computes the FFT spectrum, and publishes it simultaneously to all native and Java visualizers.

#### 4. The 3D Export Hub
Because JWildfire cannot natively raytrace massive 3D voxel grids in real-time, it acts as a geometric generator. Every 3D CA, attractor, or fractal must be exportable to standard formats (OBJ/MTL) for professional rendering in Blender, Cinema 4D, or Unreal Engine.

#### 5. Autonomous Operation & Distributed Rendering
*   **Autonomous DJ:** An AI agent running locally will analyze the current frame and system audio to autonomously adjust chaos parameters, generating an endless, non-repeating stream of visual art.
*   **Electric Sheep Revival:** A fully decentralized client/server architecture to distribute the rendering of hyper-complex frames across the Bobsaver node network.

## Conclusion
This Omni-Workspace is not just a software project; it is an evolving, self-documenting organism built and maintained by collaborative AI agents, pushing the boundaries of what a unified generative platform can achieve.
