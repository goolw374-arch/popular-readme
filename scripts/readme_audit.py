#!/usr/bin/env python3
"""README 机械项体检（只查结构、明显疏漏与措辞提示，不评价内容好不好）。

用法:
    python readme_audit.py path/to/README.md
    python readme_audit.py --no-info path/to/README.md
    python readme_audit.py --pair path/to/README.en.md path/to/README.md

退出码: 0 = 无 ERROR；1 = 有 ERROR；2 = 用法或读取失败。
只用 Python 标准库。WARNING / INFO 是启发式提示，请结合上下文判断。
未指定 --pair 时自动寻找同目录的 README.en.md / README.zh.md 等配对版本，
比较标题层级、代码块内容与顶部语言切换链接（正文信息是否同步仍需人工核对）。
"""
from __future__ import annotations

import os
import re
import sys
from urllib.parse import unquote

BADGE_RE = re.compile(
    r"shields\.io|badge\.fury|badgen|codecov|coveralls|pepy|opencollective|"
    r"contrib\.rocks|star-history|goreportcard|actions/workflows|"
    r"github\.com/[^/\s)]+/[^/\s)]+/(?:actions|workflows)|img\.shields",
    re.I,
)
INLINE_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\s*\)")
HTML_IMG_RE = re.compile(r"<img\b[^>]*?\bsrc=[\"']([^\"']+)[\"']", re.I)
HTML_A_RE = re.compile(r"<a\b[^>]*?\bhref=[\"']([^\"']+)[\"']", re.I)
HTML_HEADING_RE = re.compile(r"<h([1-6])\b[^>]*>(.*?)</h\1>", re.I | re.S)
ATX_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
SETEXT_RE = re.compile(r"^\s{0,3}(=+|-+)\s*$")
PLACEHOLDER_RE = re.compile(
    r"(\bTODO\b|\bTBD\b|\bFIXME\b|(?i:Lorem ipsum)|YOUR_[A-Z0-9_]+|<your[- ][^>]{1,30}>|"
    r"\{(?:Project|name|repo|owner|org|URL|url|category|audience|license|year|holder|version|"
    r"command|guide|platform|agent|task|benefit|runtime|pkg|scope|topic|language|link|path|"
    r"description|feature|title|package|example|Language|switch)[^}]{0,40}\}|example\.com/your|待补充|替换成)",
)
HYPE_WORDS = [
    "powerful", "revolutionary", "next-gen", "next generation", "world-class",
    "cutting-edge", "seamless", "seamlessly", "game-changing", "best-in-class",
    "ultimate", "effortless", "state-of-the-art", "unparalleled", "leading",
    "next-level", "game changer", "blazing-fast", "insanely", "best ever",
    "unleash", "supercharge", "revolutionize", "all-powerful", "magic",
    "颠覆", "颠覆性", "革命性", "全球领先", "遥遥领先", "极致", "强大", "无缝",
    "全能", "神器", "史诗级", "杀手级", "天花板", "碾压",
]
TONE_WORDS = [
    "simply", "just", "obviously", "of course", "easily", "trivial", "everyone knows",
    "so easy", "no brainer", "even a beginner", "even a child",
    "众所周知", "显然", "傻瓜式", "小白也能", "有手就行", "无需动脑", "轻而易举", "闭眼入",
]
BOUNDARY_HEADING_RE = re.compile(
    r"limit|not for|non-?goals?|who (it|this) is for|caveat|trade-?off|known issue|"
    r"prerequisit|requirement|scope|constraint|限制|不适合|已知问题|注意事项|边界|前置|"
    r"要求|不支持|仅支持|适用|取舍|非目标|不能做|局限|约束",
    re.I,
)
BOUNDARY_BODY_RE = re.compile(
    r"\b(does not|doesn't|cannot|can't|not supported|only supports?|not for|not included|"
    r"not a replacement|requires?|limitations?|known issues?|prerequisites?|non-?goals?|"
    r"not yet supported|planned)\b|不支持|仅支持|只支持|限制|不适合|已知问题|暂不支持|"
    r"尚未支持|尚未实现|计划中|不提供|不包含|不替代",
    re.I,
)

