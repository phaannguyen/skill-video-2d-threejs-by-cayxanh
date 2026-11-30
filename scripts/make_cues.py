#!/usr/bin/env python3
"""Compile phrase/action plan into frame cues after narration timing is known."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("project", type=Path)
args = parser.parse_args()
root = args.project.resolve()
script = json.loads((root / "script.json").read_text(encoding="utf-8"))
timeline = json.loads((root / "timeline.json").read_text(encoding="utf-8"))
plan = json.loads((root / "cue-plan.json").read_text(encoding="utf-8"))["cues"]
words_path = root / "words.json"
words_data = json.loads(words_path.read_text(encoding="utf-8")) if words_path.exists() else {"estimated": True, "words": []}
fps = timeline["fps"]
texts = {str(x["id"]): x["text"] for x in script["lines"]}
times = {str(x["id"]): x for x in timeline["lines"]}
words = {}
for word in words_data.get("words", []):
    words.setdefault(str(word["line_id"]), []).append(word)

cues = {}
for item in plan:
    name = item["id"]
    line_id = str(item["line_id"])
    phrase = item["phrase"]
    if name in cues:
        raise ValueError(f"Duplicate cue id: {name}")
    text = texts[line_id]
    occurrence = item.get("occurrence", 1)
    if occurrence < 1:
        raise ValueError(f"Occurrence must be positive: {name}")
    at = -1
    search_from = 0
    for _ in range(occurrence):
        at = text.find(phrase, search_from)
        if at < 0:
            raise ValueError(f"Phrase not found in line {line_id}: {phrase!r}")
        search_from = at + len(phrase)
    before = len(text[:at].split())
    total = len(text.split())
    interval = times[line_id]
    if not words_data.get("estimated") and before < len(words.get(line_id, [])):
        frame = round(words[line_id][before]["start"] * fps)
        estimated = False
    else:
        frame = interval["from"] + round(before / total * (interval["to"] - interval["from"]))
        estimated = True
    cues[name] = {
        "line_id": item["line_id"], "phrase": phrase, "frame": frame,
        "visual_action": item["visual_action"], "estimated": estimated,
    }
(root / "cues.json").write_text(json.dumps(cues, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"cues={len(cues)} estimated={sum(x['estimated'] for x in cues.values())}")
