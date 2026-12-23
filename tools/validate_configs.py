#!/usr/bin/env python3
"""Validate State of Decay 2 UE4 .ini presets for common bugs and typos."""

from __future__ import annotations

import pathlib
import sys
from typing import Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRESETS_DIR = ROOT / "presets"
REQUIRED_FILES = ("Engine.ini", "GameUserSettings.ini", "Scalability.ini")

BANNED_KEYS: Dict[str, str] = {
    "r.foliage.minimumscreensize": "Use 'foliage.MinimumScreenSize' in Scalability.ini instead.",
    "r.foliage.loddistancescale": "Unreliable/mistyped CVar in UE4; control foliage via DensityScale and MinimumScreenSize.",
    "grass.radiusscale": "Invalid UE4 CVar; use 'grass.CullDistanceScale' instead.",
    "r.ambientocclusion.enable": "Invalid UE4 CVar; use 'r.AmbientOcclusionLevels=0' and 'sg.AmbientOcclusionQuality=0'.",
    "r.postprocessingquality": "Legacy/mistyped CVar; use 'sg.PostProcessQuality=0' in GameUserSettings.ini.",
    "r.shaders.optimize": "Compile-time flag; has no effect at runtime in shipping builds.",
    "r.screenpercentage": "Duplicate of 'sg.ResolutionQuality' in GameUserSettings.ini.",
}

BANNED_SECTIONS: Dict[str, str] = {
    "consolevariables": "Use '[SystemSettings]' for runtime CVars and '[/Script/Engine.RendererSettings]' for r.DefaultFeature.*.",
    "core.system": "Avoid overriding engine Paths= in user config files.",
}

REQUIRED_GUS_KEYS = (
    "ResolutionSizeX",
    "ResolutionSizeY",
    "LastUserConfirmedResolutionSizeX",
    "LastUserConfirmedResolutionSizeY",
    "DesiredScreenWidth",
    "DesiredScreenHeight",
    "FullscreenMode",
    "LastConfirmedFullscreenMode",
    "FrameRateLimit",
)


def parse_ue_ini(path: pathlib.Path) -> Tuple[Dict[str, Dict[str, str]], List[str]]:
    sections: Dict[str, Dict[str, str]] = {}
    errors: List[str] = []
    current_section: str | None = None

    text = path.read_text(encoding="utf-8")
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith(";"):
            continue
        if line.startswith("["):
            if not line.endswith("]") or len(line) <= 2:
                errors.append(f"{path}:{line_no}: malformed section header: {line}")
                current_section = None
                continue
            section_name = line[1:-1].strip()
            section_key = section_name.lower()
            if section_key in sections:
                errors.append(f"{path}:{line_no}: duplicate section [{section_name}]")
            else:
                sections[section_key] = {}
            current_section = section_key
            continue

        if current_section is None:
            errors.append(f"{path}:{line_no}: key-value entry outside any section: {line}")
            continue
        if "=" not in line:
            errors.append(f"{path}:{line_no}: missing '=' in entry: {line}")
            continue

        key, value = (part.strip() for part in line.split("=", 1))
        if not key or value == "":
            errors.append(f"{path}:{line_no}: empty key or value: {line}")
            continue
        key_lower = key.lower()
        if key_lower in sections[current_section]:
            errors.append(f"{path}:{line_no}: duplicate key '{key}' in [{current_section}]")
        sections[current_section][key_lower] = value

    return sections, errors


