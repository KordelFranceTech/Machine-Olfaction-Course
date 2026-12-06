"""Prepare and verify a local, unpublished course release (Python standard library).

Prepare from an explicitly reviewed list of repository-relative files:
    python3 tools/prepare_release.py prepare --version 2.0.0 \
        --source-list /tmp/public-files.txt --site /tmp/course-site \
        --metadata /tmp/release-metadata --output releases/v2.0.0 \
        --base-commit <40-character-base-commit> --prepared-date 2026-12-05

Metadata files are placed at the archive root; source/ and site/ hold the
editable snapshot and rendered course. The working tree is not a release commit.
This tool never calls Git, connects to a service, or publishes anything.

Verify an archive without extracting it:
    python3 tools/prepare_release.py verify path/to/course.zip

The manifests provide integrity checks, not a digital signature or content review.
"""
import argparse
from datetime import date
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tempfile
import zipfile


COURSE = "Foundations of Machine Olfaction"
ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "release-manifest.json"
CHECKSUMS = "SHA256SUMS.txt"
DENIED_PARTS = {
    ".git", ".codex", ".agents", ".aws", ".claude", ".ssh", ".gnupg",
    ".venv", "venv", "__pycache__", ".cache", ".pytest_cache", ".mypy_cache",
    ".sass-cache", ".jekyll-cache", ".jekyll-metadata", ".ds_store",
}
DENIED_NAMES = {
    "editorial.md", "publishing.md", "validation.md", ".netrc", ".npmrc",
    ".pypirc", "credentials", "credentials.json", "credentials.yaml",
    "credentials.yml", "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519",
}


class ReleaseError(ValueError):
    """An input or archive is unsafe, inconsistent, or incomplete."""


def safe_relative(value):
    """Return a canonical POSIX relative path, rejecting private/path tricks."""
    if not isinstance(value, str) or not value or "\\" in value:
        raise ReleaseError("Paths must be nonempty POSIX relative strings")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise ReleaseError("Control characters are not allowed in paths")
    p = PurePosixPath(value)
    if p.is_absolute() or p.as_posix() != value or any(x in (".", "..") for x in p.parts):
        raise ReleaseError("Noncanonical or traversal path rejected: " + value)
    if any(":" in x for x in p.parts):
        raise ReleaseError("Drive/stream syntax rejected: " + value)
    for part in p.parts:
        low = part.casefold()
        if (low in DENIED_PARTS or low in DENIED_NAMES or low.startswith(".env")
                or low.endswith((".local.txt", ".pyc", ".pyo", ".pem", ".key"))):
            raise ReleaseError("Private or generated path rejected: " + value)
    return value


def require_directory(path, label):
    path = Path(path).absolute()
    if path.is_symlink() or not path.is_dir():
        raise ReleaseError(label + " must be an existing nonsymlink directory")
    return path.resolve()


def regular_file(root, relative):
    relative = safe_relative(relative)
    path = root
    for part in PurePosixPath(relative).parts:
        path = path / part
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            raise ReleaseError("Missing input: " + relative)
        if stat.S_ISLNK(mode):
            raise ReleaseError("Symlink rejected: " + relative)
    if not stat.S_ISREG(mode):
        raise ReleaseError("Not a regular file: " + relative)
    return path


def directory_files(root):
    """Walk without following symlinks; reject unsafe entries, never omit them."""
    result = []
    for current, dirs, files in os.walk(str(root), followlinks=False):
        for name in sorted(dirs):
            p = Path(current) / name
            relative = p.relative_to(root).as_posix()
            safe_relative(relative)
            if p.is_symlink() or not stat.S_ISDIR(p.lstat().st_mode):
                raise ReleaseError("Nonregular directory rejected: " + relative)
        for name in sorted(files):
            relative = (Path(current) / name).relative_to(root).as_posix()
            result.append((relative, regular_file(root, relative)))
    return sorted(result)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
            size += len(chunk)
    return size, h.hexdigest()


def json_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def package_name(version):
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?", version):
        raise ReleaseError("Version must resemble 2.0.0 or 2.0.0-rc.1")
    return "Foundations-of-Machine-Olfaction-v" + version


