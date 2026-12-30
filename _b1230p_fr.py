# -*- coding: utf-8 -*-
"""2026-12-30 盘前档：把 V3 的 ai_synthesis 同步写入 feed_review_latest / feed_review_2026-12-29（root+deploy），
并刷新 window（取 window_latest.json）与 prediction（新判定口径：中性 / bias_score 0）。"""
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

PRED = {
    "bias": "中性",
    "bias_score": 0,
    "reasons": [
        "A股 12/29 内部修复：31 席 +67.09 亿（13 进 18 出）、涨跌比 1.63、情绪 52、成交 11,645.6 亿",
        "外锚存储链二次转弱：美股 12/29 存储四线 −2.86%（MU −4.54%）、光通信 −1.80%、今晨 SK하이닉스 −3.37%",
        "板块技术 L4 首现 1 席（计算机）+ L3 3 席（食品饮料、银行、石油石化）；四象限 6/4/7/14（纯语料侧）",
    ],
    "t1_focus": [
        "上证开盘落点是否在 3,541–3,555（低开偏弱基准）；一级证伪线 3,547.26（12/29 低）",
        "计算机（+46.07 亿）/ 通信（+48.42 亿）/ 电子（+20.37 亿）资金能否连续第 2–3 日为正",
        "7.1 ① 计算机 L4 可执行（4,009.90 站上 EMA20 3,988.65）的持续性；② 电子能否收复 EMA20 6,206.50",
        "KOSPI / SK하이닉스 / 삼성전자 盘中（08:43 为 −1.26% / −3.37% / −2.48%）与 10Y 美债 5.04%（12-28）",
        "第 13 批集采 28 品种 12/30 开始投标报名（医药生物 背离 B）；A股 12/30 解禁 222.06 亿元",
    ],
    "risks": [],
    "pending_ai": False,
}

for rel in ("output/feed_review_latest.json", "output/feed_review_2026-12-29.json"):
    p = os.path.join(ROOT, rel)
    d = json.load(io.open(p, encoding="utf-8"))
    d["data_date"] = "2026-12-29"
    d["for_date"] = "2026-12-30"
    d["generated_at"] = GEN
    if isinstance(win, dict):
        d["window"] = {k: win.get(k) for k in wkeys}
    d["ai_synthesis"] = json.loads(json.dumps(ai))
    d["prediction"] = json.loads(json.dumps(PRED))
    d["pending_ai"] = False
    with io.open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    dep = os.path.join(ROOT, "deploy", rel)
    os.makedirs(os.path.dirname(dep), exist_ok=True)
    shutil.copyfile(p, dep)
    print("written", rel, d["ai_synthesis"]["meta"]["mode"], d["ai_synthesis"]["meta"]["quadrant"], d["generated_at"])
