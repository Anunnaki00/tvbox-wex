#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
镜像上游 TVBox 配置到本地 config.json。
- 拉取 SRC_URL 指向的远程配置，做 JSON 合法性与基本结构校验；
- 校验通过才覆盖写入 config.json；上游失败 / 非法 JSON 则保留旧产物并退出非零，
  避免把仓库里已可用的配置冲成空文件或报错内容。
- 原样搬运，不筛选、不改写站点与解析器。
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone, timedelta

SRC_URL = os.environ.get("SRC_URL", "").strip()
OUT_FILE = os.environ.get("OUT_FILE", "config.json").strip() or "config.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"


def fail(msg):
    print(f"[mirror] 放弃更新，保留现有产物：{msg}", file=sys.stderr)
    sys.exit(1)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,*/*"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def main():
    if not SRC_URL:
        fail("缺少 SRC_URL 环境变量")

    print(f"[mirror] 拉取上游：{SRC_URL}")
    try:
        raw = fetch(SRC_URL)
    except Exception as e:
        fail(f"拉取失败：{e}")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        fail(f"上游返回不是合法 JSON：{e}")

    if not isinstance(data, dict):
        fail("上游配置根节点不是对象")
    sites = data.get("sites")
    if not isinstance(sites, list) or not sites:
        fail("上游 sites 为空或格式异常")

    lives = data.get("lives") or []
    parses = data.get("parses") or []
    spider = data.get("spider")

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    bj = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S")
    print(f"[mirror] 写入 {OUT_FILE} 完成（北京时间 {bj}）")
    print(f"[mirror] 站点 {len(sites)} | 直播 {len(lives)} | 解析 {len(parses)} | spider={'有' if spider else '无'}")


if __name__ == "__main__":
    main()