def within(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def prepare(args):
    root = require_directory(args.root, "Source root")
    site = require_directory(args.site, "Rendered site")
    metadata = require_directory(args.metadata, "Metadata")
    output = Path(args.output).absolute()
    if output.is_symlink():
        raise ReleaseError("Output must not be a symlink")
    output = output.resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ReleaseError("Output must be absent or an empty directory")
    prepared = date.fromisoformat(args.prepared_date)
    if not 1980 <= prepared.year <= 2107:
        raise ReleaseError("Prepared date must fit ZIP timestamps (1980–2107)")
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", args.base_commit):
        raise ReleaseError("Base commit must be a full lowercase hexadecimal identifier")
    prefix = package_name(args.version)
    source_list = Path(args.source_list)
    if source_list.is_symlink() or not source_list.is_file():
        raise ReleaseError("Source list must be a regular nonsymlink file")
    names = source_list.read_text(encoding="utf-8").splitlines()
    if not names or any(not name for name in names):
        raise ReleaseError("Source list must contain one nonempty path per line")
    if len(names) != len(set(names)):
        raise ReleaseError("Duplicate source-list entry")

    payload = {}

    def add(name, path):
        safe_relative(name)
        if name in payload:
            raise ReleaseError("Archive path collision: " + name)
        if within(path, output):
            raise ReleaseError("An input is inside the output directory")
        payload[name] = path

    for name in sorted(names):
        add("source/" + name, regular_file(root, name))
    for name, path in directory_files(site):
        add("site/" + name, path)
    for name, path in directory_files(metadata):
        if name in (MANIFEST, CHECKSUMS) or PurePosixPath(name).parts[0] in ("source", "site"):
            raise ReleaseError("Reserved metadata path: " + name)
        add(name, path)
    if not any(name.startswith("site/") for name in payload):
        raise ReleaseError("Rendered site must not be empty")
    if not any(not name.startswith(("site/", "source/")) for name in payload):
        raise ReleaseError("Metadata must not be empty")

    records = []
    for name, path in sorted(payload.items()):
        size, digest = file_digest(path)
        records.append({"path": name, "size": size, "sha256": digest})
    sums = "".join(r["sha256"] + "  " + r["path"] + "\n" for r in records).encode("utf-8")
    manifest = json_bytes({
        "schema_version": 1,
        "title": COURSE,
        "version": args.version,
        "release_status": "prepared-unpublished",
        "prepared_date": prepared.isoformat(),
        "source_state": "working-tree-snapshot",
        "git_base_commit": args.base_commit,
        "base_commit_is_release_commit": False,
        "files": records,
        "checksums": {"path": CHECKSUMS, "size": len(sums), "sha256": sha256(sums)},
    })
    extra = {CHECKSUMS: sums, MANIFEST: manifest}
    by_name = {r["path"]: r for r in records}
    zip_name = prefix + ".zip"
    stamp = (prepared.year, prepared.month, prepared.day, 0, 0, 0)
    with tempfile.TemporaryDirectory(prefix="course-release-") as temporary:
        archive_path = Path(temporary) / zip_name
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED,
                             compresslevel=9, allowZip64=True) as archive:
            for name in sorted(set(payload) | set(extra)):
                info = zipfile.ZipInfo(prefix + "/" + name, date_time=stamp)
                info.create_system = 3
                info.external_attr = (stat.S_IFREG | 0o644) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                info._compresslevel = 9
                if name in extra:
                    archive.writestr(info, extra[name])
                    continue
                digest = hashlib.sha256()
                size = 0
                # Recheck symlink state immediately before opening; avoid following a
                # replaced final component. The reviewed tree must remain stationary.
                if payload[name].is_symlink():
                    raise ReleaseError("Input became a symlink: " + name)
                with payload[name].open("rb") as src, archive.open(info, "w") as dst:
                    for chunk in iter(lambda: src.read(1024 * 1024), b""):
                        dst.write(chunk)
                        digest.update(chunk)
                        size += len(chunk)
                if size != by_name[name]["size"] or digest.hexdigest() != by_name[name]["sha256"]:
                    raise ReleaseError("Input changed during packaging: " + name)
        result = verify(archive_path)
        # No package is delivered until its embedded hashes have been checked.
        output.mkdir(parents=True, exist_ok=True)
        if any(output.iterdir()):
            raise ReleaseError("Output changed and is no longer empty")
        shutil.copyfile(archive_path, output / zip_name)
        (output / MANIFEST).write_bytes(manifest)
        _, digest = file_digest(output / zip_name)
        outer_sums = digest + "  " + zip_name + "\n" + sha256(manifest) + "  " + MANIFEST + "\n"
        (output / CHECKSUMS).write_text(outer_sums, encoding="utf-8")
    return {"archive": str(output / zip_name), "version": args.version,
            "payload_files": result["payload_files"], "archive_sha256": digest,
            "status": "prepared-unpublished"}