def validate_preset(preset_dir: pathlib.Path) -> List[str]:
    errors: List[str] = []
    parsed: Dict[str, Dict[str, Dict[str, str]]] = {}

    for filename in REQUIRED_FILES:
        file_path = preset_dir / filename
        if not file_path.is_file():
            errors.append(f"{preset_dir.name}: missing required file {filename}")
            continue
        sections, file_errors = parse_ue_ini(file_path)
        errors.extend(file_errors)
        parsed[filename] = sections

    if len(parsed) != len(REQUIRED_FILES):
        return errors

    # Check banned sections & keys across all files
    for filename, sections in parsed.items():
        for sec_name, entries in sections.items():
            if sec_name in BANNED_SECTIONS:
                errors.append(
                    f"{preset_dir.name}/{filename}: banned section [{sec_name}] — {BANNED_SECTIONS[sec_name]}"
                )
            for key, value in entries.items():
                if key in BANNED_KEYS:
                    errors.append(
                        f"{preset_dir.name}/{filename}: banned/invalid key '{key}' — {BANNED_KEYS[key]}"
                    )
                if key == "foliage.culldistancescale":
                    try:
                        if float(value) == 0.0:
                            errors.append(
                                f"{preset_dir.name}/{filename}: 'foliage.CullDistanceScale=0' means INFINITE view distance in UE4!"
                            )
                    except ValueError:
                        errors.append(
                            f"{preset_dir.name}/{filename}: non-numeric value '{value}' for foliage.CullDistanceScale"
                        )

    # Ensure r.DefaultFeature.* only live in RendererSettings
    for sec_name, entries in parsed["Engine.ini"].items():
        for key in entries:
            if key.startswith("r.defaultfeature.") and sec_name != "/script/engine.renderersettings":
                errors.append(
                    f"{preset_dir.name}/Engine.ini: '{key}' must be under [/Script/Engine.RendererSettings], not [{sec_name}]"
                )

    # Avoid duplicate CVars between Engine.ini and Scalability.ini
    engine_keys = {
        k
        for sec_name, entries in parsed["Engine.ini"].items()
        if sec_name in ("systemsettings", "/script/engine.renderersettings")
        for k in entries
    }
    scalability_keys = {
        k for entries in parsed["Scalability.ini"].values() for k in entries
    }
    overlap = sorted(engine_keys & scalability_keys)
    for key in overlap:
        errors.append(
            f"{preset_dir.name}: key '{key}' is duplicated in both Engine.ini and Scalability.ini"
        )

    # Verify required GameUserSettings.ini keys and resolution consistency
    dayton = parsed["GameUserSettings.ini"].get("/script/daytongame.daytongameusersettings", {})
    for req_key in REQUIRED_GUS_KEYS:
        if req_key.lower() not in dayton:
            errors.append(
                f"{preset_dir.name}/GameUserSettings.ini: missing required key '{req_key}'"
            )

    res_x = dayton.get("resolutionsizex")
    res_y = dayton.get("resolutionsizey")
    if res_x and res_y:
        if res_x != dayton.get("lastuserconfirmedresolutionsizex") or res_y != dayton.get("lastuserconfirmedresolutionsizey"):
            errors.append(f"{preset_dir.name}/GameUserSettings.ini: ResolutionSize does not match LastUserConfirmedResolutionSize")
        if res_x != dayton.get("desiredscreenwidth") or res_y != dayton.get("desiredscreenheight"):
            errors.append(f"{preset_dir.name}/GameUserSettings.ini: ResolutionSize does not match DesiredScreenWidth/Height")

    # Verify FPS cap consistency between Engine.ini and GameUserSettings.ini
    t_max_fps = parsed["Engine.ini"].get("systemsettings", {}).get("t.maxfps")
    frame_limit = dayton.get("frameratelimit")
    if t_max_fps and frame_limit:
        try:
            if float(t_max_fps) != float(frame_limit):
                errors.append(
                    f"{preset_dir.name}: t.MaxFPS ({t_max_fps}) does not match FrameRateLimit ({frame_limit})"
                )
        except ValueError:
            errors.append(f"{preset_dir.name}: invalid numeric FPS cap values")

    return errors


def main() -> int:
    if not PRESETS_DIR.is_dir():
        print(f"ERROR: presets directory not found: {PRESETS_DIR}", file=sys.stderr)
        return 1

    preset_dirs = sorted(p for p in PRESETS_DIR.iterdir() if p.is_dir())
    if not preset_dirs:
        print(f"ERROR: no preset directories found in {PRESETS_DIR}", file=sys.stderr)
        return 1

    all_errors: List[str] = []
    for preset_dir in preset_dirs:
        errs = validate_preset(preset_dir)
        if errs:
            all_errors.extend(errs)
        else:
            print(f"[OK] {preset_dir.name}")

    if all_errors:
        print("\nValidation failed:", file=sys.stderr)
        for err in all_errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"\nAll {len(preset_dirs)} preset(s) passed validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
