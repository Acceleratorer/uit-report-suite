"""Install or upgrade tracked suite files, preserving local modifications."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ".uit-report-manifest.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ensure_local(target, path):
    # Reject symlinked paths inside the installation tree, including broken links.
    for part in (path, *path.parents):
        if part == target.parent:
            break
        if part.is_symlink():
            raise ValueError(f"Refusing symlink in install destination: {part}")


def install(project, dry_run=False, upgrade=False):
    target = Path(project).resolve() / ".agents"
    manifest = target / MANIFEST
    ensure_local(target, manifest)
    previous = {}
    if manifest.exists():
        previous = json.loads(manifest.read_text(encoding="utf-8"))
        if previous.get("schema") != 1 or not isinstance(previous.get("files"),dict):
            raise ValueError("Invalid install manifest; inspect it manually")
        previous = previous["files"]
    pairs = []
    for directory in ("skills", "shared"):
        for src in sorted((ROOT / directory).rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                dest = target / src.relative_to(ROOT)
                ensure_local(target, dest)
                if src.resolve() != dest.resolve():
                    pairs.append((src,dest,src.relative_to(ROOT).as_posix()))
    if not pairs:
        raise RuntimeError("Run installer from an independent suite checkout")
    actions, conflicts, current = [], [], {}
    for src,dest,key in pairs:
        h = digest(src)
        current[key] = h
        if not dest.exists():
            actions.append(("COPY",src,dest))
        elif not dest.is_file():
            conflicts.append(dest)
        elif digest(dest) == h:
            continue
        elif upgrade and previous.get(key) == digest(dest):
            actions.append(("UPDATE",src,dest))
        else:
            conflicts.append(dest)
    if conflicts:
        raise FileExistsError("Conflicting files; back up and reconcile manually:\n" +
                              "\n".join(str(p) for p in conflicts))
    # Never delete obsolete files, even if they were previously tracked.
    stale = sorted(set(previous)-set(current))
    for key in stale:
        print(f"REVIEW obsolete tracked path (not deleted): {key}")
    for action,src,dest in actions:
        print(f"{'WOULD ' if dry_run else ''}{action} {dest}")
        if not dry_run:
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(src,dest)
    if not dry_run:
        # Preserve old hashes so obsolete paths are still visible on future installs.
        current = {**previous,**current}
        manifest.write_text(json.dumps({"schema":1,"files":current},indent=2)+"\n",encoding="utf-8")
    return target


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("--dry-run",action="store_true")
    p.add_argument("--upgrade",action="store_true")
    a=p.parse_args()
    install(a.project,a.dry_run,a.upgrade)
