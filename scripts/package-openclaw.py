#!/usr/bin/env python3
"""Build the focused native OpenClaw upload from this repository's current skills."""

import json
import shutil
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "openclaw"


def main():
    source = json.loads((ROOT / "plugin.json").read_text())
    metadata = json.loads((PACKAGE / "package.json").read_text())
    manifest = json.loads((PACKAGE / "openclaw.plugin.json").read_text())
    version = source["version"]
    for document in (metadata, manifest):
        document["version"] = version
        document["description"] = source["description"]
    metadata["author"] = source["author"]
    metadata["keywords"] = source["keywords"]
    metadata["license"] = source["license"]
    (PACKAGE / "package.json").write_text(json.dumps(metadata, indent=2) + "\n")
    (PACKAGE / "openclaw.plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")

    # Copy only public skill content; never follow a link outside this checkout.
    sources = sorted((ROOT / "skills").rglob("*"))
    if any(path.is_symlink() for path in sources):
        raise ValueError("Skill sources must not contain symlinks")
    if (PACKAGE / "skills").exists():
        shutil.rmtree(PACKAGE / "skills")
    shutil.copytree(ROOT / "skills", PACKAGE / "skills")
    shutil.copyfile(ROOT / "LICENSE", PACKAGE / "LICENSE")
    shutil.copyfile(ROOT / "assets/logo-400.png", PACKAGE / "assets/icon.png")

    # Explicit roots keep credentials, caches, other clients, and old archives out.
    files = [PACKAGE / name for name in ("package.json", "openclaw.plugin.json", "index.js", "README.md", "LICENSE")]
    for directory in ("skills", "assets"):
        files.extend(path for path in (PACKAGE / directory).rglob("*") if path.is_file())
    archive = ROOT / f"spacefast-clawhub-{version}.zip"
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as output:
        for path in sorted(files):
            if path.is_symlink():
                raise ValueError(f"Package contains a symlink: {path}")
            relative = path.relative_to(PACKAGE)
            if any(part.startswith(".") for part in relative.parts):
                raise ValueError(f"Unexpected hidden package file: {relative}")
            item = zipfile.ZipInfo(relative.as_posix(), (2026, 1, 1, 0, 0, 0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o100644 << 16
            output.writestr(item, path.read_bytes())
    with zipfile.ZipFile(archive) as output:
        if output.testzip() is not None:
            raise ValueError("Archive integrity check failed")
    print(f"Created {archive} ({len(files)} files, {archive.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
