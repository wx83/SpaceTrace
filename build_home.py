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

# ---- one real annotated moment for the Data section (data/anno.json + assets/anno_frame.jpg)
import glob, struct, shutil
T0 = 1667.833; LO = 3.0; HI = 9.0; MED = f"{AV}/hf_upload_v35/media/hd"; vid = d["meta"]["video"]; ev = {}
for c in d["cards"]:
    for e in c["ev"]: ev[e["id"]] = e
E = list(ev.values()); f = lambda e, k: float(e[k]); inwin = lambda e: f(e, "t1") >= T0 - LO and f(e, "t0") <= T0 + HI
mask = next(e for e in E if e["kind"] == "object_mask_anchor" and abs(f(e, "t0") - T0) < .05); mr = json.loads(mask["raw"])
mv = next(e for e in E if e["kind"] in ("object_move", "object_location_transition") and json.loads(e["raw"]).get("object_name") == mr["name"] and f(e, "t0") - 2 <= T0 <= f(e, "t1") + 2); mvr = json.loads(mv["raw"])
sg = next(e for e in E if e["kind"] == "task_step" and f(e, "t0") <= T0 <= f(e, "t1"))
seg = lambda e: {"t0": round(f(e, "t0") - T0, 2), "t1": round(f(e, "t1") - T0, 2), "text": e["text"].replace("sound: ", "")}
an = {"task": d["meta"]["name"], "t": T0, "lo": -LO, "hi": HI, "frame": "assets/anno_frame.jpg", "goal": d["meta"]["goal"],
      "object": {"name": mr["name"], "bbox": [round(v / 1408, 4) for v in mr["bbox_1408"]], "fixture": mr["fixture_kind"], "xyz": [round(v, 2) for v in mr["xyz"]]},
      "move": {"from": mvr["from_fixture_kind"], "to": mv["text"].split("→")[-1].strip(" ]"), "start": [round(v, 2) for v in mvr["start_xyz"]], "end": [round(v, 2) for v in mvr["end_xyz"]], "t0": round(f(mv, "t0") - T0, 2), "t1": round(f(mv, "t1") - T0, 2)},
      "subgoal": seg(sg), "narr": sorted([seg(e) for e in E if e["kind"] == "action_narration" and inwin(e)], key=lambda s: s["t0"]),
      "sound": sorted([seg(e) for e in E if e["kind"] == "sound_event" and inwin(e)], key=lambda s: s["t0"]),
      "track": [seg(e) for e in E if e["kind"] == "object_visible_track" and inwin(e) and mr["name"] in e["text"]][:1]}
shutil.copyfile(f"{MED}/frames/{vid}/{int(round(T0 * 1000))}_raw.jpg", f"{HERE}/assets/anno_frame.jpg")
clip = None
for p in glob.glob(f"{MED}/hdepic_e/{vid}/*.mp4"):
    b = os.path.basename(p)[:-4].split("_")
    if len(b) == 2 and b[0].isdigit() and b[1].isdigit() and int(b[0]) / 1000 <= T0 - LO and int(b[1]) / 1000 >= T0 + HI: clip = (p, int(b[0]) / 1000); break
if clip:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(T0 - LO - clip[1]), "-t", str(LO + HI), "-i", clip[0], "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    s = struct.unpack(f"<{len(raw) // 2}h", raw); n = 160; k = max(1, len(s) // n); pk = [max(abs(v) for v in s[i * k:(i + 1) * k] or [0]) for i in range(n)]; mx = max(pk) or 1
    an["wave"] = [round(v / mx, 3) for v in pk]
json.dump(an, open(f"{HERE}/data/anno.json", "w"), ensure_ascii=False)
print(json.dumps({k: v for k, v in an.items() if k != "wave"}, ensure_ascii=False)[:1800], "wave", len(an.get("wave", [])))
