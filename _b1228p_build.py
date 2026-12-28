# -*- coding: utf-8 -*-
"""2026-12-28 盘前版：拼接 _b1228p_a/b/c + 保留旧页 1/1.1/1.2/3 段，写回 analysis.html（root + deploy 双写）。
7.1b / 7.2 由 build_sector_tech.py / build_obs_section.py 随后注入（本脚本只留锚点）。"""
import io
import os
import shutil
import time

from _b1228p_a import HEADER, S0, S05, S2, S4
from _b1228p_b import S5, S55, S6
from _b1228p_c import S71, S73, S74, S8, S9

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, "data", "daily_review", "analysis.html")
DEP = os.path.join(BASE, "deploy", "data", "daily_review", "analysis.html")


def cut(src, a, b):
    i = src.find(a)
    j = src.find(b, i + len(a)) if i >= 0 else -1
    if i < 0 or j < 0:
        raise SystemExit("切片失败: %r .. %r (i=%d j=%d)" % (a, b, i, j))
    return src[i:j]


def main():
    src = io.open(ROOT, encoding="utf-8-sig").read()
    marker = "<!-- ═══════════════════════════════════════════════════════════════════════"
    i = src.find(marker)
    if i < 0:
        raise SystemExit("未找到头部注释锚点")
    prefix = src[:i]
    assert "</style>" in prefix[-200:], prefix[-200:]

    s1 = cut(src, "<!-- 1 当日 A 股走势总结 -->", "<!-- 1.1 当日 TOP10 -->")
    s11 = cut(src, "<!-- 1.1 当日 TOP10 -->", "<!-- 1.2 当日金钻 -->")
    s12 = cut(src, "<!-- 1.2 当日金钻 -->", "<!-- 2 日韩股市与商品利率 -->")
    s3 = cut(src, "<!-- 3 隔夜美股复盘 -->", "<!-- 4 重点宏观 -->")
    # 这四段沿用 12/25 收盘版正文，仅把段首标记改成本档 preopen-0840
    s1 = s1.replace('data-version="close-2225"', 'data-version="preopen-0840"', 1)
    s11 = s11.replace('data-version="close-2225"', 'data-version="preopen-0840"', 1)
    s12 = s12.replace('data-version="close-2225"', 'data-version="preopen-0840"', 1)
    s3 = s3.replace('data-version="close-2225"', 'data-version="preopen-0840"', 1)

    hhmm = time.strftime("%H:%M")
    body = (
        HEADER.rstrip("\n") + "\n"
        + "<!-- 0 结论先行 -->" + S0.rstrip("\n") + "\n\n"
        + "<!-- 0.5 深度判读 -->" + S05.rstrip("\n") + "\n\n"
        + s1.rstrip("\n") + "\n\n"
        + s11.rstrip("\n") + "\n\n"
        + s12.rstrip("\n") + "\n\n"
        + S2.rstrip("\n") + "\n\n"
        + s3.rstrip("\n") + "\n\n"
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
    body = body.replace("2026-12-28 09:xx", "2026-12-28 " + hhmm)
    body = body.replace("2026-12-28 08:5x", "2026-12-28 " + hhmm)
    out = prefix + body
    io.open(ROOT, "w", encoding="utf-8-sig").write(out)
    os.makedirs(os.path.dirname(DEP), exist_ok=True)
    shutil.copyfile(ROOT, DEP)
    print("written", ROOT, len(out), "chars; deploy synced; hhmm", hhmm)


if __name__ == "__main__":
    main()
