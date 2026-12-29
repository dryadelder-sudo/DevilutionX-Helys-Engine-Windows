# DevX – Helys Engine | Windows

**The main development of Helys Engine takes place in the [Android development repository](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine).**

This independent Windows build repository tracks upstream Helys source by exact commit SHA. It is intended for native Windows x64 Vulkan builds, packaging, diagnostics and PC-specific compatibility fixes. Shared engine improvements belong upstream; this repository does not run Android builds or manage APK signing.

## Current work in progress

- Upstream source pin: [11e7928](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine/commit/11e792800989362f0d7350c140273cd016dce403).
- FPS ranged-attack movement (bow/firearm, single-player); native tile collision and attack state preserved. Isometric movement unchanged.
- Terrain, imported buildings/decorations, independent stair admission, per-face live dungeon lighting, recessed liquid surfaces and source-material fallback are included. Host regression checks passed; exact Kayo parity, native Windows Vulkan build and in-game acceptance are pending. CI artifacts are test builds, not verified releases.

Windows run [52390250440](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine-Windows/actions/runs/52390250440) failed on the Windows SDK legacy `near`/`far` macros. The new source pin removes these identifier collisions and adds a portable regression test (passed); full native Windows build and in-game validation are pending.

Only redistributable source and assets are included. Users supply their own game data; original commercial game archives, private development materials and signing credentials are not distributed. Preserve upstream licenses and attribution.

## Windows build

The Windows-only GitHub Actions workflow uses the published v0.8 corresponding-source archive (SHA-256 `c229272a1ce9deea873c6e35d51638d9d2b5be8c10dfe840a2bcd5ab8a820651`) as a fixed base and applies the exact public upstream overlay above. No archived private repository or Android signing key is accessed. Each run verifies source/asset integrity, compiles x64 Vulkan, runs the native reference tests, and uploads a package with corresponding source, manifest and SHA-256 checksums. The v0.8 baseline plus current overlay composition must pass Windows CI before it is considered compatible.

Windows WIP binaries are unsigned (no Authenticode certificate provisioned). The SHA-256 checksums verify integrity but do not replace publisher identity signing. Authentic Windows release signing will use a separate maintainer-controlled code-signing certificate if required; do not generate or reuse the Android signing key. Never commit signing material.
