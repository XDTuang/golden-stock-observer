# -*- coding: utf-8 -*-
"""2026-12-30 盘前档：V3 页面验收（deploy 为根 · 生产态 .enc 解密路径）。
判据：V3 无「加载中」残留 / undefined=0 / [object Object]=0 / JS error=0；关键新判定读数命中。"""
import http.server, socketserver, threading, functools, os, json, io
from playwright.sync_api import sync_playwright

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, "deploy")
PORT = 8098
DK = json.load(io.open(os.path.join(BASE, ".secret", "keys.json"), encoding="utf-8"))["data_key"]


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    h = functools.partial(Q, directory=ROOT)
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", PORT), h)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def run():
    httpd = serve()
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context()
        sess = json.dumps({"level": "vip", "exp": None, "dk": DK, "ak": None, "at": 1})
        ctx.add_init_script("try{sessionStorage.setItem('ddb_session_v1', %s);}catch(e){}" % json.dumps(sess))
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{PORT}/review_v3/", wait_until="networkidle")
        pg.wait_for_timeout(4000)
        txt = pg.inner_text("body")
        print("[V3] loading=%d undefined=%d objectObject=%d JSerr=%d len=%d" % (
            txt.count("加载中"), txt.count("undefined"), txt.count("[object Object]"), len(errs), len(txt)))
        keys = ["低开偏弱", "3,541", "3,555", "30%–50%", "中性", "3,547.26", "计算机", "preopen", "12/29", "共振 6", "【结论】"]
        print("[V3] keywords:", {k: (k in txt) for k in keys})
        if errs:
            print("[V3] errs:", errs[:3])
        b.close()
    httpd.shutdown()


if __name__ == "__main__":
    run()
