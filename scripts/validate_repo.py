"""Validate issue forms, issue-template config, workflows and Markdown links.

Makes no network requests. Requires PyYAML (pip install pyyaml).
Usage: python scripts/validate_repo.py [repo_root]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
FORM_TYPES = {"markdown", "textarea", "input", "dropdown", "checkboxes"}
SECRET = re.compile(r"ugpt_(live|test)_[A-Za-z0-9]{6,}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}")
errors: list[str] = []


def err(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


def template_dirs():
    for d in (ROOT / ".github" / "ISSUE_TEMPLATE", ROOT / "ISSUE_TEMPLATE"):
        if d.is_dir():
            yield d


def check_issue_forms() -> int:
    count = 0
    for d in template_dirs():
        for f in sorted(d.glob("*.y*ml")):
            data = yaml.safe_load(f.read_text(encoding="utf-8"))
            count += 1
            if f.stem == "config":
                if not isinstance(data.get("blank_issues_enabled"), bool):
                    err(f, "blank_issues_enabled must be a boolean")
                for link in data.get("contact_links", []):
                    if not {"name", "url", "about"} <= set(link):
                        err(f, f"contact link missing name/url/about: {link}")
                    elif not link["url"].startswith("https://"):
                        err(f, f"contact link must use https: {link['url']}")
                continue
            for key in ("name", "description", "body"):
                if not data.get(key):
                    err(f, f"missing top-level {key!r}")
            ids = set()
            has_input = False
            for i, el in enumerate(data.get("body", [])):
                t = el.get("type")
                if t not in FORM_TYPES:
                    err(f, f"body[{i}] has invalid type {t!r}")
                    continue
                attrs = el.get("attributes", {})
                if t == "markdown":
                    if not attrs.get("value"):
                        err(f, f"body[{i}] markdown needs attributes.value")
                    continue
                has_input = True
                if not attrs.get("label"):
                    err(f, f"body[{i}] needs attributes.label")
                eid = el.get("id")
                if eid:
                    if not re.fullmatch(r"[A-Za-z0-9_-]+", eid):
                        err(f, f"body[{i}] id {eid!r} has invalid characters")
                    if eid in ids:
                        err(f, f"duplicate id {eid!r}")
                    ids.add(eid)
                if t == "dropdown" and not attrs.get("options"):
                    err(f, f"body[{i}] dropdown needs options")
                if t == "checkboxes" and not all("label" in o for o in attrs.get("options", [])):
                    err(f, f"body[{i}] checkbox options need labels")
            if not has_input:
                err(f, "form has no input fields")
    return count


def check_workflows() -> int:
    count = 0
    wf_dir = ROOT / ".github" / "workflows"
    for f in sorted(wf_dir.glob("*.y*ml")) if wf_dir.is_dir() else []:
        count += 1
        data = yaml.safe_load(f.read_text(encoding="utf-8"))
        on = data.get("on", data.get(True))  # PyYAML parses bare `on` as True
        if not on:
            err(f, "missing trigger (on:)")
        perms = data.get("permissions")
        if not isinstance(perms, dict) or perms.get("contents") != "read":
            err(f, "top-level permissions must set contents: read")
        elif any(v == "write" for v in perms.values()):
            err(f, "top-level permissions must not grant write access")
        for name, job in (data.get("jobs") or {}).items():
            if not job.get("runs-on"):
                err(f, f"job {name!r} missing runs-on")
            if not job.get("steps"):
                err(f, f"job {name!r} has no steps")
    return count


def check_markdown() -> int:
    count = 0
    link = re.compile(r"\]\(([^)\s]+)\)")
    for f in sorted(ROOT.rglob("*.md")):
        if any(p in {".git", "node_modules"} for p in f.parts):
            continue
        count += 1
        text = f.read_text(encoding="utf-8")
        if SECRET.search(text):
            err(f, "possible secret in file")
        for target in link.findall(text):
            if target.startswith(("http://",)):
                err(f, f"insecure link {target}")
            if target.startswith(("https://", "mailto:", "#")):
                continue
            path = (f.parent / target.split("#")[0]).resolve()
            if not path.exists():
                err(f, f"broken relative link {target}")
    return count


forms = check_issue_forms()
workflows = check_workflows()
docs = check_markdown()
for e in errors:
    print(f"ERROR {e}")
print(f"checked {forms} issue template files, {workflows} workflows, {docs} Markdown files: {len(errors)} error(s)")
sys.exit(1 if errors else 0)
