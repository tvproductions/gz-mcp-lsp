"""Create, verify, and compare the files for one immutable release candidate."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import cast

MANIFEST = "release-manifest.json"
VERSION_TAG = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")


def file_digest(path: Path) -> str:
    """Hash a regular artifact without following symlinks."""
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular file: {path.name}")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def candidate_manifest(
    directory: Path, commit: str, tag: str, *, with_manifest: bool
) -> tuple[bytes, dict[str, str]]:
    """Describe the exact expected wheel and sdist for this commit and tag."""
    if not re.fullmatch(r"[0-9a-f]{40}", commit) or not VERSION_TAG.fullmatch(tag):
        raise ValueError("expected a full commit SHA and stable v-prefixed version tag")
    version = tag[1:]
    names = (f"gz_mcp_lsp-{version}-py3-none-any.whl", f"gz_mcp_lsp-{version}.tar.gz")
    expected = set(names)
    if with_manifest:
        expected.add(MANIFEST)
    if {path.name for path in directory.iterdir()} != expected:
        raise ValueError("candidate file set differs from the expected wheel, sdist and manifest")
    digests = {name: file_digest(directory / name) for name in names}
    manifest = {
        "schema_version": 1,
        "commit": commit,
        "tag": tag,
        "version": version,
        "artifacts": digests,
    }
    return (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode(), digests


def verify_candidate(directory: Path, commit: str, tag: str, digest: str) -> dict[str, str]:
    """Require the approved manifest bytes and independently rehash their artifacts."""
    expected, digests = candidate_manifest(directory, commit, tag, with_manifest=True)
    approved = directory / MANIFEST
    if file_digest(approved) != digest:
        raise ValueError("manifest digest differs from the reviewed SHA-256")
    if approved.read_bytes() != expected:
        raise ValueError("manifest differs from the expected commit, tag or artifact bytes")
    return digests


def missing_artifacts(expected: dict[str, str], published_path: Path) -> list[str]:
    """List only absent assets after confirming every published asset matches."""
    raw = json.loads(published_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError("published assets must be a filename-to-digest object")
    published = cast(dict[str, object], raw)
    for filename, digest in published.items():
        if expected.get(filename) != digest or filename not in expected:
            raise ValueError(f"published digest differs for {filename}")
    return sorted(expected.keys() - published.keys())


def main() -> None:
    """Run the candidate build or publication guard without network access."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("create", "verify", "missing"):
        command = commands.add_parser(action)
        command.add_argument("directory", type=Path)
        command.add_argument("commit")
        command.add_argument("tag")
        if action != "create":
            command.add_argument("digest")
        if action == "missing":
            command.add_argument("published", type=Path)
            command.add_argument("--with-manifest", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "create":
            content, _ = candidate_manifest(
                args.directory, args.commit, args.tag, with_manifest=False
            )
            with (args.directory / MANIFEST).open("xb") as stream:
                stream.write(content)
            print(hashlib.sha256(content).hexdigest())
            return
        digests = verify_candidate(args.directory, args.commit, args.tag, args.digest)
        if args.action == "missing":
            if args.with_manifest:
                digests[MANIFEST] = args.digest
            for name in missing_artifacts(digests, args.published):
                print(name)
        else:
            print(f"Verified {args.tag} at {args.commit}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"release artifacts: {error}\n")


if __name__ == "__main__":
    main()
