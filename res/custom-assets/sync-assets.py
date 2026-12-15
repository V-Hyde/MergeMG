#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
素材同步脚本 —— 把「语义化素材目录」中的图片/音频同步到引擎实际读取的 UUID 文件。

背景
----
本项目是 Cocos Creator 编译后的产物。res/raw-assets/ 下的文件以 UUID 命名，
这些 UUID 是引擎识别资源的唯一主键，不能被重命名，否则游戏加载不到资源。

因此本项目采用「双层结构」：
    res/custom-assets/  = 给人看的语义化素材目录（fruit01.png、prize.png ...）
    res/raw-assets/     = 给引擎读的 UUID 资源目录（引擎只认这里）

使用方法
--------
1. 直接编辑 res/custom-assets/ 下的语义化素材（保持相同文件名和尺寸）。
2. 在项目根目录运行：
       python res/custom-assets/sync-assets.py
3. 脚本按 manifest.json 的映射，把素材覆盖到对应的 UUID 文件。
4. 刷新浏览器（强刷 Ctrl+F5 清缓存）即可看到效果。

常用参数
--------
    --dry-run     只预览将要同步的内容，不实际写入
    --only fruits 只同步某个分类（fruits / fruits-small / fruits-icon /
                  juice / ui / background / effects / digits / audio）
    --file fruits/fruit01.png   只同步指定的一个素材
    --check       校验所有素材的尺寸是否与引擎原始资源一致（不写入）

注意：同步会覆盖 res/raw-assets/ 中的原始文件。建议先备份整个 res/raw-assets 目录。
"""

import argparse
import hashlib
import json
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(HERE, os.pardir, os.pardir))
MANIFEST = os.path.join(HERE, "manifest.json")


def image_size(path):
    """读取 PNG 的宽高；非 PNG 返回 None。"""
    try:
        with open(path, "rb") as fh:
            head = fh.read(24)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
    except OSError:
        pass
    return None


def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest():
    if not os.path.isfile(MANIFEST):
        sys.exit("找不到 manifest.json：" + MANIFEST)
    with open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def resolve(project_root, rel):
    """manifest 中的相对路径统一相对项目根目录解析。"""
    return rel if os.path.isabs(rel) else os.path.join(project_root, rel)


def main():
    ap = argparse.ArgumentParser(description="同步语义化素材到引擎 UUID 资源")
    ap.add_argument("--dry-run", action="store_true", help="只预览，不写入")
    ap.add_argument("--only", metavar="CATEGORY", help="只同步指定分类")
    ap.add_argument("--file", metavar="REL_PATH", help="只同步指定素材（相对 custom-assets）")
    ap.add_argument("--check", action="store_true", help="仅校验尺寸一致性，不写入")
    args = ap.parse_args()

    data = load_manifest()
    files = data["files"]
    root = PROJECT_ROOT

    # 过滤
    if args.only:
        files = [f for f in files if f["category"] == args.only]
        if not files:
            sys.exit("没有找到分类为 '%s' 的素材。" % args.only)
    if args.file:
        target = args.file.replace("\\", "/").lstrip("./")
        files = [f for f in files if f["custom"].replace("\\", "/") == target]
        if not files:
            sys.exit("manifest 中没有素材：%s" % args.file)

    mode = "校验" if args.check else ("预览" if args.dry_run else "同步")
    print("模式：%s    项目根目录：%s" % (mode, root))
    print("共 %d 个素材待处理\n" % len(files))

    synced = skipped = problems = 0
    for item in files:
        src = resolve(root, os.path.join(data["customRoot"], item["custom"]))
        dst = resolve(root, item["engine"])

        if not os.path.isfile(src):
            print("  [缺失] %s  (源文件不存在)" % item["custom"])
            problems += 1
            continue
        if not os.path.isfile(dst):
            print("  [缺失] %s  (引擎目标文件不存在: %s)" % (item["custom"], item["engine"]))
            problems += 1
            continue

        # 尺寸校验（PNG）
        s_size, d_size = image_size(src), image_size(dst)
        if s_size is not None and d_size is not None and s_size != d_size:
            print("  [尺寸不符] %s  素材%s != 引擎%s  —— 已跳过（尺寸不一致会导致显示异常）"
                  % (item["custom"], s_size, d_size))
            problems += 1
            continue

        same = md5(src) == md5(dst)
        if args.check:
            status = "一致" if same else "有改动"
            print("  [%s] %s  %s -> %s" % (status, item["custom"], s_size or "", item["engine"]))
            if not same:
                skipped += 1
            continue

        if same:
            print("  [未变] %s" % item["custom"])
            skipped += 1
            continue

        if args.dry_run:
            print("  [预览] %s (%s) -> %s" % (item["custom"], item["label"], item["engine"]))
            synced += 1
            continue

        # 实际写入：保留目标文件权限，直接覆盖内容
        with open(src, "rb") as fsrc, open(dst, "wb") as fdst:
            fdst.write(fsrc.read())
        print("  [已同步] %-28s %-8s -> %s" % (item["custom"], item["label"], item["engine"]))
        synced += 1

    print("\n完成：同步 %d，跳过 %d，问题 %d。" % (synced, skipped, problems))
    if not args.dry_run and not args.check and synced:
        print("请刷新浏览器并强制清缓存（Ctrl+F5）查看效果。")


if __name__ == "__main__":
    main()
