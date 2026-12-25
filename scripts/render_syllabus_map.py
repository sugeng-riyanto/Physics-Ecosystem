#!/usr/bin/env python3
"""Render the public Markdown map from the same dataset the dashboard uses."""
import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
index = json.loads((root / "data/syllabi.json").read_text(encoding="utf-8"))
# English guidance for the public map. The app keeps the Indonesian text in data/syllabi.json.
guidance = json.loads((root / "data/doc-guidance-en.json").read_text(encoding="utf-8"))["syllabus_map"]
target = root / "docs/SYLLABUS-MAP.md"
out = [
    "# Physics Ecosystem | Syllabus Map", "",
    "This is an original production map for books and videos, not an official syllabus "
    "transcript or a certified learning-outcome crosswalk. Check the official source for the exact "
    "scope, wording, level, and examination year. Guidance is in English; Indonesian curriculum and "
    "competition topic names and local-language learning entries remain in Bahasa Indonesia.", "",
    "Source registry: [Syllabus References](SYLLABUS-REFERENCES.md). "
    "Checklist marks are personal progress stored in Creator Studio, not in this file.", "",
    "Practical preparation is a set of original teaching activities. Check the assessment route; classroom demos and enrichment are not automatically exam requirements.", "",
    "| Programme | Language | Topics | Sections |", "| --- | --- | ---: | ---: |",
]
for s in index:
    total = sum(len(t["sections"]) for t in s["topics"])
    out.append(f'| [{s["title"]}](#{s["id"]}) | {s["language"].upper()} | {len(s["topics"])} | {total} |')

for s in index:
    out.extend(["", '<a id="' + s["id"] + '"></a>', "## " + s["title"], ""])
    out.extend([f'[Official source]({s["source_url"]})', ""])
    if s["id"] in guidance["production_references"]:
        out.extend([guidance["production_references"][s["id"]], ""])
    for i, t in enumerate(s["topics"], start=1):
        out.extend([f'### {i}. {t["title"]}', ""])
        for j, section in enumerate(t["sections"], start=1):
            out.append(f'{j}. {section["title"]}')
            if t.get("practical"):
                labels = ("Activity", "Evidence") if s["language"] == "id" else ("Task", "Evidence")
                english = guidance["practical_sections"].get(section["id"], section)
                out.append(f'   - **{labels[0]}:** {english["practical_task"]}')
                out.append(f'   - **{labels[1]}:** {english["practical_evidence"]}')
        out.append("")
expected = "\n".join(out).rstrip() + "\n"

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true", help="Fail if the checked-in map is stale.")
if parser.parse_args().check:
    if not target.exists() or target.read_text(encoding="utf-8") != expected:
        raise SystemExit("docs/SYLLABUS-MAP.md is stale; run python3 scripts/render_syllabus_map.py")
else:
    target.write_text(expected, encoding="utf-8")
