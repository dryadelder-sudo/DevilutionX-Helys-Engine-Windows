# DevX – Helys Engine | Windows

**The main development of Helys Engine takes place in the [Android development repository](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine).**

This independent Windows build repository tracks upstream Helys source by exact commit SHA. It is intended for native Windows x64 Vulkan builds, packaging, diagnostics and PC-specific compatibility fixes. Shared engine improvements belong upstream; this repository does not run Android builds or manage APK signing.

## Current work in progress

- Upstream source pin: [c2629aa](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine/commit/c2629aa50e88d46371ce7100d70b7fd86b7f8ee1).
- FPS ranged-attack movement (bow/firearm, single-player); native tile collision and attack state preserved. Isometric movement unchanged.
- Terrain, imported buildings/decorations, independent stair admission, per-fragment live dungeon lighting, warm town lamp probes, animated liquid surfaces and wet banks and source-material fallback are included. Host regression checks passed; exact Kayo parity, native Windows Vulkan build and in-game acceptance are pending. CI artifacts are test builds, not verified releases.

Windows run [52451601696](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine-Windows/actions/runs/52451601696) compiled the reference targets and passed the 19 math checks and world-core test, then failed in the scene test with stack overflow (0xC00000FD). The new pin separates fixture stack frames, retains every assertion, and reserves 8 MiB for that MSVC test only. The updated test passed locally under a 1 MiB Linux stack; native Win64 CI and game validation are still pending. No Android build is triggered.

Run [52454755866](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine-Windows/actions/runs/52454755866) passed the earlier stack-overflow point and failed the scene-test guard because the fixed v0.8 baseline ZIP still contained the retired Clay architecture directory. The materializer now excludes that directory from the baseline, rejects its reintroduction by the public overlay, and verifies its absence before packaging. The guard remains enabled; source pin unchanged.

Windows run [52456790751](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine-Windows/actions/runs/52456790751) passed the materializer, math, world-core and scene tests but the world-probe reference executable exhausted its stack (0xC00000FD). The new pin preserves all assertions, isolates fixture stack frames, moves the remaining large diagnostics fixture to heap storage and gives that test an 8 MiB MSVC reserve. The standalone GCC world-probe passed with a 1 MiB Linux stack; native Windows and in-game acceptance are still pending. The pinned source also includes the WIP directional thruster composition, geometry-derived light visibility and opening spill, irregular shoreline geometry and corrected spiral stairs from 34fbb48. These visual changes require in-game validation. No Android build is triggered.

Windows run [52458770527](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine-Windows/actions/runs/52458770527) passed every native reference gate, then failed full engine compilation on MSVC error C2466 in the intentionally empty legacy light catalog. The new source pin uses standard zero-length-safe std::array and guards absent legacy recipe indices. The extracted helper passed strict C++17/UBSan for empty and populated catalogs; all previous WIP visual changes are retained. Native full build and runtime acceptance are pending.

Only redistributable source and assets are included. Users supply their own game data; original commercial game archives, private development materials and signing credentials are not distributed. Preserve upstream licenses and attribution.

## Windows build

The Windows-only GitHub Actions workflow uses the published v0.8 corresponding-source archive (SHA-256 `c229272a1ce9deea873c6e35d51638d9d2b5be8c10dfe840a2bcd5ab8a820651`) as a fixed base and applies the exact public upstream overlay above. No archived private repository or Android signing key is accessed. Each run verifies source/asset integrity, compiles x64 Vulkan, runs the native reference tests, and uploads a package with corresponding source, manifest and SHA-256 checksums. The v0.8 baseline plus current overlay composition must pass Windows CI before it is considered compatible.

Windows WIP binaries are unsigned (no Authenticode certificate provisioned). The SHA-256 checksums verify integrity but do not replace publisher identity signing. Authentic Windows release signing will use a separate maintainer-controlled code-signing certificate if required; do not generate or reuse the Android signing key. Never commit signing material.
