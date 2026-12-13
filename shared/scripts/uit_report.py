"""Student-friendly entry point for local report tools (Python 3.10+)."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import sys
from student_config import metadata, layout, write_metadata, write_layout

SHARED = Path(__file__).resolve().parents[1]


def profiles():
    return json.loads((SHARED / "templates/registry.json").read_text(encoding="utf-8"))["profiles"]


def new_report(profile, output, metadata_path=None, layout_path=None, backend="latex"):
    if profile not in profiles():
        raise ValueError(f"Unknown profile: {profile}")
    values, overrides = metadata(metadata_path), layout(layout_path)
    if backend == "docx":
        from docx_scaffold import create_docx
        return create_docx(profile, output, values, overrides)
    if backend != "latex":
        raise ValueError("Unsupported backend")
    from scaffold import scaffold
    scaffold(profile, output)
    write_metadata(output, values)
    write_layout(output, overrides)
    return Path(output) / "main.tex"


def doctor():
    return {"python": sys.version.split()[0],
            "commands": {c: shutil.which(c) is not None for c in ("xelatex","latexmk","bibtex","soffice")},
            "optional_modules": {m: importlib.util.find_spec(m) is not None for m in ("fitz","docx")},
            "note": "Presence checks only; use build and visual QA to verify output."}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor")
    sub.add_parser("profiles")
    from route import ROUTES
    plan = sub.add_parser("plan", help="Suggest a route; inspect actual assignment before writing")
    plan.add_argument("request")
    plan.add_argument("--kind", choices=ROUTES)
    plan.add_argument("--course")
    plan.add_argument("--sample", action="store_true")
    i = sub.add_parser("install")
    i.add_argument("project", type=Path)
    i.add_argument("--dry-run", action="store_true")
    i.add_argument("--upgrade", action="store_true")
    agents = sub.add_parser("install-agents", help="Opt-in Codex custom roles")
    agents.add_argument("project", type=Path)
    agents.add_argument("--dry-run", action="store_true")
    agents.add_argument("--upgrade", action="store_true")
    d = sub.add_parser("demo")
    d.add_argument("profile", choices=profiles())
    d.add_argument("output", type=Path)
    n = sub.add_parser("new")
    n.add_argument("profile", choices=profiles())
    n.add_argument("output", type=Path)
    n.add_argument("--metadata", type=Path)
    n.add_argument("--layout", type=Path)
    n.add_argument("--format", choices=["latex","docx"], default="latex")
    b = sub.add_parser("build")
    b.add_argument("project", type=Path)
    b.add_argument("--strict", action="store_true")
    t = sub.add_parser("inspect")
    t.add_argument("pdf", type=Path)
    t.add_argument("output", type=Path)
    q = sub.add_parser("qa")
    q.add_argument("pdf", type=Path)
    q.add_argument("output", type=Path)
    q.add_argument("--render", action="store_true")
    a = p.parse_args(argv)
    try:
        if a.command == "doctor":
            print(json.dumps(doctor(), indent=2))
        elif a.command == "profiles":
            print(json.dumps(profiles(), ensure_ascii=False, indent=2))
        elif a.command == "plan":
            from route import route
            print(json.dumps(route(a.request,a.kind,a.course,a.sample), ensure_ascii=False, indent=2))
        elif a.command == "install":
            from install import install
            print(install(a.project, a.dry_run, a.upgrade))
        elif a.command == "install-agents":
            from install_agents import install_agents
            print(install_agents(a.project,a.dry_run,a.upgrade))
        elif a.command == "demo":
            from demo import create_demo
            print(create_demo(a.profile,a.output))
        elif a.command == "new":
            print(new_report(a.profile,a.output,a.metadata,a.layout,a.format))
        elif a.command == "build":
            from build import build
            build(a.project,a.strict)
        elif a.command == "inspect":
            from inspect_template import save_observations
            save_observations(a.pdf,a.output)
            print(a.output)
        elif a.command == "qa":
            from pdf_qa import inspect
            result = inspect(a.pdf,a.output,a.render)
            print(json.dumps(result,ensure_ascii=False,indent=2))
    except (OSError, ValueError, RuntimeError, ImportError) as exc:
        p.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
