"""Install the entire suite into a project without overwriting user files."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]


def install(project, dry_run=False):
    target = Path(project).resolve() / ".agents"
    pairs = []
    for directory in ("skills", "shared"):
        for src in sorted((ROOT / directory).rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts and src.suffix != ".pyc":
                dest = target / src.relative_to(ROOT)
                if src.resolve() != dest.resolve():
                    pairs.append((src, dest))
    if not pairs:
        raise RuntimeError("Run installer from an independent suite checkout")
    conflicts = [dest for src, dest in pairs if dest.exists() and
                 (not dest.is_file() or src.read_bytes() != dest.read_bytes())]
    if conflicts:
        raise FileExistsError("Conflicting files; back up and remove only suite-owned files first:\n" +
                              "\n".join(str(p) for p in conflicts))
    for src, dest in pairs:
        if not dest.exists():
            print(f"{'WOULD COPY' if dry_run else 'COPY'} {dest}")
            if not dry_run:
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dest)
    return target


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("project", type=Path)
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    install(a.project, a.dry_run)
