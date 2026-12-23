# Changelog

All notable changes to this project are documented in this file.

## [1.2.0] - 2026-12-23

### Fixed
- Moved runtime CVars in `Engine.ini` from `[ConsoleVariables]` to `[SystemSettings]`.
- Moved `r.DefaultFeature.*` startup flags to `[/Script/Engine.RendererSettings]` using `False`.
- Removed hardcoded `[Core.System]` `Paths=` entries that could break plugin loading after game updates.
- Removed invalid, mistyped, or no-op CVars:
  - `r.Foliage.MinimumScreenSize` (corrected to `foliage.MinimumScreenSize` in `Scalability.ini`)
  - `r.Foliage.LODDistanceScale`
  - `grass.RadiusScale` (replaced with `grass.CullDistanceScale`)
  - `r.AmbientOcclusion.Enable` (kept `r.AmbientOcclusionLevels=0` and `sg.AmbientOcclusionQuality=0`)
  - `r.PostProcessingQuality` (controlled via `sg.PostProcessQuality=0`)
  - `r.Shaders.Optimize` (no runtime effect in shipping builds)
  - `r.ScreenPercentage` (deduplicated; controlled via `sg.ResolutionQuality`)
- Removed `r.GTSyncType=1` so default frame pacing (`0`) is preserved for maximum FPS.
- Set `r.Streaming.LimitPoolSizeToVRAM=0` to avoid starving texture streaming on Intel integrated GPUs reporting low dedicated VRAM (~128 MB), paired with explicit fixed pool sizes (`256` / `384`).
- Added missing primary `ResolutionSizeX`, `ResolutionSizeY`, and `FullscreenMode` keys in `GameUserSettings.ini`.
- Removed hardcoded personal audio (`MasterVolume`, `MusicVolume`, etc.) and `Gamma` values from `GameUserSettings.ini` so user preferences are not unnecessarily replaced.
- Set `r.CreateShadersOnLoad=0` by default to reduce loading times and RAM pressure on 4 GB RAM PCs.
- Deduplicated overlapping CVars between `Engine.ini` and `Scalability.ini`.
- Raised `r.EmitterSpawnRateScale` from `0.0` to `0.1` (`ultra-potato`) and `0.5` (`playable-low`) so critical gameplay hazards (bloater gas, fire, explosions) remain visible.

### Added
- Restructured project into versioned presets:
  - `presets/ultra-potato/` (640×480 @ 60%, 40 FPS cap, extreme cuts)
  - `presets/playable-low/` (854×480 16:9 @ 75%, 40 FPS cap, balanced cuts with visible hazards)
- Windows helper scripts: `scripts/install.bat` (timestamped backup + optional Read-Only protection) and `scripts/restore.bat`.
- Automated validator `tools/validate_configs.py` and GitHub Actions workflow `.github/workflows/validate.yml`.
- Explicit `LICENSE` and `.gitattributes` for CRLF line endings on Windows `.bat`/`.ini` files.

### Changed
- Cleaned up `README.md` (consolidated repeated status notices into one clear section per language and added troubleshooting + bug-fix summary).

## [1.1.0] - 2026-11-13
- Initial single-profile `.ini` release (tagged `v0.2.0-alpha` on GitHub).
- Known issues fixed in `1.2.0`.
