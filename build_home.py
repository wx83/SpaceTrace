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

# ---- EgoForce preview sample for the Data section (data/ego.json + assets/ego/*.mp4): every input stream of one contact
import numpy as np
EG = "/home/ubuntu/datasets/EgoForce_mcap"; REC = "export/20261020/screw_in_lightbulb/DGJ_1211_E6/recording_000"; SID = "screw_in_lightbulb__DGJ_1211_E6__recording_000"
ann = json.load(open(f"{EG}/out/{SID}/annotation.json")); segs = [s for s in ann["segments"] if s.get("type") == "contact" and s.get("gemini", {}).get("confidence") == "high" and 1.5 < s["end_s"] - s["start_s"] < 5]
sgm = max(segs, key=lambda s: s["force_peak_N"]); a = max(0, sgm["start_s"] - 2); DUR = 8.0; NP = 140; hand = sgm["hand"]
tr = np.load(f"{EG}/{REC}/tactile_raw.npz"); im = np.load(f"{EG}/{REC}/imu.npz"); grid = np.linspace(a, a + DUR, NP)
def rs(t, v):
    t = np.asarray(t, float); v = np.asarray(v, float); k = np.isfinite(v); t, v = t[k], v[k]; o = np.argsort(t); return np.interp(grid, t[o], v[o])
def ang(q):  # rotation angle (deg) relative to the first sample of the window
    q = q / np.linalg.norm(q, axis=1, keepdims=True); d = np.abs(np.clip((q * q[0]).sum(1), -1, 1)); return np.degrees(2 * np.arccos(d))
r2 = lambda x: [round(float(v), 2) for v in x]
ff = tr[f"{hand}_force"].sum(2); bd = tr[f"{hand}_bend"]; t = tr[f"{hand}_t"]
qa = {}
for h in "LR":
    m = (tr[f"{h}_quat_t"] >= a) & (tr[f"{h}_quat_t"] <= a + DUR); qa[h] = r2(rs(tr[f"{h}_quat_t"][m], ang(tr[f"{h}_quat"][m].astype(float))))
pk = int(np.argmax(np.where((t >= sgm["start_s"]) & (t <= sgm["end_s"]), tr[f"{hand}_palm"].sum(1), -1)))
ego = {"task": "Screw in a light bulb", "hand": hand, "dur": DUR, "t0": round(a, 2), "seg": [round(sgm["start_s"] - a, 2), round(sgm["end_s"] - a, 2)],
       "others": [[h["hand"], round(h["start_s"] - a, 2), round(h["end_s"] - a, 2)] for h in ann["segments"] if h.get("type") == "contact" and h["end_s"] > a and h["start_s"] < a + DUR],
       "narration": sgm["gemini"]["narration"], "peak_N": sgm["force_peak_N"], "fingers": sgm["contact_fingers"], "rot_deg": sgm["glove_rot_deg"],
       "rates": {"cam": 30, "tactile": 228, "head_imu": 100, "wrist_imu": 40},
       "force": [r2(rs(t, ff[:, i])) for i in range(5)], "bend": [r2(rs(t, bd[:, i])) for i in range(5)],
       "palm": {h: r2(rs(tr[f"{h}_t"], tr[f"{h}_palm"].sum(1))) for h in "LR"}, "palm_px": r2(tr[f"{hand}_palm"][pk]), "rot": qa,
       "head_gyro": r2(rs(im["head_t"], np.linalg.norm(im["head_gyro"], axis=1))), "head_acc": r2(rs(im["head_t"], np.linalg.norm(im["head_accel"], axis=1))),
       "wrist_gyro": {"L": r2(rs(im["wrist_l_t"], np.linalg.norm(im["wrist_l_gyro"], axis=1))), "R": r2(rs(im["wrist_r_t"], np.linalg.norm(im["wrist_r_gyro"], axis=1)))}}
os.makedirs(f"{HERE}/assets/ego", exist_ok=True)
for src, dst, h in (("head_left", "head", 300), ("wrist_left", "wrist_l", 200), ("wrist_right", "wrist_r", 200)):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a), "-t", str(DUR), "-i", f"{EG}/{REC}/{src}.mp4", "-an", "-vf", f"fps=15,scale=-2:{h}", "-c:v", "libx264", "-crf", "29", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", f"{HERE}/assets/ego/{dst}.mp4"], check=True)
json.dump(ego, open(f"{HERE}/data/ego.json", "w"), separators=(",", ":"))
print({k: v for k, v in ego.items() if k in ("hand", "t0", "seg", "others", "narration", "peak_N", "fingers", "rot_deg")}, [os.path.getsize(f"{HERE}/assets/ego/{f}") // 1024 for f in os.listdir(f"{HERE}/assets/ego")], "max force", max(map(max, ego["force"])), "palm_px max", max(ego["palm_px"]))
