#!/usr/bin/env python3
"""Generate the depth guide from the same profiles consumed by Creator Studio."""
import argparse
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
profiles = json.loads((root / "data/learning-depth.json").read_text(encoding="utf-8"))
programmes = json.loads((root / "data/syllabi.json").read_text(encoding="utf-8"))
# English guidance for the public guide. The app keeps the Indonesian text in data/learning-depth.json.
guidance = json.loads((root / "data/doc-guidance-en.json").read_text(encoding="utf-8"))["learning_depth"]
target = root / "docs/LEARNING-DEPTH.md"
content = [
    "# Learning Depth | Command Words and Practical Work",
    "",
    "A production guide for Physics Ecosystem. It complements the [syllabus map](SYLLABUS-MAP.md) and is not a mark scheme, a prescribed exam progression, or a complete list of curriculum outcomes.",
    "",
    "## Design rules",
    "",
    "- We use the [revised Bloom taxonomy](https://doi.org/10.1207/s15430421tip4104_2): **Basic** (Remember/Understand), **Intermediate** (Apply/Analyze), and **Advanced** (Evaluate/Create). These are working groups, not rigid prerequisite stages. Also name the type of knowledge in the lesson: factual, conceptual, procedural, or metacognitive.",
    "- A command word tells the learner what kind of answer to provide. It does not by itself determine the depth. Explaining a memorized fact and explaining unfamiliar data take different kinds of reasoning. Check the evidence the learner must produce.",
    "- Basic/Intermediate/Advanced are independent of exam year, age group, Core/Supplement, AS/A Level, SL/HL, class, or competition stage. Keep these scope labels separate. Video duration (5/10/15 minutes) is also an independent choice.",
    "- Start each video with one objective. Show a phenomenon or dataset, pause for a task, then demonstrate the reasoning. Introduce one visual change at a time. Where a physical demo is not appropriate, use supplied data, animation, or a supervised setup.",
    "",
    "## Example: one topic, three levels",
    "",
    "| Level | Pendulum and measurement | What counts as success |",
    "| --- | --- | --- |",
    "| Basic | Identify a complete oscillation and label the turning points and mean position. | The learner labels the motion correctly and explains what a period measures. |",
    "| Intermediate | Compare provided times for ten oscillations and calculate the mean period. | The learner shows working, units and a reason for timing several oscillations. |",
    "| Advanced | Compare two measurement methods and plan a fair test of how length affects period. | The learner justifies a controlled range, repeated readings, uncertainty handling and the limit of the conclusion. |",
    "",
]
labels_en = ("Depth", "Command words / prompts", "Key content", "Practical work", "Evidence of learning")
labels_id = ("Depth", "Task or practice verbs (ID)", "Core concepts", "Practical work", "Evidence of understanding")
basis_en = {
    "official_examples": "Selected official command words; the levels and lesson tasks are ours.",
    "teaching_prompts": "Teaching prompts; no subject-specific command glossary verified here.",
    "curriculum_verbs": "Curriculum competency verbs and teaching prompts; not an exam glossary."
}
basis_id = {
    "official_examples": "Selected official command words; the levels and lesson tasks are ours.",
    "teaching_prompts": "Practice verbs, not official exam command words.",
    "curriculum_verbs": "Competency and practice verbs, not an exam command-word glossary."
}
for s in programmes:
    row = profiles[s["id"]]
    ind = row["language"] == "id"
    labels = labels_id if ind else labels_en
    names = ["Basic", "Intermediate", "Advanced"]
    basis = (basis_id if ind else basis_en)[row["command_basis"]]
    english = guidance.get(s["id"], row)
    content.extend([
        "## " + s["title"], "",
        f'[Official source]({row["source_url"]}) · {basis}', "",
        english["command_note"], "", english["practical_context"], "",
        "| " + " | ".join(labels) + " |", "| " + " | ".join(["---"] * len(labels)) + " |"
    ])
    for name, depth in zip(names, ["basic", "intermediate", "advanced"]):
        t = row["levels"][depth]
        text = english["levels"][depth] if ind else t
        fields = (name, ", ".join(t["commands"]), text["priority"], text["practical"], text["evidence"])
        content.append("| " + " | ".join(x.replace("|", "\\|") for x in fields) + " |")
    content.append("")
expected = "\n".join(content).rstrip() + "\n"
p = argparse.ArgumentParser()
p.add_argument("--check", action="store_true")
if p.parse_args().check:
    if not target.exists() or target.read_text(encoding="utf-8") != expected:
        raise SystemExit("docs/LEARNING-DEPTH.md is stale; run python3 scripts/render_learning_depth.py")
else:
    target.write_text(expected, encoding="utf-8")
