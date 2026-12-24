# -*- coding: utf-8 -*-
"""2026-12-24 盘前版：把 _b1224p_a/b/c 片段拼接写回 analysis.html（root + deploy）。"""
import os
import shutil
from _b1224p_a import HEADER, S0, S05, S1, S11, S12, S2, S3
from _b1224p_b import S4, S5, S55, S6
from _b1224p_c import S71, S73, S74, S8, S9

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, "data", "daily_review", "analysis.html")
DEP = os.path.join(BASE, "deploy", "data", "daily_review", "analysis.html")


def main():
    src = open(ROOT, encoding="utf-8-sig").read()
    marker = "<!-- ═══════════════════════════════════════════════════════════════════════"
    i = src.find(marker)
    if i < 0:
        raise SystemExit("未找到头部注释锚点")
    prefix = src[:i]
    assert "</style>" in prefix[-200:], prefix[-200:]

    body = (
        HEADER.rstrip("\n") + "\n"
        + "<!-- 0 结论先行 -->\n" + S0.rstrip("\n") + "\n\n"
        + S05.rstrip("\n") + "\n\n"
        + S1.rstrip("\n") + "\n\n"
        + S11.rstrip("\n") + "\n\n"
        + S12.rstrip("\n") + "\n\n"
        + S2.rstrip("\n") + "\n\n"
        + S3.rstrip("\n") + "\n\n"
        + S4.rstrip("\n") + "\n\n"
        + S5.rstrip("\n") + "\n\n"
        + S55.rstrip("\n") + "\n\n"
        + S6.rstrip("\n") + "\n\n"
        + S71.rstrip("\n") + "\n\n"
        + "<!-- 7.2 重点观测股 -->\n"
        + S73.rstrip("\n") + "\n\n"
        + S74.rstrip("\n") + "\n\n"
        + S8.rstrip("\n") + "\n\n"
        + S9.rstrip("\n") + "\n"
    )
    out = prefix + body
    with open(ROOT, "w", encoding="utf-8-sig") as f:
        f.write(out)
    os.makedirs(os.path.dirname(DEP), exist_ok=True)
    shutil.copyfile(ROOT, DEP)
    print("written", ROOT, len(out), "chars; deploy synced")


if __name__ == "__main__":
    main()
