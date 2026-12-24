# -*- coding: utf-8 -*-
"""2026-12-24 盘前档：定向密文化（只处理本档改动过的受保护产物）。"""
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tool.protect_assets import DEPLOY, load_key, seal, unseal

BASE = os.path.dirname(os.path.abspath(__file__))
RELS = [
    "data/daily_review/analysis.html",
    "output/cross_analysis.json",
    "output/obs_panel.json",
    "output/obs_scenarios.json",
    "output/v3_reasoning_latest.json",
    "output/feed_review_latest.json",
]
key = load_key()
for rel in RELS:
    rp = os.path.join(BASE, rel)
    dp = os.path.join(DEPLOY, rel)
    data = open(rp, "rb").read()
    if os.path.exists(dp):
        assert open(dp, "rb").read() == data, ("root/deploy 明文不一致", rel)
    blob = seal(key, data)
    assert unseal(key, blob) == data
    for tgt in (rp + ".enc", dp + ".enc"):
        os.makedirs(os.path.dirname(tgt), exist_ok=True)
        with open(tgt, "wb") as f:
            f.write(blob)
    assert open(rp + ".enc", "rb").read() == open(dp + ".enc", "rb").read()
    for p in (rp, dp):
        if os.path.exists(p):
            os.remove(p)
    print("sealed", rel, len(data), "->", len(blob), hashlib.md5(blob).hexdigest()[:8])
print("done", len(RELS))
