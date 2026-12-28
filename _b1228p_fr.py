# -*- coding: utf-8 -*-
"""2026-12-28 盘前档：把 V3 的 ai_synthesis 同步写入 feed_review_latest / feed_review_2026-12-25（root+deploy）。"""
import io
import json
import os
import shutil
import time

ROOT = os.path.dirname(os.path.abspath(__file__))
GEN = time.strftime("%Y-%m-%d %H:%M") + "（08:40 盘前推演档）"
v3 = json.load(io.open(os.path.join(ROOT, "output/v3_reasoning_latest.json"), encoding="utf-8"))
ai = v3["ai_synthesis"]
win = json.load(io.open(os.path.join(ROOT, "output/window_latest.json"), encoding="utf-8"))
wkeys = ("generated_at", "session", "data_date", "for_date", "data_date_note", "warnings", "span", "span_days", "display_days")
for rel in ("output/feed_review_latest.json", "output/feed_review_2026-12-25.json"):
    p = os.path.join(ROOT, rel)
    d = json.load(io.open(p, encoding="utf-8"))
    d["data_date"] = "2026-12-25"
    d["for_date"] = "2026-12-28"
    d["generated_at"] = GEN
    if isinstance(win, dict):
        d["window"] = {k: win.get(k) for k in wkeys}
    d["ai_synthesis"] = json.loads(json.dumps(ai))
    d["pending_ai"] = False
    with io.open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    dep = os.path.join(ROOT, "deploy", rel)
    os.makedirs(os.path.dirname(dep), exist_ok=True)
    shutil.copyfile(p, dep)
    print("written", rel, d["ai_synthesis"]["meta"]["mode"], d["ai_synthesis"]["meta"]["quadrant"], d["generated_at"])
