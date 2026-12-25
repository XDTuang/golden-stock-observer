# -*- coding: utf-8 -*-
"""2026-12-25 盘前版：把 _b1225p_a/b/c 片段拼接写回 analysis.html（root + deploy 双写）。"""
import io
import os
import shutil
import time

from _b1225p_a import HEADER, S0, S05, S2, S3, S4
from _b1225p_b import S1, S11, S12, S5, S55, S6
from _b1225p_c import S71, S73, S74, S8, S9

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, "data", "daily_review", "analysis.html")
DEP = os.path.join(BASE, "deploy", "data", "daily_review", "analysis.html")


def main():
    src = io.open(ROOT, encoding="utf-8-sig").read()
    marker = "<!-- ═══════════════════════════════════════════════════════════════════════"
    i = src.find(marker)
    if i < 0:
        raise SystemExit("未找到头部注释锚点")
    prefix = src[:i]
    assert "</style>" in prefix[-200:], prefix[-200:]

    # 7.1b 板块技术块（收盘版 22:03 生成，数据日 12-24）原样保留
    b = src.find("<!-- ═══ 7.1b SECTOR-TECH-BEGIN")
    e = src.find("<!-- ═══ 7.1b SECTOR-TECH-END ═══ -->")
    if b < 0 or e < b:
        raise SystemExit("未找到 7.1b 切片")
    s71b = src[b:e + len("<!-- ═══ 7.1b SECTOR-TECH-END ═══ -->")]

    hhmm = time.strftime("%H:%M")
    body = (
        HEADER.rstrip("\n") + "\n"
        + "<!-- 0 结论先行 -->" + S0.rstrip("\n") + "\n\n"
        + "<!-- 0.5 深度判读 -->" + S05.rstrip("\n") + "\n\n"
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
        + s71b + "\n\n"
        + "<!-- 7.2 重点观测股 -->\n"
        + S73.rstrip("\n") + "\n\n"
        + S74.rstrip("\n") + "\n\n"
        + S8.rstrip("\n") + "\n\n"
        + S9.rstrip("\n") + "\n"
    )
    body = body.replace("2026-12-25 09:1x", "2026-12-25 " + hhmm)
    out = prefix + body
    io.open(ROOT, "w", encoding="utf-8-sig").write(out)
    os.makedirs(os.path.dirname(DEP), exist_ok=True)
    shutil.copyfile(ROOT, DEP)
    print("written", ROOT, len(out), "chars; deploy synced; hhmm", hhmm)


if __name__ == "__main__":
    main()