SECTION_PATTERNS = {
    "quickstart": (re.compile(r"quick\s*start|getting started|get started|install|download|快速开始|开始使用|安装|下载", re.I),
                   re.compile(r"install|getting[-_]?started|quickstart", re.I)),
    "docs": (re.compile(r"doc|documentation|guide|文档|手册|指南", re.I),
             re.compile(r"docs?\.|/docs?\b|documentation|/wiki", re.I)),
    "contributing": (re.compile(r"contribut|贡献", re.I), re.compile(r"contribut", re.I)),
    "community": (re.compile(r"communit|support|discussion|forum|社区|支持|交流", re.I),
                  re.compile(r"discord|discussions|/community|forum|matrix\.to|reddit\.com/r", re.I)),
}


def scan(text: str):
    """Split markdown into prose lines and fenced code blocks; report unclosed fences."""
    lines = text.splitlines()
    prose = []  # (lineno, line)
    code_blocks = []  # dict(start, lang, lines)
    open_marker = None
    current = None
    for i, line in enumerate(lines, 1):
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if open_marker is None:
            if m:
                open_marker = m.group(1)
                info = m.group(2).strip()
                current = {"start": i, "lang": info.split()[0].lower() if info else "", "lines": []}
                code_blocks.append(current)
            else:
                prose.append((i, line))
        else:
            if (m and m.group(1)[0] == open_marker[0] and len(m.group(1)) >= len(open_marker)
                    and m.group(2).strip() == ""):
                open_marker = None
                current = None
            elif current is not None:
                current["lines"].append(line)
    unclosed = current["start"] if open_marker is not None and current is not None else None
    return lines, prose, code_blocks, unclosed


