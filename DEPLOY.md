# Omni-Workspace Deployment Instructions

This guide outlines the build, test, and deployment process for the entire Omni-Workspace and its integrated submodules.

## 1. Prerequisites
- **Java 21 LTS** or higher (required for FFM / Project Panama).
- **Gradle 8+** (for building JWildfire).
- **CMake & Ninja/MSVC** (for building the native C/C++ submodules like ProjectM, MilkDrop).
- **Git** (for submodule management).

## 2. Checking out the Code
When cloning for the first time, you must initialize all submodules:
```bash
git clone --recurse-submodules https://github.com/robertpelloni/bobsaver.git
cd bobsaver
```
If already cloned, synchronize the submodules:
```bash
git submodule update --init --recursive
```

## 3. Building Native Dependencies (Phase 1)
Before building JWildfire, the native visualizer engines must be compiled into dynamic shared libraries (`.dll`, `.so`, `.dylib`).
*Note: This process is being actively automated via CMake scripts in the root directory.*

### ProjectM / MilkDrop
```bash
cd projectm
cmake -B build -S . -D BUILD_SHARED_LIBS=ON
cmake --build build --config Release
```
Copy the resulting `projectM.dll` (or `.so`) into the `JWildfire/lib/native/` directory (or wherever `ProjectMBinding.java` expects it during runtime).

## 4. Building JWildfire (The Hub)
JWildfire acts as the universal host application.
```bash
cd JWildfire
./gradlew clean build --enable-preview
```

### Gradle distribution repair (learned 2026-12-08 — READ BEFORE DEBUGGING BUILDS)
On this workstation `GRADLE_USER_HOME` is overridden to
`C:\Users\hyper\scoop\apps\gradle\current\.gradle`, so `./gradlew` resolves its
distribution under **that** path (`.../wrapper/dists/gradle-8.8-bin/...`) — NOT the
default `~/.gradle/wrapper/dists`. Two corruptions of the scoop-side copy were
repaired by restoring missing jars from the official zip kept at
`backups/gradle-8.8-bin.zip` (gitignored — 132MB exceeds GitHub's 100MB limit).

Symptoms when the dist is damaged: `NoClassDefFoundError: ModuleRegistry`,
`Cannot find JAR 'ant-*.jar' required by module 'ant'`, `UnknownModuleException`.
Repair procedure:
```bash
# diff the extracted lib/ against the official zip, then extract ONLY missing jars
python - <<'EOF'
import os, zipfile
dist = 'C:/Users/hyper/scoop/apps/gradle/current/.gradle/wrapper/dists/gradle-8.8-bin/dl7vupf4psengwqhwktix4v1/gradle-8.8'
z = zipfile.ZipFile('backups/gradle-8.8-bin.zip')
for info in z.infolist():
    n = info.filename
    if n.startswith('gradle-8.8/lib/') and n.endswith('.jar'):
        t = os.path.join(dist, n[len('gradle-8.8/'):].replace('/', os.sep))
        if not os.path.exists(t):
            os.makedirs(os.path.dirname(t), exist_ok=True)
            open(t, 'wb').write(z.open(info).read())
            print('restored', n)
EOF
```
The official zip is byte-clean (CRCs verified); damage has twice been missing-jar
sets from interrupted extractions, never corrupted bytes. Nondestructive repair
(add-only) is always correct here.

## 5. Running the Application
To run the fully integrated hub:
```bash
cd JWildfire
./gradlew run --enable-preview
```

The window menu now includes **VoC Engine Lab** (v1.0.50) — every `org.jwildfire.ca`
engine with generated parameter forms and a live preview.

## 6. Continuous Integration (CI/CD)
The root `.github/workflows/` directory contains automation for:
1. Auto-merging AI feature branches into `main`.
2. Building native libraries across Windows/Linux/macOS.
3. Compiling JWildfire and running JUnit test suites.
4. Packaging release artifacts (ZIPs containing JWildfire + all required `.dll`/`.so` bindings).

Always ensure that any newly integrated C++ submodule (e.g., Geiss, ElectricSheep C-core) is added to the cross-platform CMake build matrix in the CI pipeline.