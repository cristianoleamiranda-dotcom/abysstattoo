#!/usr/bin/env python3
"""Validate the explicit source manifest for the ABYSS 15-second Reel factory."""

import argparse
import json
from pathlib import Path

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
APPROVED_ROOT = Path("assets/reel_factory/approved")


def validate_manifest(manifest: dict, repo_root: Path) -> dict:
    project = manifest.get("project", {})
    if project.get("max_duration_seconds") != 15:
        raise ValueError("The Reel duration must be exactly 15 seconds maximum.")
    if (project.get("width"), project.get("height")) != (1080, 1920):
        raise ValueError("Output dimensions must be 1080x1920.")
    if project.get("aspect_ratio") != "9:16":
        raise ValueError("Aspect ratio must be 9:16.")
    if project.get("fps") not in (24, 30):
        raise ValueError("FPS must be 24 or 30.")
    if manifest.get("source_policy") != "explicit_allowlist_only":
        raise ValueError("Only explicitly allowlisted assets may be used.")

    for key in ("brand_tokens", "logo"):
        relative = Path(manifest.get(key, ""))
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Unsafe {key} path.")
        if not (repo_root / relative).is_file():
            raise ValueError(f"Required {key} file does not exist: {relative}")

    approval = manifest.get("approval", {})
    if approval.get("draft_requires_review") is not True:
        raise ValueError("Draft review must remain mandatory.")
    if approval.get("final_requires_explicit_approval") is not True:
        raise ValueError("Final render must require explicit approval.")
    if approval.get("publish_automatically") is not False:
        raise ValueError("Automatic publishing is prohibited.")

    assets = manifest.get("assets", [])
    if not isinstance(assets, list):
        raise ValueError("assets must be a list.")

    seen = set()
    for asset in assets:
        relative = Path(asset.get("path", ""))
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Asset path must be a safe repository-relative path.")
        if not relative.as_posix().startswith(f"{APPROVED_ROOT.as_posix()}/"):
            raise ValueError("Assets must be placed in assets/reel_factory/approved/.")
        if relative.suffix.lower() not in IMAGE_EXTENSIONS:
            raise ValueError("Only still images are accepted in this first production stage.")
        if asset.get("approved") is not True or asset.get("source_type") != "new_original":
            raise ValueError("Every source must be explicitly approved and newly supplied/original.")
        if relative.as_posix() in seen:
            raise ValueError(f"Duplicate source asset: {relative}")
        seen.add(relative.as_posix())
        if not (repo_root / relative).is_file():
            raise ValueError(f"Approved source file does not exist: {relative}")

    status = "READY_FOR_PREVIEW" if assets else "WAITING_FOR_APPROVED_ASSETS"
    return {"status": status, "asset_count": len(assets), "assets": sorted(seen)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", default="campaigns/reel-15s/manifest.json")
    parser.add_argument("--report", default="reel-factory-report.json")
    args = parser.parse_args()

    root = Path.cwd()
    manifest = json.loads((root / args.manifest).read_text(encoding="utf-8"))
    result = validate_manifest(manifest, root)
    result["project"] = manifest["project"]["name"]
    Path(args.report).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
