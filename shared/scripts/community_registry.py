"""Declarative community profiles: no remote downloads, executable templates or auto-approval."""
import argparse
import json
import math
from pathlib import Path
import re
import tempfile

SHARED = Path(__file__).resolve().parents[1]
REGISTRY = SHARED / "community-profiles"
KIND_PROFILE = {"lab":"lab-report","project":"classic-technical",
                "survey":"classic-technical","research":"scientific-article"}
ID_PATTERN = r"[a-z0-9]+(?:-[a-z0-9]+)*"
FIELDS = {"schema","id","title","course","kinds","base_profile","layout","provenance","notes"}


def text(value, name, maximum=500):
    if not isinstance(value,str) or not value.strip() or len(value)>maximum or any(ord(c)<32 for c in value):
        raise ValueError(f"Invalid {name}")
    return value


def validate(profile):
    if not isinstance(profile,dict) or set(profile)!=FIELDS or type(profile["schema"]) is not int or profile["schema"]!=1:
        raise ValueError("Invalid profile schema or unknown fields")
    if not re.fullmatch(ID_PATTERN,text(profile["id"],"id",80)):
        raise ValueError("Invalid profile ID")
    text(profile["title"],"title",120)
    course = profile["course"]
    if course is not None and (not isinstance(course,str) or not re.fullmatch(r"[A-Z]{2}\d{3}",course)):
        raise ValueError("Invalid course code")
    kinds = profile["kinds"]
    if not isinstance(kinds,list) or not kinds or any(not isinstance(k,str) or k not in KIND_PROFILE for k in kinds):
        raise ValueError("Unknown report kind")
    if len(kinds)!=len(set(kinds)) or any(KIND_PROFILE[k]!=profile["base_profile"] for k in kinds):
        raise ValueError("Duplicate kind or incompatible base profile")
    layout = profile["layout"]
    if not isinstance(layout,dict) or not layout or set(layout)-{"margins_mm","main_font"}:
        raise ValueError("Only nonempty margin/font overrides are supported")
    if "margins_mm" in layout:
        m=layout["margins_mm"]
        if not isinstance(m,list) or len(m)!=4 or any(type(x) not in (int,float) or not math.isfinite(x) or not 10<=x<=50 for x in m):
            raise ValueError("Margins must be [left,right,top,bottom] in 10–50 mm")
    if "main_font" in layout and (not isinstance(layout["main_font"],str) or not re.fullmatch(r"[A-Za-z0-9 .-]{1,100}",layout["main_font"].strip())):
        raise ValueError("Invalid font family")
    p = profile["provenance"]
    if not isinstance(p,dict) or set(p)!={"type","description","license","redistribution_confirmed"}:
        raise ValueError("Provenance required")
    if p["type"] not in ("original","sample-inspired") or p["license"]!="MIT" or p["redistribution_confirmed"] is not True:
        raise ValueError("Only original or permitted sample-inspired MIT profiles accepted")
    text(p["description"],"provenance description")
    notes=profile["notes"]
    if not isinstance(notes,list) or not notes or len(notes)>10:
        raise ValueError("Provide 1–10 advisory notes")
    for note in notes:
        text(note,"note")
    return profile


def load(directory=REGISTRY):
    directory=Path(directory)
    if not directory.is_dir():
        raise ValueError("Profile registry directory missing")
    result={}
    for path in sorted(directory.glob("*.json")):
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Profile must be a regular file: {path.name}")
        if path.stat().st_size>32_768:
            raise ValueError(f"Profile too large: {path.name}")
        profile=validate(json.loads(path.read_text(encoding="utf-8")))
        if path.stem!=profile["id"] or profile["id"] in result:
            raise ValueError("Filename/ID mismatch or duplicate ID")
        result[profile["id"]]=profile
    if not result:
        raise ValueError("No community profiles")
    return result


def candidates(kind=None,course=None,has_sample=False,directory=REGISTRY):
    if kind not in KIND_PROFILE:
        return []
    matches=[p for p in load(directory).values()
             if kind in p["kinds"] and (p["course"] is None or p["course"]==course)]
    matches.sort(key=lambda p:(p["course"] is None,p["id"]))
    return [{"id":p["id"],"title":p["title"],"base_profile":p["base_profile"],
             "requires_explicit_review":True,
             "action":"review lecturer sample first" if has_sample else "optional community suggestion"}
             for p in matches]


def create(profile_id,output,reviewed=False,metadata=None,backend="latex",directory=REGISTRY):
    if reviewed is not True:
        raise ValueError("Review the assignment and any lecturer sample before using --reviewed")
    profile=load(directory).get(profile_id)
    if not profile:
        raise ValueError("Unknown community profile")
    from uit_report import new_report
    # Only validated, declarative values enter the existing layout pipeline.
    with tempfile.TemporaryDirectory() as tmp:
        layout_path=Path(tmp)/"layout.json"
        layout_path.write_text(json.dumps({"reviewed":True,**profile["layout"]}),encoding="utf-8")
        result=new_report(profile["base_profile"],output,metadata,layout_path,backend)
    output=Path(output)
    (output/"community-profile.json").write_text(json.dumps(profile,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (output/"HANDOFF.md").open("a",encoding="utf-8") as stream:
        stream.write(f"\nCommunity profile: {profile_id}. User/agent confirmed review of the layout suggestion; this is not an official requirement or verified visual match. Lecturer template overrides it.\n")
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    v=sub.add_parser("validate")
    v.add_argument("--directory",type=Path,default=REGISTRY)
    l=sub.add_parser("list")
    l.add_argument("--kind",choices=KIND_PROFILE)
    l.add_argument("--course")
    l.add_argument("--sample",action="store_true")
    n=sub.add_parser("new")
    n.add_argument("profile_id")
    n.add_argument("output",type=Path)
    n.add_argument("--reviewed",action="store_true")
    n.add_argument("--metadata",type=Path)
    n.add_argument("--format",choices=("latex","docx"),default="latex")
    a=p.parse_args()
    try:
        if a.command=="validate":
            print(f"Validated {len(load(a.directory))} profile(s); rights and visual review require maintainer checks.")
        elif a.command=="list":
            data=candidates(a.kind,a.course.upper() if a.course else None,a.sample) if a.kind else list(load().values())
            print(json.dumps(data,ensure_ascii=False,indent=2))
        else:
            print(create(a.profile_id,a.output,a.reviewed,a.metadata,a.format))
    except (ValueError,OSError,ImportError) as exc:
        p.exit(1,f"Error: {exc}\n")


if __name__=="__main__":
    main()
