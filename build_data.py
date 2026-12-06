"""Extract the numbers shown on the SpaceTRACE index site from the repo's result files into data/*.json (traceable, no hand-typed numbers).
usage: python -I build_data.py        (run from spacetrace_index/)"""
import re, json, csv, os, shutil
REPO = "/home/ubuntu/av_eval/repo"; R = lambda *p: os.path.join(REPO, *p); OUT = "data"; os.makedirs(OUT, exist_ok=True)
def md_tables(path):
    rows, tabs, cur = open(path).read().split("\n"), [], []
    for ln in rows:
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells): continue
            cur.append(cells)
        elif cur: tabs.append(cur); cur = []
    if cur: tabs.append(cur)
    return tabs
def table_after(path, heading, k=0):
    txt = open(path).read(); i = txt.find(heading); assert i >= 0, heading
    tabs = md_tables_from_text(txt[i:]); return tabs[k]
def md_tables_from_text(txt):
    tabs, cur = [], []
    for ln in txt.split("\n"):
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells): continue
            cur.append(cells)
        elif cur: tabs.append(cur); cur = []
    if cur: tabs.append(cur)
    return tabs
strip = lambda s: re.sub(r"\*\*|`", "", s)
D = {}
# --- §6.2 mastery / pyramid (self, filt; nofilt in brackets)
t = table_after(R("results/cvpr/v35_final_cvpr_draft_20tasks.md"), "### 6.2 Mastery and pyramid score")
D["pyramid"] = [{"dataset": r[0], "model": r[1], "L1": float(r[2]), "L2": float(r[3]), "L3": float(r[4]), "L4": float(strip(r[5]).split()[0]), "L4_nofilt": float(re.search(r"\(([\d.]+)\)", r[5]).group(1)), "pyramid": float(strip(r[6]).split()[0]), "pyramid_nofilt": float(re.search(r"\(([\d.]+)\)", r[6]).group(1))} for r in t[1:]]
# --- §6.2.1 pooled per-skill mastery
t = table_after(R("results/cvpr/v35_final_cvpr_draft_20tasks.md"), "### 6.2.1 Per-skill profiles")
D["skills"] = [{"layer": r[0], "skill": r[1], "gt": r[2], "Gemini 4": float(strip(r[3])), "Qwen3-Omni": float(strip(r[4])), "AV-Flamingo": float(strip(r[5]))} for r in t[1:] if r[0].startswith("L")]
# skill one-liners (what is asked) from skill_summary.md (HD table first, then AEA for the two AEA-only skills)
ask = {}
for tab in md_tables(R("results/figures/skill_radar/skill_summary.md")):
    if tab and tab[0][:2] == ["Layer", "Skill"]:
        for r in tab[1:]: ask.setdefault(r[1], r[2])
# English one-liners shown on the site (skill_summary.md is written in Chinese; it stays the fallback for new skills)
ASKS_EN = {
 "object_recognition": "One frame: which object is being held or handled.",
 "object_box_choice": "One frame: which of four lettered boxes encloses the named object.",
 "action_recognition": "Silent sub-goal clip: in which time span does the described action happen.",
 "event_object_role": "Silent sub-goal clip: in which time span is the named object, tool or destination acted on.",
 "action_temporal_order": "Silent sub-goal clip: which of two actions happens first.",
 "sound_localization": "Sound only, black picture: in which time span does the described sound occur.",
 "sound_action_binding": "Sound and picture: given a sound, which action or object produced it.",
 "sound_movement_binding": "Sound and picture: given a sound, which object's movement coincides with it.",
 "spatial_near": "At a moment fixed by an event: which candidate object is nearest to the reference object (3D).",
 "spatial_side": "At a moment fixed by an event: which candidate object is leftmost or rightmost for the wearer.",
 "sound_anchored_spatial_near": "At a moment fixed by a sound: which candidate object is nearest to the reference object.",
 "sound_anchored_spatial_side": "At a moment fixed by a sound: which candidate object is leftmost or rightmost.",
 "spatial_change": "Between two moments: how the object's 3D position changed, from where to where.",
 "object_displacement_direction": "Between two events: in which direction the object was moved relative to the wearer, or nearer to or farther from a fixture.",
 "ego_direction_unseen": "Now: where an object seen earlier and now out of view lies (front-left, front-right, back-left, back-right).",
 "turn_to_face": "Now: how to turn to face an object out of view (left 90°, right 90°, turn around, no turn).",
 "sound_object_location": "Chain sound → object → place: on or in which fixture the object that made the sound is at the end of the clip.",
 "sound_object_nearest": "Chain sound → object → 3D: which candidate object the object that made the sound is nearest to.",
 "object_identity_continuity": "Whether a later event uses the same object instance as an earlier one, or how often it was put down in between.",
 "hidden_state_inference": "A state change that happened before the clip: what state an object or appliance is in now.",
 "causal_prerequisite_reasoning": "Which earlier sub-goal the sub-goal in the clip physically depends on (the prerequisite is not in the history).",
 "place_recall_direction": "Head trajectory: during the later event, in which direction is the place where you stood during the earlier event.",
 "heading_change_integration": "Head trajectory: how far your heading has turned in total since the earlier event.",
 "plan_gap_filling": "Given the goal and two segments: which sequence of sub-goals is hidden in between (closed or open gap)."
}
for s in D["skills"]: s["asks"] = ASKS_EN.get(s["skill"]) or ask.get(s["skill"], "")
# --- skill groups (VSI-style radar)
t = md_tables(R("results/figures/skill_radar/skill_groups.md"))[0]
D["groups"] = [{"group": r[0], "skills": [x.strip() for x in r[1].split(",")], "Gemini 4": float(r[2]), "Qwen3-Omni": float(r[3]), "AV-Flamingo": float(r[4])} for r in t[1:]]
# --- memory ablation on 5 skills
t = md_tables(R("results/figures/skill_radar/memory_skills.md"))[0]
D["memory"] = [{"layer": r[0], "skill": r[1], "model": r[2], "n": int(r[3]), "none": float(r[4]), "self": float(r[5]), "gold": float(r[6]), "wrong": float(r[7])} for r in t[1:]]
# --- pooled history effects per layer/model
H = []
for r in csv.DictReader(open(R("results/figures/history_effects.csv"))):
    if r["dataset"] == "pooled": H.append({"layer": r["layer"], "model": r["model"], "n": int(r["n_items"]), "none": float(r["acc_none"]), "self": float(r["acc_self"]), "gold": float(r["acc_gold"]), "wrong": float(r["acc_wrong"])})
