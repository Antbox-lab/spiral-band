#!/usr/bin/env python3
"""推 GitHub 之前的渲染自检（真管线：GFM -> HTML 文本节点 -> MathJax）。

检查五类问题，任何一类不为 0 就退出码 1，别推：
  1. 断裂：公式被 Markdown 的强调/链接/表格切开（文本节点内 $ 数为奇数）
  2. 禁用宏：宿主没定义的 \\lvert \\tfrac \\square \\Big 之类
  3. 反斜杠+ASCII 标点：\\{ \\# \\% \\; \\! 等会被 Markdown 先吃掉反斜杠
  4. 裸星号 *：与别的 * 配对成 <em>，把 ^* 打坏
  5. 表格行内裸竖线 |、尖括号 < > 后紧跟字母
另外核三件事：图链指向的仓内文件是否存在、根目录是否只放白名单文件、每个 md 是否含制表符。

用法：python3 check/render_check.py [--net]
  --net            额外用 HEAD 请求核外链图是否可取
环境：pip install markdown-it-py；MathJax 校验需 node + mathjax-full
"""
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MATH = re.compile(r"\$\$[\s\S]*?\$\$|\$[^$\n]+\$")

BANNED_MACROS = [
    r"\lvert", r"\rvert", r"\tfrac", r"\dfrac", r"\square", r"\Box",
    r"\checkmark", r"\qed", r"\Big", r"\big", r"\left\{", r"\right\{",
]

ASCII_PUNCT = set("!#%&*,.:;?@[]{}|~'\"+-=()/<>`")

ROOT_ALLOWED = {
    "README.md", "PAPER.md", "THEOREMS.md", "CHANGELOG.md", "CITATION.cff",
    "LICENSE", "论文_中文.md",
}
ROOT_ALLOWED_DIRS = {"papers", "code", "check", "figs", "licenses"}


def md_files():
    out = subprocess.run(["git", "-c", "core.quotepath=false", "ls-files", "*.md"], cwd=ROOT,
                         capture_output=True, text=True).stdout
    return [f for f in out.split("\n") if f.strip()]


def render_nodes(src):
    """按 GFM 渲染，返回带打断标记的文本节点。缺 markdown-it 时返回 None。"""
    try:
        from markdown_it import MarkdownIt
    except ImportError:
        return None
    from html.parser import HTMLParser

    html = MarkdownIt("commonmark").enable(["table", "strikethrough"]).render(src)

    class P(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.nodes, self.cur = [], []

        def flush(self):
            if self.cur:
                self.nodes.append("".join(self.cur))
                self.cur = []

        def handle_data(self, d):
            self.cur.append(d)

        def handle_starttag(self, tag, attrs):
            self.flush()
            if tag in ("em", "strong", "code", "a", "del"):
                self.cur.append("§%s§" % tag)

        def handle_endtag(self, tag):
            self.flush()

        def close(self):
            super().close()
            self.flush()

    p = P()
    p.feed(html)
    p.close()
    return p.nodes


def scan_file(path):
    src = open(os.path.join(ROOT, path), encoding="utf-8").read()
    lines = src.split("\n")
    stat = dict(frag=0, broken=0, macro=0, punct=0, star=0, pipe=0, angle=0, tab=0)
    details = []

    # 1. 断裂（整文件渲染后看）
    nodes = render_nodes(src)
    marks = []
    if nodes is not None:
        for n in nodes:
            if n.count("$") % 2 == 1 and "$" in n:
                stat["broken"] += 1
                marks.append(n.strip()[:90].replace("\n", " "))
    else:
        marks.append("(未装 markdown-it-py，跳过断裂检查)")

    # 2-5 逐行扫原文，带行号
    for i, line in enumerate(lines, 1):
        if "\t" in line:
            stat["tab"] += 1
        is_table = line.lstrip().startswith("|")
        for m in MATH.finditer(line):
            seg = m.group(0)
            stat["frag"] += 1
            for mac in BANNED_MACROS:
                if mac in seg:
                    stat["macro"] += 1
                    details.append((i, "禁用宏 %s" % mac, seg[:70]))
                    break
            j = 0
            while j < len(seg) - 1:
                if seg[j] == "\\" and seg[j + 1] in ASCII_PUNCT:
                    stat["punct"] += 1
                    details.append((i, "反斜杠+%s" % seg[j + 1], seg[:70]))
                    break
                j += 1
            if "*" in seg:
                stat["star"] += 1
                details.append((i, "裸星号", seg[:70]))
            if is_table and "|" in seg:
                stat["pipe"] += 1
                details.append((i, "表格内竖线", seg[:70]))
            if re.search(r"[<>](?=[A-Za-z])", seg):
                stat["angle"] += 1
                details.append((i, "尖括号接字母", seg[:70]))
    return stat, marks, details


def check_images(net):
    bad = []
    for path in md_files():
        src = open(os.path.join(ROOT, path), encoding="utf-8").read()
        for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)", src):
            url = m.group(1)
            if url.startswith("http"):
                if net:
                    r = subprocess.run(["curl", "-sIL", "-o", "/dev/null",
                                        "-w", "%{http_code}", url],
                                       capture_output=True, text=True)
                    if r.stdout.strip() != "200":
                        bad.append((path, url, "HTTP " + r.stdout.strip()))
            elif not os.path.exists(os.path.join(ROOT, url)):
                bad.append((path, url, "仓内无此文件"))
    return bad


