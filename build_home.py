#!/usr/bin/env python3
"""Extra data for the single-page home: data/climb.json (one task's exam trace per model) and assets/clips/*.mp4 (short silent loops for the data wall).
Reads the QA-review build and the QA-at-a-glance sample (both read-only). usage: python build_home.py"""
import json, os, subprocess, collections
AV = "/home/ubuntu/av_eval"; QR = f"{AV}/repo/tools/hfverify/qa_review/space/data"; GL = f"{AV}/repo/tools/hfverify/qa_glance/space"
HERE = os.path.dirname(os.path.abspath(__file__)); TASK = "tortilla"
d = json.load(open(f"{QR}/{TASK}.json")); LV = ["L1", "L2", "L3", "L4"]; V = {"correct": 1, "wrong": 0}
skills = []; out = {"task": d["meta"]["name"], "goal": d["meta"]["goal"], "dataset": d["meta"]["ds"], "models": {}}
for sv, name in (("g4", "Gemini 4"), ("qwen3o", "Qwen3-Omni"), ("avf", "AV-Flamingo")):
    rows = []
    for c in d["cards"]:
        for a in c["answers"]:
            if a["solver"] != sv or a["tier"] is None: continue
            if not ((c["layer"] != "L4" and a["variant"] == "") or (c["layer"] == "L4" and a["variant"] == "filt")): continue
            if c["skill"] not in skills: skills.append(c["skill"])
            rows.append((c["layer"] == "L4", a["turn"], LV.index(c["layer"]), skills.index(c["skill"]), int(a["tier"]), V.get(a["verdict"], 2)))
    rows.sort(); out["models"][name] = [list(r[2:]) for r in rows]
out["skills"] = skills
json.dump(out, open(f"{HERE}/data/climb.json", "w"), separators=(",", ":"))
print({k: len(v) for k, v in out["models"].items()}, len(skills), "skills")
# clips: one per task from the glance sample, 4 s silent loops
os.makedirs(f"{HERE}/assets/clips", exist_ok=True); seen = set(); n = 0; meta = []
for c in json.load(open(f"{GL}/data.json"))["cards"]:
    if c["mtype"] != "video" or c["modality"] == "sound only" or c["task"] in seen or n >= 16: continue
    dst = f"{HERE}/assets/clips/c{n:02d}.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{GL}/{c['media']}", "-t", "4", "-an", "-vf", "scale=-2:240,fps=15,crop='min(iw,384)':240", "-c:v", "libx264", "-crf", "31", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", dst])
    if r.returncode == 0 and os.path.getsize(dst) > 5000: seen.add(c["task"]); n += 1; meta.append({"f": os.path.basename(dst), "ds": c["ds"], "task": c["task"]})
json.dump(meta, open(f"{HERE}/data/clips.json", "w"))
print(n, "clips", sum(os.path.getsize(f"{HERE}/assets/clips/{m['f']}") for m in meta) // 1024, "KB", collections.Counter(m["ds"] for m in meta))
