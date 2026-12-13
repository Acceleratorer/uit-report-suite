"""Opt-in installation of Codex custom roles; never change config.toml."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parents[1] / "native-agents"
MANIFEST = ".uit-report-agents.json"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def install_agents(project, dry_run=False, upgrade=False):
    root = Path(project).resolve()
    target = root / ".codex" / "agents"
    def guard(path):
        for part in (path,*path.parents):
            if part == root:
                break
            if part.is_symlink():
                raise ValueError(f"Refusing symlink: {part}")
            if part != path and part.exists() and not part.is_dir():
                raise ValueError(f"Not a directory: {part}")
    manifest = target / MANIFEST
    guard(manifest)
    previous = {}
    if manifest.exists():
        obj = json.loads(manifest.read_text(encoding="utf-8"))
        if obj.get("schema") != 1 or not isinstance(obj.get("files"),dict):
            raise ValueError("Invalid agent manifest")
        previous = obj["files"]
    sources = sorted(SOURCE.glob("uit-*.toml"))
    if not sources:
        raise RuntimeError("Native role assets missing")
    actions, conflicts, current = [], [], {}
    for src in sources:
        dest = target/src.name
        guard(dest)
        current[src.name] = digest(src)
        if src.resolve() == dest.resolve():
            raise ValueError("Install from a separate suite checkout")
        if not dest.exists():
            actions.append((src,dest))
        elif not dest.is_file():
            conflicts.append(dest)
        elif digest(dest) == current[src.name]:
            continue
        elif upgrade and previous.get(src.name) == digest(dest):
            actions.append((src,dest))
        else:
            conflicts.append(dest)
    if conflicts:
        raise FileExistsError("Conflicting agent files; reconcile manually:\n" +
                              "\n".join(str(p) for p in conflicts))
    for src,dest in actions:
        print(f"{'WOULD COPY' if dry_run else 'COPY'} {dest}")
        if not dry_run:
            target.mkdir(parents=True,exist_ok=True)
            shutil.copy2(src,dest)
    if not dry_run:
        target.mkdir(parents=True,exist_ok=True)
        manifest.write_text(json.dumps({"schema":1,"files":{**previous,**current}},
                                       indent=2)+"\n",encoding="utf-8")
    return target


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("project",type=Path)
    p.add_argument("--dry-run",action="store_true")
    p.add_argument("--upgrade",action="store_true")
    a=p.parse_args()
    print(install_agents(a.project,a.dry_run,a.upgrade))