def verify(archive_path):
    """Verify names, exact membership, sizes and hashes without extracting."""
    with zipfile.ZipFile(archive_path, "r") as archive:
        infos = archive.infolist()
        names = [i.filename for i in infos]
        if not names or len(names) != len(set(names)):
            raise ReleaseError("Archive is empty or contains duplicate members")
        top = None
        relative_names = set()
        for info in infos:
            safe_relative(info.filename)
            parts = PurePosixPath(info.filename).parts
            if len(parts) < 2:
                raise ReleaseError("Every member must be under one package directory")
            if top is None:
                top = parts[0]
            if parts[0] != top:
                raise ReleaseError("Archive has multiple package roots")
            relative = "/".join(parts[1:])
            relative_names.add(relative)
            mode = info.external_attr >> 16
            if info.is_dir() or stat.S_ISLNK(mode) or (stat.S_IFMT(mode) not in (0, stat.S_IFREG)):
                raise ReleaseError("Archive contains a nonregular member: " + relative)
            if info.flag_bits & 1:
                raise ReleaseError("Encrypted members are not supported")
        if MANIFEST not in relative_names or CHECKSUMS not in relative_names:
            raise ReleaseError("Required manifest or checksum file is missing")
        manifest = json.loads(archive.read(top + "/" + MANIFEST))
        if manifest.get("schema_version") != 1:
            raise ReleaseError("Unsupported manifest schema")
        if top != package_name(manifest.get("version", "")):
            raise ReleaseError("Manifest version and archive directory disagree")
        if (manifest.get("source_state") != "working-tree-snapshot"
                or manifest.get("base_commit_is_release_commit") is not False
                or manifest.get("release_status") != "prepared-unpublished"):
            raise ReleaseError("Manifest misstates prepared snapshot status")
        records = manifest.get("files")
        if not isinstance(records, list) or not records:
            raise ReleaseError("Manifest has no payload file records")
        listed = set()
        for record in records:
            name = safe_relative(record["path"])
            if name in listed or name in (MANIFEST, CHECKSUMS):
                raise ReleaseError("Duplicate/reserved manifest entry: " + name)
            listed.add(name)
            if (not isinstance(record["size"], int) or isinstance(record["size"], bool)
                    or record["size"] < 0 or not re.fullmatch(r"[0-9a-f]{64}", record["sha256"])):
                raise ReleaseError("Invalid size/hash metadata: " + name)
        if listed | {MANIFEST, CHECKSUMS} != relative_names:
            raise ReleaseError("Manifest membership differs from archive contents")
        if [r["path"] for r in records] != sorted(listed):
            raise ReleaseError("Manifest file order is not canonical")
        expected_sums = "".join(r["sha256"] + "  " + r["path"] + "\n" for r in records).encode("utf-8")
        sums = archive.read(top + "/" + CHECKSUMS)
        if sums != expected_sums:
            raise ReleaseError("Checksum list does not match manifest")
        if manifest.get("checksums") != {"path": CHECKSUMS, "size": len(sums), "sha256": sha256(sums)}:
            raise ReleaseError("Checksum-file integrity metadata does not match")
        for record in records:
            digest = hashlib.sha256()
            size = 0
            with archive.open(top + "/" + record["path"]) as handle:
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(chunk)
                    size += len(chunk)
            if size != record["size"] or digest.hexdigest() != record["sha256"]:
                raise ReleaseError("Content integrity failed: " + record["path"])
    return {"version": manifest["version"], "payload_files": len(records),
            "status": "verified", "source_state": "working-tree-snapshot"}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("prepare", help="Build a local unpublished archive")
    build.add_argument("--root", type=Path, default=ROOT, help="Source root (defaults to this repository)")
    for flag in ("version", "source-list", "site", "metadata", "output", "base-commit", "prepared-date"):
        build.add_argument("--" + flag, required=True)
    check = commands.add_parser("verify", help="Verify an archive without extracting")
    check.add_argument("archive", type=Path)
    args = parser.parse_args()
    try:
        result = prepare(args) if args.command == "prepare" else verify(args.archive)
    except (ReleaseError, OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as error:
        print("release error: " + str(error), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