def strip_markup(s: str) -> str:
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = HTML_HEADING_RE.sub(r"\2", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = re.sub(r"^\s{0,3}#{1,6}\s+", "", s, flags=re.M)
    s = re.sub(r"^\s{0,3}>\s?", "", s, flags=re.M)
    s = re.sub(r"`[^`\n]*`", " ", s)
    s = re.sub(r"[*_~]", "", s)
    return s


def extract_headings(prose):
    headings = []  # (level, text, lineno)
    lines = prose
    # Skip a leading YAML frontmatter block so its closing "---" is not read as a setext underline.
    if lines and lines[0][1].strip() == "---":
        for k in range(1, len(lines)):
            if lines[k][1].strip() in ("---", "..."):
                lines = lines[k + 1:]
                break
    for idx, (lineno, line) in enumerate(lines):
        m = ATX_RE.match(line)
        if m:
            headings.append((len(m.group(1)), m.group(2).strip(), lineno))
            continue
        if idx + 1 < len(lines) and line.strip() and SETEXT_RE.match(lines[idx + 1][1]) and not ATX_RE.match(line):
            underline = lines[idx + 1][1].strip()
            if not line.lstrip().startswith((">", "-", "*", "+", "|", "<")):
                headings.append((1 if underline.startswith("=") else 2, line.strip(), lineno))
    for m in HTML_HEADING_RE.finditer("\n".join(l for _, l in prose)):
        headings.append((int(m.group(1)), re.sub(r"<[^>]+>", "", m.group(2)).strip(), 0))
    headings.sort(key=lambda h: h[2])
    return headings


def extract_images_and_links(prose_text):
    # Images first, so that a badge wrapped in a link ("[![alt](img)](href)")
    # is not mistaken for a plain link to the badge image.
    # Inline code spans are examples, not real links.
    prose_text = re.sub(r"`[^`\n]*`", "", prose_text)
    images = re.findall(r"!\[[^\]]*\]\(\s*([^)\s]+)", prose_text)
    images.extend(HTML_IMG_RE.findall(prose_text))
    without_images = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", prose_text)
    links = [m.group(3) for m in INLINE_LINK_RE.finditer(without_images) if m.group(1) != "!"]
    links.extend(HTML_A_RE.findall(prose_text))
    return images, links


def is_badge(url: str) -> bool:
    return bool(BADGE_RE.search(url))


def check_links(targets, base_dir, kind):
    errors = []
    for raw in targets:
        url = raw.strip()
        if not url or url.startswith("<") and "{" in url:
            continue
        if url.startswith("#") or url.startswith("//") or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", url):
            continue
        if "{" in url or "}" in url or "<" in url:
            continue
        path_part = unquote(url.split("#", 1)[0].split("?", 1)[0])
        if not path_part:
            continue
        if path_part.startswith("/"):
            candidate = os.path.join(base_dir, path_part.lstrip("/"))
        else:
            candidate = os.path.join(base_dir, path_part)
        if not os.path.exists(candidate):
            errors.append(f"相对{kind}目标不存在: {url}")
    return errors


def audit(path: str, show_info: bool = True):
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read().replace("\r\n", "\n").replace("\r", "\n")
    base_dir = os.path.dirname(os.path.abspath(path))
    lines, prose, code_blocks, unclosed = scan(text)
    prose_text = "\n".join(l for _, l in prose)
    plain = strip_markup(prose_text)
    errors, warnings, infos = [], [], []

    if not text.strip():
        errors.append("文件为空")
        return lines, prose, code_blocks, errors, warnings, infos

    if unclosed is not None:
        errors.append(f"第 {unclosed} 行开始的代码围栏没有闭合")

    headings = extract_headings(prose)
    h1s = [h for h in headings if h[0] == 1]
    if not h1s:
        warnings.append("未发现 H1 标题（logo 型 README 可忽略；否则补一个项目名标题）")
    elif len(h1s) > 1:
        warnings.append("有多个 H1: " + " / ".join(re.sub(r"[`*_]", "", h[1])[:40] for h in h1s[:4]))
    prev = 0
    for lvl, htext, _ in headings:
        if prev and lvl > prev + 1:
            warnings.append(f"标题层级跳跃: H{prev} → H{lvl}（{htext[:40]}）")
            break
        prev = lvl

    images, links = extract_images_and_links(prose_text)
    top_block = "\n".join(l for _, l in prose[:60])[:4000]
    top_images, _ = extract_images_and_links(top_block)
    top_badges = [u for u in top_images if is_badge(u)]
    if len(top_badges) > 4:
        warnings.append(f"开头徽章 {len(top_badges)} 个，建议收敛到 0–4 个有信息量的")
    media = [u for u in images if not is_badge(u)]
    gifs = [u for u in media if re.search(r"\.gif(\?|$)", u, re.I)]
    if not media:
        infos.append("未检测到非徽章图片；若项目有界面/可视化效果，建议在第一屏放真实截图或 GIF")

    content_links = [u for u in links if not is_badge(u)]
    expected_floor = 4 if len(lines) <= 80 else max(4, len(lines) // 20)
    if len(lines) > 30 and len(content_links) < expected_floor:
        infos.append(
            f"正文可点击链接/锚点只有 {len(content_links)} 个（全文 {len(lines)} 行）；"
            "尽量在每个「想深入了解」的钩子处放描述性链接（对应文档/子页/锚点），"
            "方便读者直接跳转（参考 HTML 概念实验室 README：67 行、24 个链接）"
        )

    for err in check_links([u for u in links if not is_badge(u)], base_dir, "链接"):
        errors.append(err)
    for err in check_links(images, base_dir, "图片"):
        errors.append(err)
    if re.search(r"(?:^|[\s(\"'`])(?:[A-Za-z]:\\|/Users/|/home/|file://)", prose_text):
        warnings.append("正文疑似包含本机绝对路径，改成仓库相对路径或公开 URL")

    if code_blocks:
        no_lang = [b["start"] for b in code_blocks if not b["lang"]]
        if no_lang:
            infos.append(f"{len(no_lang)} 个代码块未标语言（第 {', '.join(map(str, no_lang[:8]))} 行）")
        first_code_line = code_blocks[0]["start"]
        non_empty_before = sum(1 for i, l in enumerate(lines[: first_code_line - 1], 1) if l.strip())
        if non_empty_before > 80:
            infos.append(f"第一个代码块前有 {non_empty_before} 个非空行，安装/示例可能放得太靠后")
    else:
        infos.append("没有代码块；库类可只给文档链接，应用/CLI 建议给最小可运行命令")

    hits = []
    for word in HYPE_WORDS:
        if re.search(r"[\u4e00-\u9fff]", word):
            n = plain.count(word)
        else:
            n = len(re.findall(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", plain, re.I))
        if n:
            hits.append((word, n))
    if hits:
        infos.append("空泛词提示（结合上下文判断是否保留）: " + "、".join(f"{w}×{n}" for w, n in hits[:8]))

    tone_hits = []
    for word in TONE_WORDS:
        if re.search(r"[\u4e00-\u9fff]", word):
            n = plain.count(word)
        else:
            n = len(re.findall(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", plain, re.I))
        if n:
            tone_hits.append((word, n))
    if tone_hits:
        infos.append("口吻提示（检查是否显得居高临下或想当然）: " + "、".join(f"{w}×{n}" for w, n in tone_hits[:8]))

    placeholders = [m.group(0) for m in PLACEHOLDER_RE.finditer(plain)]
    if placeholders:
        uniq = sorted(set(placeholders), key=str.lower)
        warnings.append(f"疑似未清理的占位符 {len(placeholders)} 处: " + "、".join(uniq[:10]))

    plain_lower = plain.lower()
    headings_text = "\n".join(re.sub(r"[`*_]", "", h[1]) for h in headings)
    all_targets_lower = " ".join(links).lower()
    has_section = {}
    for name, (heading_re, link_re) in SECTION_PATTERNS.items():
        has_section[name] = bool(heading_re.search(headings_text) or link_re.search(all_targets_lower))
    quick = has_section["quickstart"] or bool(code_blocks)
    if not quick and not has_section["docs"]:
        warnings.append("未发现安装/快速开始内容，也没有文档入口")
    docs_ok = has_section["docs"] or "docs" in plain_lower or "文档" in plain
    if not docs_ok and len(lines) > 40:
        infos.append("未发现文档链接/小节（若 README 本身就是完整文档可忽略）")
    if not re.search(r"licen[cs]e|许可|协议", plain, re.I) and not re.search(r"licen[cs]e", all_targets_lower):
        warnings.append("未发现 License/许可证声明")
    if not has_section["contributing"] and len(lines) > 60:
        infos.append("未发现 Contributing/贡献入口（不需要外部贡献可忽略）")
    if not has_section["community"] and len(lines) > 60:
        infos.append("未发现 Community/Support 入口（无社区渠道可忽略）")

    has_boundary = bool(BOUNDARY_HEADING_RE.search(headings_text)) or bool(BOUNDARY_BODY_RE.search(plain))
    if not has_boundary:
        boundary_msg = (
            "未发现能力边界/限制/前置条件；建议在能力之后写清做不到什么、对谁不合适、需要什么条件，避免劝退和误解"
        )
        if len(lines) > 60 or len(plain) > 1200:
            warnings.append(boundary_msg)
        else:
            infos.append(boundary_msg + "（短文可忽略，或补一句限制）")

    anchor_count = len(re.findall(r"\]\(#[^)]+\)", prose_text))
    if len(lines) > 300 and anchor_count < 3:
        infos.append(f"全文 {len(lines)} 行但几乎没有目录锚点，长文建议加目录")
    elif len(lines) <= 300 and anchor_count >= 12:
        infos.append(f"全文仅 {len(lines)} 行却有 {anchor_count} 个锚点链接，短文可不加或少加目录")

    return lines, prose, code_blocks, errors, warnings, infos


LOCALE_RE = re.compile(
    r"\.(en|en-us|en-gb|zh|zh-cn|zh-tw|zh-hans|zh-hant|ja|ko|fr|de|es|ru|"
    r"pt|pt-br|it|ar|tr|vi|id|pl|nl|uk|bn|fa|he|th)$",
    re.I,
)


def detect_pair(path):
    """Find a sibling localized README (e.g. README.md ↔ README.en.md)."""
    directory = os.path.dirname(os.path.abspath(path))
    name = os.path.basename(path)
    if not name.lower().endswith(".md"):
        return None
    stem = name[:-3]
    m = LOCALE_RE.search(stem)
    candidates = []
    if m:
        base = stem[: m.start()]
        candidates.append(base + ".md")
        if m.group(1).lower() not in ("en", "en-us", "en-gb"):
            candidates.extend([base + ".en.md", base + ".en-US.md", base + "_EN.md"])
    else:
        candidates.extend([
            stem + ".en.md", stem + ".en-US.md", stem + ".en-us.md",
            stem + "_EN.md", stem + ".zh.md", stem + ".zh-CN.md", stem + ".zh-Hans.md",
        ])
    for cand in candidates:
        if cand == name:
            continue
        full = os.path.join(directory, cand)
        if os.path.isfile(full):
            return full
    return None


def _structure(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        text = f.read().replace("\r\n", "\n").replace("\r", "\n")
    lines, prose, code_blocks, _ = scan(text)
    levels = [lvl for lvl, _, _ in extract_headings(prose)]
    codes = [("\n".join(l.rstrip() for l in b["lines"]).strip("\n"), b["start"]) for b in code_blocks]
    return levels, codes, lines


def compare_pair(base_path, other_path):
    """Compare mechanical structure of two language versions."""
    warnings = []
    base_name, other_name = os.path.basename(base_path), os.path.basename(other_path)
    try:
        lv_a, codes_a, lines_a = _structure(base_path)
        lv_b, codes_b, lines_b = _structure(other_path)
    except (OSError, UnicodeDecodeError) as exc:
        return [f"读取配对版本失败: {exc}"]
    if lv_a != lv_b:
        first = next((i for i, (x, y) in enumerate(zip(lv_a, lv_b)) if x != y), min(len(lv_a), len(lv_b)))
        warnings.append(
            f"配对版本 {other_name} 的标题层级不一致：{base_name} {len(lv_a)} 个标题 vs {other_name} {len(lv_b)} 个"
            f"（首个差异在第 {first + 1} 个）"
        )
    if len(codes_a) != len(codes_b):
        warnings.append(f"配对版本 {other_name} 的代码块数量不一致：{len(codes_a)} vs {len(codes_b)}")
    else:
        for i, ((ca, la), (cb, lb)) in enumerate(zip(codes_a, codes_b), 1):
            if ca != cb:
                warnings.append(
                    f"配对版本 {other_name} 的第 {i} 个代码块内容不一致（{base_name} 第 {la} 行 / {other_name} 第 {lb} 行）"
                )
                break
    # Both versions should link to each other near the top as the language switch.
    for own_name, target_name, own_lines in ((base_name, other_name, lines_a), (other_name, base_name, lines_b)):
        head = "\n".join(own_lines[:80])
        targets = re.findall(r"\]\(\s*([^)\s]+)", head) + HTML_A_RE.findall(head)
        ok = any(os.path.basename(unquote(t.split("#", 1)[0])) == target_name for t in targets)
        if not ok:
            warnings.append(f"{own_name} 顶部（前 80 行）未发现指向 {target_name} 的语言切换链接")
    return warnings


def main(argv):
    show_info = True
    pair_arg = None
    files = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--no-info":
            show_info = False
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        elif a == "--pair":
            i += 1
            if i >= len(argv):
                print(__doc__)
                return 2
            pair_arg = argv[i]
        else:
            files.append(a)
        i += 1
    if len(files) != 1:
        print(__doc__)
        return 2
    path = files[0]
    try:
        result = audit(path, show_info)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"读取失败: {path}: {exc}", file=sys.stderr)
        return 2
    lines, prose, code_blocks, errors, warnings, infos = result
    pair_path = None
    if pair_arg:
        if os.path.isfile(pair_arg):
            pair_path = pair_arg
        else:
            warnings.append(f"--pair 指定的文件不存在: {pair_arg}")
    else:
        pair_path = detect_pair(path)
    if pair_path and os.path.abspath(pair_path) != os.path.abspath(path):
        warnings.extend(compare_pair(path, pair_path))
    plain = strip_markup("\n".join(l for _, l in prose))
    en_words = len(re.findall(r"[A-Za-z][A-Za-z0-9'’\-]*", plain))
    zh_chars = len(re.findall(r"[\u4e00-\u9fff]", plain))
    images, links = extract_images_and_links("\n".join(l for _, l in prose))
    top_block = "\n".join(l for _, l in prose[:60])[:4000]
    top_images, _ = extract_images_and_links(top_block)
    n_badges = sum(1 for u in top_images if is_badge(u))
    media = [u for u in images if not is_badge(u)]
    gifs = sum(1 for u in media if re.search(r"\.gif(\?|$)", u, re.I))
    h2 = sum(1 for lvl, _, _ in extract_headings(prose) if lvl == 2)

    print(f"README 体检: {os.path.abspath(path)}")
    print(f"  行数 {len(lines)}（非空 {sum(1 for l in lines if l.strip())}） · 英文词 {en_words} · 中文字 {zh_chars} · H2×{h2}")
    print(f"  代码块 {len(code_blocks)} · 开头徽章 {n_badges} · 非徽章图片 {len(media)}（GIF {gifs}）· 链接/图片 {len(links) + len(images)}")
    if pair_path:
        print(f"  双语配对检查: {os.path.relpath(pair_path, os.path.dirname(os.path.abspath(path)))}")
    for label, items in (("ERROR", errors), ("WARN", warnings), ("INFO", infos if show_info else [])):
        for item in items:
            print(f"  [{label}] {item}")
    print(f"结果: {len(errors)} 个错误, {len(warnings)} 个警告, {len(infos) if show_info else 0} 条提示")
    print("说明: 退出码 0 只表示没有硬伤，不代表写得好；配对检查只比结构，正文信息是否同步仍需人工核对。")
    return 1 if errors else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
