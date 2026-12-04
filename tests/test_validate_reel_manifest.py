import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_reel_manifest import validate_manifest


class ReelManifestTests(unittest.TestCase):
    def make_project(self, root: Path, **overrides):
        (root / "assets/brand").mkdir(parents=True)
        (root / "assets/brand/tokens.json").write_text("{}", encoding="utf-8")
        (root / "assets").mkdir(exist_ok=True)
        (root / "assets/logo_abyss_256.png").write_bytes(b"logo")
        data = {
            "project": {
                "name": "ABYSS Reel 15s",
                "max_duration_seconds": 15,
                "width": 1080,
                "height": 1920,
                "fps": 30,
                "aspect_ratio": "9:16"
            },
            "brand_tokens": "assets/brand/tokens.json",
            "logo": "assets/logo_abyss_256.png",
            "source_policy": "explicit_allowlist_only",
            "assets": [],
            "approval": {
                "draft_requires_review": True,
                "final_requires_explicit_approval": True,
                "publish_automatically": False
            }
        }
        data.update(overrides)
        return data

    def test_empty_allowlist_waits_for_asset_selection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.make_project(root)
            result = validate_manifest(manifest, root)
            self.assertEqual(result["status"], "WAITING_FOR_APPROVED_ASSETS")
            self.assertEqual(result["asset_count"], 0)

    def test_duration_over_15_seconds_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.make_project(root)
            manifest["project"]["max_duration_seconds"] = 16
            with self.assertRaises(ValueError):
                validate_manifest(manifest, root)

    def test_source_must_be_inside_approved_asset_folder(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.make_project(root)
            manifest["assets"] = [{
                "path": "assets/old_campaign/photo.jpg",
                "approved": True,
                "source_type": "new_original"
            }]
            with self.assertRaises(ValueError):
                validate_manifest(manifest, root)

    def test_only_explicitly_approved_original_stills_are_allowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            approved = root / "assets/reel_factory/approved"
            approved.mkdir(parents=True)
            (approved / "tattoo-detail.jpg").write_bytes(b"image")
            manifest = self.make_project(root)
            manifest["assets"] = [{
                "path": "assets/reel_factory/approved/tattoo-detail.jpg",
                "approved": True,
                "source_type": "new_original"
            }]
            result = validate_manifest(manifest, root)
            self.assertEqual(result["status"], "READY_FOR_PREVIEW")
            self.assertEqual(result["asset_count"], 1)

    def test_video_sources_are_rejected_to_prevent_reuse_of_old_footage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            approved = root / "assets/reel_factory/approved"
            approved.mkdir(parents=True)
            (approved / "clip.mp4").write_bytes(b"video")
            manifest = self.make_project(root)
            manifest["assets"] = [{
                "path": "assets/reel_factory/approved/clip.mp4",
                "approved": True,
                "source_type": "new_original"
            }]
            with self.assertRaises(ValueError):
                validate_manifest(manifest, root)


if __name__ == "__main__":
    unittest.main()
