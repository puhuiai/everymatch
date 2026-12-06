#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""校验 GitHub Release 资产的 SHA-256 是否与 SHA256SUMS manifest 一致。

用法：
    verify_release_assets.py <assets_dir> [--tag TAG]

退出码：
    0 = 全部匹配
    1 = 有不匹配 / 缺失文件
    2 = 找不到 manifest（视为失败，因为无法证明产物完整性）
结果同时写入 GITHUB_STEP_SUMMARY（若环境变量存在）。
"""
import hashlib
import os
import re
import sys

MANIFEST_GLOB = re.compile(r"^SHA256SUMS(?:[-_.][A-Za-z0-9._-]*)?$", re.I)
# 接受 SHA256SUMS / SHA256SUMS.txt / SHA256SUMS-1.5.0.sha256 等命名。
# 旧正则 ^SHA256SUMS.*\.txt$ 只认带 .txt 的，Release 里上传无扩展名的 SHA256SUMS 时
# 会被当成「未找到清单」而判失败（内容其实合规），造成假失败。
LINE_RE = re.compile(r"^([0-9a-fA-F]{64})\s+[*]?\s*(.+?)\s*$")


def sha256_file(path, chunk=1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def basename_any(p):
    r"""同时兼容 / 和 \ 分隔的路径（manifest 里可能混有 Windows 绝对路径）。"""
    return re.split(r"[\\/]", p.replace("\\", "/"))[-1].strip()


def parse_manifest(path):
    rows = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = LINE_RE.match(line)
            if not m:
                continue
            rows.append((m.group(1).lower(), m.group(2).strip()))
    return rows


def main():
    if len(sys.argv) < 2:
        print("用法: verify_release_assets.py <assets_dir> [--tag TAG]")
        return 2
    assets_dir = sys.argv[1]
    tag = ""
    if "--tag" in sys.argv:
        i = sys.argv.index("--tag")
        if i + 1 < len(sys.argv):
            tag = sys.argv[i + 1]

    if not os.path.isdir(assets_dir):
        print(f"目录不存在: {assets_dir}")
        return 2

    files = sorted(os.listdir(assets_dir))
    manifests = [f for f in files if MANIFEST_GLOB.match(f)]
    if not manifests:
        print(f"未找到 SHA256SUMS 清单（目录内: {', '.join(files)}）")
        print("无法证明产物完整性，判定失败。")
        return 2

    results = []
    hard_fail = 0
    for mf in manifests:
        rows = parse_manifest(os.path.join(assets_dir, mf))
        if not rows:
            print(f"{mf}: 清单为空或格式无法解析")
            hard_fail += 1
            continue
        for expect, raw_name in rows:
            name = basename_any(raw_name)
            target = os.path.join(assets_dir, name)
            if not os.path.isfile(target):
                results.append((mf, name, "缺失", expect, "-"))
                hard_fail += 1
                continue
            actual = sha256_file(target)
            ok = (actual == expect)
            results.append((mf, name, "一致" if ok else "不一致", expect, actual))
            if not ok:
                hard_fail += 1

    listed = {basename_any(r[1]) for r in results}
    unlisted = [f for f in files if not MANIFEST_GLOB.match(f) and f not in listed]

    # ---- 控制台输出 ----
    print(f"清单: {', '.join(manifests)}")
    print(f"校验 {len(results)} 项，失败 {hard_fail} 项")
    for mf, name, state, exp, act in results:
        print(f"  [{state}] {name}")
        if state != "一致":
            print(f"      expect {exp}")
            print(f"      actual {act}")
    if unlisted:
        print(f"未列入清单的资产（仅提示，不判失败）: {', '.join(unlisted)}")

    # ---- Step Summary ----
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as f:
            f.write(f"## 发行包校验 · {tag or 'release'}\n\n")
            f.write(f"- 清单文件：`{', '.join(manifests)}`\n")
            f.write(f"- 校验项：{len(results)}，失败：{hard_fail}\n\n")
            f.write("| 资产 | 结果 | SHA-256 |\n|:---|:---|:---|\n")
            for mf, name, state, exp, act in results:
                mark = "PASS" if state == "一致" else f"**{state}**"
                shown = (act if state == "一致" else exp)[:16] + "..."
                f.write(f"| `{name}` | {mark} | `{shown}` |\n")
            if unlisted:
                f.write(f"\n未列入清单：{', '.join('`%s`' % u for u in unlisted)}（仅提示）\n")

    return 0 if hard_fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