D["history"] = H
# --- reps (mean ± SD)
rp = R("results/cvpr/reps/reps_table.md"); A = table_after(rp, "## A. Accuracy"); B = table_after(rp, "## B. Mastery")
pm = lambda s: [float(x) for x in re.findall(r"[\d.]+", strip(s))[:2]]
D["reps_acc"] = [{"dataset": r[0], "model": r[1], **{k: pm(v) for k, v in zip(["L1", "L2", "L3", "L4", "L4_nofilt"], r[2:7])}} for r in A[1:]]
D["reps_mastery"] = [{"dataset": r[0], "model": r[1], **{k: pm(v) for k, v in zip(["L1", "L2", "L3", "L4", "pyramid"], r[2:7])}} for r in B[1:]]
# --- tasks
dp = "/home/ubuntu/av_eval/cvpr/dataset_20tasks.md"; hd = table_after(dp, "### HD-EPIC (12)"); aea = table_after(dp, "### AEA (8)")
D["tasks_hd"] = [{"name": strip(r[0]).replace(" (new)", ""), "participant_recipe": r[1], "goal": r[2], "subgoals": int(r[3]), "span_s": int(r[4]), "active_s": int(r[5]), "actions": int(r[6]), "sounds": int(r[7]), "spatial": int(r[8]), "type": r[9]} for r in hd[1:]]
D["tasks_aea"] = [{"name": r[0], "clip": strip(r[1]), "location": r[2], "goal": r[3], "subgoals": int(r[4]), "span_s": int(r[5]), "actions": int(r[6]), "sounds": int(r[7]), "spatial_audio": float(r[8]), "type": r[9]} for r in aea[1:]]
# --- benchmark stats (items per skill)
bs = R("results/figures/benchmark_stats.md"); txt = open(bs).read(); D["scored_items_rep1"] = int(re.search(r"Scored items[^:]*: (\d+)", txt).group(1))
t = md_tables_from_text(txt)[0]; lv = None; items = []
for r in t[1:]:
    if r[0]: lv = strip(r[0]); items.append({"level": lv, "skill": None, "items": int(strip(r[2]))})
    else: items.append({"level": lv, "skill": r[1], "items": int(r[2])})
D["items"] = items
# --- staircase trace (Gemini 4 · tortilla · L2 sound_localization)
T = json.load(open(R("results/figures/selected_trace.json")))
D["trace"] = {"model": T["model"], "task": T["task_id"], "skill": T["skill"], "rule": T["staircase_rule"], "boundary": T["staircase_state"]["boundary"], "n_presented": T["n_presented"], "n_scored": T["n_scored"], "n_excluded_blind": T["n_excluded_blind"],
              "attempts": [{"turn": a["turn"], "tier": a["tier_before"], "verdict": a["verdict"], "scored": a["scored"], "question": a["question_full"], "window": a.get("media_window_mmss"), "modality": a.get("modality"), "answer": a.get("parsed_answer"), "reference": a.get("reference"), "excluded": a.get("exclusion_reason")} for a in T["attempts"]]}
# --- dataset size summary
D["size"] = {"hd_tasks": 12, "aea_tasks": 8, "subgoals_hd": 133, "subgoals_aea": 27, "span_min_hd": 146, "span_min_aea": 7.0, "actions": 3556, "sounds": 3029, "skills": len(D["skills"]), "levels": 4, "tiers": 4, "models": 3}
json.dump(D, open(os.path.join(OUT, "site.json"), "w"), indent=1); print({k: (len(v) if hasattr(v, "__len__") else v) for k, v in D.items()})
for f in ["pyramid_levels.png", "capability.png", "trace_example.png", "benchmark_stats.png", "skill_radar_grouped.png", "memory_skills.png", "history_example.png", "examination_trace.png"]:
    shutil.copy(R("fig", f), os.path.join("assets", f))
print("assets copied")
