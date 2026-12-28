# DevX – Helys Engine | Windows

**The main development of Helys Engine takes place in the [Android development repository](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine).**

This independent Windows build repository tracks upstream Helys source by exact commit SHA. It is intended for native Windows x64 Vulkan builds, packaging, diagnostics and PC-specific compatibility fixes. Shared engine improvements belong upstream; this repository does not run Android builds or manage APK signing.

## Current work in progress

- Upstream source pin: [d51aa88](https://github.com/dryadelder-sudo/DevilutionX-Helys-Engine/commit/d51aa88b91878062cdd4f9d71f4c1b2e2c4213d8).
- FPS ranged-attack movement (bow/firearm, single-player); native tile collision and attack state preserved. Isometric movement unchanged.
- Native Windows Vulkan build and in-game acceptance are pending. CI artifacts are test builds, not verified releases.

Only redistributable source and assets are included. Users supply their own game data; original commercial game archives, private development materials and signing credentials are not distributed. Preserve upstream licenses and attribution.
