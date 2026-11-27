#!/usr/bin/env python3
"""Build versioned skill archives locally; never publish or overwrite files."""

import argparse
import hashlib
from pathlib import Path
import re
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parent.parent
FILES = ("SKILL.md", "README.md", "LICENSE", "UPSTREAM.md")
DIRECTORIES = ("agents", "references", "scripts", "assets", "docs")
IGNORED = {"__pycache__", "node_modules", "dist"}
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico", ".pdf", ".zip", ".mov", ".mp4", ".m4a"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    target_group = parser.add_mutually_exclusive_group()
    target_group.add_argument(
        "--skillhub",
        action="store_true",
        help="create a SkillHub-safe archive without binary assets or the examples directory",
    )
    target_group.add_argument(
        "--alipay",
        action="store_true",
        help="create an Alipay SkillPay archive with text assets, at most 512 KB per file and 3 MB total",
    )
    args = parser.parse_args()
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$',
                        (ROOT / "SKILL.md").read_text(), re.MULTILINE)
    if not version:
        parser.error("SKILL.md must declare metadata.version as major.minor.patch")
    sources = [ROOT / name for name in FILES]
    for directory in DIRECTORIES:
        base = ROOT / directory
        if not base.is_dir():
            parser.error(f"Missing resource directory: {directory}")
        for path in base.rglob("*"):
            parts = path.relative_to(ROOT).parts
            if any(part.startswith(".") or part in IGNORED for part in parts):
                continue
            relative = path.relative_to(ROOT)
            if (args.skillhub or args.alipay) and (
                relative.is_relative_to(Path("assets/examples"))
                or path.suffix.lower() in BINARY_SUFFIXES
            ):
                continue
            if path.is_symlink():
                parser.error(f"Symlinks are not packaged: {path}")
            if path.is_file() and path.suffix not in {".pyc", ".pyo"}:
                sources.append(path)
    if any(not path.is_file() or path.is_symlink() for path in sources):
        parser.error("Required source files must be regular files")
    payload = [(path.relative_to(ROOT).as_posix(), path.read_bytes())
               for path in sorted(sources)]
    if args.alipay:
        for relative, data in payload:
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                parser.error(f"Alipay package requires text resources: {relative}")
            if b"\x00" in data:
                parser.error(f"Binary resource in Alipay package: {relative}")
            if len(data) > 512_000:
                parser.error(f"Alipay file exceeds 512 KB: {relative}")
        if sum(len(data) for _, data in payload) > 3_000_000:
            parser.error("Alipay package exceeds 3 MB of source content")
        if sum(Path(relative).name.lower() == "skill.md" for relative, _ in payload) > 200:
            parser.error("Alipay package contains more than 200 SKILL.md files")
    out = args.out.resolve()
    # Keep output out of source resource trees so later builds cannot include it.
    if out == ROOT or any(out.is_relative_to(ROOT / name) for name in DIRECTORIES):
        parser.error("Output must be outside skill resource directories")
    if args.alipay:
        names = {f"appuidesign-{version[1]}-alipay.zip": "appuidesign/"}
    elif args.skillhub:
        names = {f"appuidesign-{version[1]}-skillhub.zip": "appuidesign/"}
    else:
        names = {f"appuidesign-{version[1]}-workbuddy.zip": "",
                 f"appuidesign-{version[1]}.zip": "appuidesign/"}
    targets = [out / name for name in (*names, "SHA256SUMS")]
    if any(path.exists() for path in targets):
        parser.error("Output already exists; use a new output directory")
    out.mkdir(parents=True, exist_ok=True)
    # Finish both archives before placing them in the output directory.
    with tempfile.TemporaryDirectory(prefix="appuidesign-package-") as scratch:
        staged = Path(scratch)
        sums = []
        for name, prefix in names.items():
            archive = staged / name
            with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as package:
                for relative, data in payload:
                    info = zipfile.ZipInfo(prefix + relative, (2020, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    package.writestr(info, data)
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            sums.append(f"{digest}  {name}\n")
        (staged / "SHA256SUMS").write_text("".join(sums))
        for target in targets:
            # Exclusive creation also protects against an output created mid-build.
            with target.open("xb") as destination:
                destination.write((staged / target.name).read_bytes())
            print(target)


if __name__ == "__main__":
    main()
