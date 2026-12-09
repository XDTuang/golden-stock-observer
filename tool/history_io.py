#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""金钻池历史快照读取（明文优先 + .enc 回退）

为什么必须有 .enc 回退（2026-12-09 定案 · R-43/R-45 治本）：
  每日链 update_data.sh 的执行顺序是
    Step 2.5  build_gd_history.py --append      ← 读明文 output/golden_diamond_history.json
    Step ~168 tool/protect_assets.py --encrypt --purge  ← 加密并**删除明文**
  ⇒ 次日盘后链跑到 Step 2.5 时明文已被删，--append 从**空历史**起步
    ⇒ 只写当日 1 个快照（1 日桩）⇒ 历史逐日自我坍缩（R-43，连续 3 日复发）；
    ⇒ review_fetch_price_pool.py 直接 FileNotFoundError，整个复盘链断裂。

  本模块把 .enc 确立为**权威副本**，明文降级为「可选缓存」：
    - 明文在 ⇒ 直接读明文（最快路径）
    - 明文缺失 ⇒ 解 .enc 回退（root 与 deploy 两侧都尝试）
  这样 seal 照常 purge 明文，`.enc` 仍承载完整历史，链路不再依赖明文存活。

口径纪律：本模块**只改「从哪里读历史」，不改任何统计口径、阈值或角色定义**。
"""
import json
import os
import sys

EMPTY = {"snapshots": {}, "trading_days": []}


def _tool_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(os.path.dirname(here), "tool")


def _enc_candidates(history_path):
    """history_path 的所有 .enc 候选：同目录 .enc、root .enc、deploy .enc。"""
    cands = [history_path + ".enc"]
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rel = os.path.relpath(history_path, base) if history_path.startswith(base) else None
    if rel:
        cands.append(os.path.join(base, rel + ".enc"))
        cands.append(os.path.join(base, "deploy", rel + ".enc"))
    seen, out = set(), []
    for c in cands:
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def load_history(history_path):
    """返回 history dict。读取顺序：明文 → .enc(root) → .enc(deploy)；全不可用返回空骨架。"""
    if os.path.exists(history_path):
        try:
            with open(history_path, encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print("  ⚠️ 明文历史解析失败（%s），尝试 .enc 回退：%s" % (history_path, e))

    for enc in _enc_candidates(history_path):
        if not os.path.exists(enc):
            continue
        try:
            td = _tool_dir()
            if td not in sys.path:
                sys.path.insert(0, td)
            import protect_assets as PA
            key = PA.load_key()
            with open(enc, "rb") as f:
                plain = PA.unseal(key, f.read())
            data = json.loads(plain.decode("utf-8"))
            print("  ℹ️ 明文历史缺失，已从 .enc 回退：%s（%d 快照）"
                  % (enc, len(data.get("snapshots") or {})))
            return data
        except Exception as e:
            print("  ⚠️ .enc 回退失败（%s）：%s" % (enc, e))

    print("  ⚠️ 明文与 .enc 均不可用 ⇒ 历史将以空骨架起步（可能产生 1 日桩）")
    raise RuntimeError(
        "金钻池历史不可用：明文 %s 与全部 .enc 候选均缺失或无法解密。"
        "（数据缺失必须显式报错，禁止以空历史静默产出 1 日桩）" % history_path)
