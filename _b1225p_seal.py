# -*- coding: utf-8 -*-
"""2026-12-25 盘前档：定向密文化（仅对明文与现有 .enc 不一致的受保护产物重加密；其余保持原样）。"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tool.protect_assets import DEPLOY, load_key, seal, unseal

BASE = os.path.dirname(os.path.abspath(__file__))
files = json.load(open(os.path.join(DEPLOY, "auth", "protected.json"), encoding="utf-8"))["files"]
key = load_key()
resealed, kept, synced = [], [], []
for rel in files:
    rp = os.path.join(BASE, rel)
    dp = os.path.join(DEPLOY, rel)
    data = None
    for p in (rp, dp):
        if os.path.exists(p) and not p.endswith(".enc"):
            data = open(p, "rb").read()
            break
    if data is None:
        # 只有 .enc：保证 root/deploy 一致
        if os.path.exists(rp + ".enc") and os.path.exists(dp + ".enc"):
            if open(rp + ".enc", "rb").read() != open(dp + ".enc", "rb").read():
                open(dp + ".enc", "wb").write(open(rp + ".enc", "rb").read())
                synced.append(rel)
        continue
    need = False
    for tgt in (rp, dp):
        ep = tgt + ".enc"
        if not os.path.exists(ep):
            need = True
            break
        try:
            if unseal(key, open(ep, "rb").read()) != data:
                need = True
                break
        except Exception:
            need = True
            break
    if not need:
        kept.append(rel)
        continue
    blob = seal(key, data)
    assert unseal(key, blob) == data
    for tgt in (rp, dp):
        os.makedirs(os.path.dirname(tgt), exist_ok=True)
        with open(tgt + ".enc", "wb") as f:
            f.write(blob)
    assert open(rp + ".enc", "rb").read() == open(dp + ".enc", "rb").read()
    for p in (rp, dp):
        if os.path.exists(p):
            os.remove(p)
    resealed.append((rel, len(data), hashlib.md5(blob).hexdigest()[:8]))
for x in resealed:
    print("resealed", x)
print("kept(unchanged)", len(kept), "synced", synced)
print("done resealed", len(resealed))
