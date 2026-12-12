"""Render the slides added in the 2026-12-12 visual review (authoring only).

Requires PyMuPDF. Reads raw PDFs, preserves all existing assets, and extends
the figure integrity manifests. Run from any directory.
"""
from pathlib import Path
import hashlib
import json
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
ADDITIONS = {
    "lecture-01": (1.5, [5, 22, 35, 41, 42, 47, 48, 55, 66, 68]),
    "lecture-02": (0.8, [2, 8, 18, 30, 40, 54, 70, 109, 116, 122,
                           140, 147, 155, 157, 161, 163, 171]),
}


def main():
    for lesson, (scale, pages) in ADDITIONS.items():
        manifest_path = ROOT / "notes" / lesson / "slide-crops.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if lesson == "lecture-01":
            # Original JPEG crops were rendered at scale 2; keep their bytes.
            for entry in manifest["crops"]:
                entry.setdefault("scale", manifest.get("scale", 2))
            manifest["format"] = "Original JPEG crops + PNG full pages; see each entry"
            manifest.pop("scale", None)
        with pymupdf.open(ROOT / manifest["source"]) as doc:
            for number in pages:
                target = ROOT / "site/assets/images" / lesson / f"slide-{number:03}.png"
                relative = target.relative_to(ROOT).as_posix()
                existing = next((e for e in manifest["crops"] if e["path"] == relative), None)
                if existing:
                    assert target.is_file(), f"Missing existing figure: {target}"
                    assert hashlib.sha256(target.read_bytes()).hexdigest() == existing["sha256"]
                    continue
                assert not target.exists(), f"Untracked figure already exists: {target}"
                page = doc[number - 1]
                pix = page.get_pixmap(matrix=pymupdf.Matrix(scale, scale))
                pix.save(target)
                manifest["crops"].append({
                    "page": number, "crop_points": list(page.rect),
                    "path": relative, "width": pix.width, "height": pix.height,
                    "scale": scale, "format": "PNG; full page, no crop",
                    "bytes": target.stat().st_size,
                    "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                })
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{lesson}: {len(manifest['crops'])} figures; existing bytes preserved")


if __name__ == "__main__":
    main()