def check_layout():
    out = subprocess.run(["git", "-c", "core.quotepath=false", "ls-files"], cwd=ROOT,
                         capture_output=True, text=True).stdout
    stray = []
    for f in out.split("\n"):
        if not f:
            continue
        head, _, _ = f.partition("/")
        if "/" in f:
            if head not in ROOT_ALLOWED_DIRS:
                stray.append(f)
        elif f not in ROOT_ALLOWED:
            stray.append(f)
    return stray


def mathjax_check():
    frags = []
    for path in md_files():
        src = open(os.path.join(ROOT, path), encoding="utf-8").read()
        for i, line in enumerate(src.split("\n"), 1):
            for m in MATH.finditer(line):
                frags.append({"file": path, "line": i, "tex": m.group(0)})
    tmp = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
    json.dump(frags, tmp, ensure_ascii=False)
    tmp.close()
    env = dict(os.environ)
    env["NODE_PATH"] = os.pathsep.join([x for x in [env.get("NODE_PATH"),
        "/tmp/kt/node_modules", os.path.join(ROOT, "check", "node_modules")] if x])
    r = subprocess.run(["node", os.path.join(ROOT, "check", "render_check.js"), tmp.name],
                       capture_output=True, text=True, env=env)
    os.unlink(tmp.name)
    if r.returncode != 0:
        return len(frags), None, r.stderr.strip().split("\n")[-1][:120]
    return len(frags), json.loads(r.stdout or "[]"), None


def main():
    net = "--net" in sys.argv
    files = md_files()
    rows = []
    all_details = []
    all_marks = []
    total = dict(frag=0, broken=0, macro=0, punct=0, star=0, pipe=0, angle=0, tab=0)
    for path in files:
        stat, marks, details = scan_file(path)
        for k in total:
            total[k] += stat[k]
        rows.append((path, stat))
        all_details += [(path,) + d for d in details]
        all_marks += [(path, m) for m in marks]

    print("文件".ljust(34), "公式", "断裂", "禁用宏", "\\+标点", "星号", "表|", "尖<>")
    for path, s in rows:
        print(path.ljust(34), str(s["frag"]).rjust(4), str(s["broken"]).rjust(4),
              str(s["macro"]).rjust(6), str(s["punct"]).rjust(7),
              str(s["star"]).rjust(4), str(s["pipe"]).rjust(3), str(s["angle"]).rjust(5))
    print("-" * 78)
    print("合计".ljust(34), str(total["frag"]).rjust(4), str(total["broken"]).rjust(4),
          str(total["macro"]).rjust(6), str(total["punct"]).rjust(7),
          str(total["star"]).rjust(4), str(total["pipe"]).rjust(3), str(total["angle"]).rjust(5))

    n, bad, err = mathjax_check()
    if err:
        print("\nMathJax 未跑起来：%s（检查 node 与 mathjax-full）" % err)
    else:
        print("\nMathJax 编译 %d 条，失败 %d 条" % (n, len(bad)))
        for b in bad[:10]:
            print("  %s:%s  %s  <<%s>>" % (b["file"], b["line"], b["err"], b["tex"]))

    img_bad = check_images(net)
    print("\n图链：核了 %d 个文件，问题 %d 处" % (len(files), len(img_bad)))
    for b in img_bad[:10]:
        print("  %s -> %s (%s)" % b)

    stray = check_layout()
    print("\n根目录白名单：越界 %d 项" % len(stray))
    for s in stray[:10]:
        print("  " + s)

    for path, m in all_marks[:8]:
        print("断裂 %s: %s" % (path, m))
    for d in all_details[:8]:
        print("明细 %s:%s %s <<%s>>" % d)

    bad_total = (total["broken"] + total["macro"] + total["punct"] + total["star"]
                 + total["pipe"] + total["angle"] + total["tab"] + len(img_bad)
                 + len(stray) + (len(bad) if bad else 0))
    print("\n结论：%s" % ("可以推（0 问题）" if bad_total == 0 else "不要推（%d 处问题）" % bad_total))
    return 0 if bad_total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
