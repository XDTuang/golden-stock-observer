# -*- coding: utf-8 -*-
"""12-30 盘前档：回填 daily_macro 的 us.calendar.indicators['CPI 同比']
（第 18 版缺失；沿用登记行模板，days_ago=20，与 check_macro_freshness [2/6] 对齐）
写 root + deploy 各两份（latest + 当日件），JSON 无 BOM。
"""
import io, json, shutil, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FILES = [
    "output/daily_macro_latest.json",
    "output/daily_macro_2026-12-30.json",
    "deploy/output/daily_macro_latest.json",
    "deploy/output/daily_macro_2026-12-30.json",
]
entry = [{
    "event": "美国11月CPI年率未季调(%)",
    "value": "3.7",
    "forecast": "3.7",
    "previous": "—",
    "importance": 2,
    "release_date": "2026-12-10",
    "release_time": "21:30",
    "days_ago": 20,
    "is_fresh": False,
    "source": "news_backfill",
    "note": "源侧（百度经济日历）本轮未返回该行；沿用登记行（值 3.7 未变，公布日 2026-12-10，龄期 20 天），新闻轨佐证：东财财经早餐 12-11「美国11月CPI同比增长3.7%，符合市场预期」",
}]

for rel in FILES:
    p = os.path.join(ROOT, rel)
    with io.open(p, encoding="utf-8") as f:
        d = json.load(f)
    cal = d["us"]["calendar"]["indicators"]
    cal["CPI 同比"] = json.loads(json.dumps(entry))
    with io.open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    print("ok", rel, "keys", len(cal), "bytes", os.path.getsize(p))

# 根→deploy 再次对齐（防顺序写错）
shutil.copy2(os.path.join(ROOT, "output/daily_macro_latest.json"), os.path.join(ROOT, "deploy/output/daily_macro_latest.json"))
shutil.copy2(os.path.join(ROOT, "output/daily_macro_2026-12-30.json"), os.path.join(ROOT, "deploy/output/daily_macro_2026-12-30.json"))
print("sync done")
