#!/usr/bin/env python3
"""Zero-dependency static compliance auditor for zero-build Web prototypes.

Usage:
    python3 scripts/audit.py <prototype_dir>

Outputs violations in:
    path/to/file:line — [规则项] 问题描述 → 修复建议

Exits 0 when clean, 1 when violations are found, 2 on invalid CLI arguments.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import NamedTuple


class Violation(NamedTuple):
    path: str
    line: int
    rule: str
    detail: str
    fix: str


def _blank_preserving_newlines(text: str) -> str:
    return re.sub(r"[^\n]", " ", text)


def strip_html_comments(text: str) -> str:
    return re.sub(
        r"<!--.*?-->",
        lambda m: _blank_preserving_newlines(m.group(0)),
        text,
        flags=re.DOTALL,
    )


def strip_css_comments(text: str) -> str:
    return re.sub(
        r"/\*.*?\*/",
        lambda m: _blank_preserving_newlines(m.group(0)),
        text,
        flags=re.DOTALL,
    )


def strip_js_comments_and_strings(text: str) -> str:
    """Replace JS comments and quoted string contents with spaces, preserving newlines."""
    pattern = re.compile(
        r"//[^\n]*"
        r"|/\*.*?\*/"
        r'|"(?:\\.|[^"\\])*"'
        r"|'(?:\\.|[^'\\])*'"
        r"|`(?:\\.|[^`\\])*`",
        re.DOTALL,
    )

    def repl(match: re.Match[str]) -> str:
        tok = match.group(0)
        if tok.startswith(("//", "/*")):
            return _blank_preserving_newlines(tok)
        quote = tok[0]
        inner = _blank_preserving_newlines(tok[1:-1])
        return f"{quote}{inner}{quote}"

    return pattern.sub(repl, text)


def strip_js_comments_only(text: str) -> str:
    pattern = re.compile(
        r"//[^\n]*|/\*.*?\*/|\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`",
        re.DOTALL,
    )

    def repl(match: re.Match[str]) -> str:
        tok = match.group(0)
        if tok.startswith(("//", "/*")):
            return _blank_preserving_newlines(tok)
        return tok

    return pattern.sub(repl, text)


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def find_matching_brace(text: str, open_pos: int) -> int:
    depth = 0
    for idx in range(open_pos, len(text)):
        ch = text[idx]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return idx
    return len(text) - 1


def extract_block_vars(block: str) -> dict[str, int]:
    """Return {--var-name: line_offset_within_block} for direct declarations."""
    result: dict[str, int] = {}
    for m in re.finditer(r"(?<![\w-])(--[A-Za-z0-9_-]+)\s*:", block):
        name = m.group(1)
        if name not in result:
            result[name] = m.start()
    return result


def collect_top_level_blocks(css: str) -> list[tuple[str, int, int, str]]:
    """Return list of (prelude, open_brace_pos, close_brace_pos, inner_body) at depth 0."""
    blocks: list[tuple[str, int, int, str]] = []
    depth = 0
    stmt_start = 0
    i = 0
    n = len(css)
    while i < n:
        ch = css[i]
        if ch == "{":
            if depth == 0:
                prelude = css[stmt_start:i].strip()
                close_pos = find_matching_brace(css, i)
                blocks.append((prelude, i, close_pos, css[i + 1 : close_pos]))
                i = close_pos + 1
                stmt_start = i
                continue
            depth += 1
        elif ch == "}":
            if depth > 0:
                depth -= 1
        elif ch == ";" and depth == 0:
            stmt_start = i + 1
        i += 1
    return blocks


def audit_html(path: Path, rel: str, violations: list[Violation]) -> None:
    raw = path.read_text(encoding="utf-8", errors="replace")
    clean = strip_html_comments(raw)

    if path.name == "index.html":
        if not re.search(r'<link[^>]+rel=["\'](?:shortcut\s+)?icon["\']', clean, re.I):
            violations.append(
                Violation(rel, 1, "资源本地化", "缺少本地 favicon <link rel=\"icon\">", "指向本地 assets/ 下的 favicon.svg")
            )
        if not re.search(r"@layer\s+reset\s*,\s*tokens\s*,\s*typography\s*,\s*icons\s*,\s*components\s*,\s*layout\s*;", clean):
            violations.append(
                Violation(
                    rel,
                    1,
                    "@layer 预声明",
                    "index.html <head> 缺少标准层序预声明",
                    "在样式表前添加 @layer reset, tokens, typography, icons, components, layout;",
                )
            )

    for m in re.finditer(r"<button\b([^>]*)>", clean, re.I | re.DOTALL):
        attrs = m.group(1)
        if not re.search(r"\btype\s*=", attrs, re.I):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "按钮类型",
                    "<button> 缺少显式 type 属性",
                    '非提交按钮显式声明 type="button"，提交按钮声明 type="submit"',
                )
            )

    for m in re.finditer(r'\sstyle\s*=\s*(["\'])(.*?)\1', clean, re.I | re.DOTALL):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "行内样式",
                "HTML 存在静态行内 style 属性",
                "迁移至 CSS 类、data-* / aria-* 或隐藏属性 hidden",
            )
        )

    for m in re.finditer(r"\son[a-z]+\s*=", clean, re.I):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "内联事件",
                f"检测到内联事件属性 {m.group(0).strip()}",
                "改用 JS addEventListener 绑定事件",
            )
        )

    for m in re.finditer(r'\bhref\s*=\s*(["\'])#\1', clean, re.I):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "空链接",
                '检测到 href="#" 空链接',
                '改用 <button type="button"> 或真实路由 #/view',
            )
        )

    for m in re.finditer(r'<(?:script|img|link|source|iframe)\b[^>]*?(?:src|href)\s*=\s*(["\'])https?://[^"\']+\1', clean, re.I | re.DOTALL):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "零外网依赖",
                "HTML 引用了外部 http(s) 资源",
                "下载到本地 assets/ 并改用相对路径引用",
            )
        )


def parse_palette_tokens(palette_path: Path) -> set[str]:
    if not palette_path.exists():
        return set()
    clean = strip_css_comments(palette_path.read_text(encoding="utf-8", errors="replace"))
    return {m.group(1) for m in re.finditer(r"(?<![\w-])(--[A-Za-z0-9_-]+)\s*:", clean)}


def collect_all_references(root: Path) -> set[str]:
    refs: set[str] = set()
    for p in list(root.glob("*.html")) + list((root / "css").rglob("*.css")) + list((root / "js").rglob("*.js")):
        if not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if p.suffix == ".css":
            text = strip_css_comments(text)
        elif p.suffix == ".js":
            text = strip_js_comments_only(text)
        elif p.suffix == ".html":
            text = strip_html_comments(text)
        for m in re.finditer(r"var\(\s*(--[A-Za-z0-9_-]+)", text):
            refs.add(m.group(1))
        for m in re.finditer(r"getPropertyValue\(\s*['\"](--[A-Za-z0-9_-]+)['\"]", text):
            refs.add(m.group(1))
    return refs


def audit_css(
    path: Path,
    rel: str,
    palette_tokens: set[str],
    all_refs: set[str],
    violations: list[Violation],
) -> None:
    raw = path.read_text(encoding="utf-8", errors="replace")
    clean = strip_css_comments(raw)
    name = path.name
    is_palette = name == "palette.css"
    is_tokens = name == "tokens.css"
    is_reset = name == "reset.css"

    # Bare @import without layer(...)
    for m in re.finditer(r"@import\s+[^;]+;", clean, re.I):
        stmt = m.group(0)
        if not re.search(r"\blayer\s*\(", stmt, re.I):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "裸 @import",
                    f"@import 未显式入层：{stmt.strip()}",
                    "补充 layer(...) 或在 index.html 中使用 <link>",
                )
            )

    # Top-level rules outside @layer
    top_blocks = collect_top_level_blocks(clean)
    for prelude, open_pos, _close_pos, _inner in top_blocks:
        if re.match(r"^@(?:layer|property)\b", prelude, re.I):
            continue
        violations.append(
            Violation(
                rel,
                line_of(raw, open_pos),
                "@layer 泄漏",
                f"规则未包裹在 @layer 内：{prelude[:60]}",
                "移入 reset / tokens / typography / icons / components / layout 对应层",
            )
        )

    # Generic pattern checks across CSS
    for m in re.finditer(r"\blight-dark\s*\(", clean, re.I):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "禁 light-dark()",
                "检测到 light-dark() 函数",
                "改为 :root 与 :root.theme-dark 对称语义变量",
            )
        )

    for m in re.finditer(r"var\(\s*--[A-Za-z0-9_-]+\s*,", clean):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "var() 硬编码回退",
                "var() 存在硬编码 fallback 参数",
                "直接写 var(--token)，确保变量在 tokens.css 中有定义",
            )
        )

    for m in re.finditer(r"\btransition(?:-property)?\s*:\s*all\b", clean, re.I):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "transition: all",
                "使用了 transition: all",
                "显式列出需要过渡的具体 CSS 属性",
            )
        )

    for m in re.finditer(r"(?<![\w-])\d+\.\d+px\b", clean):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "亚像素 px",
                f"检测到亚像素长度 {m.group(0)}",
                "收敛为整数 px（或改用无单位比例 / ch / em）",
            )
        )

    for m in re.finditer(r"(?<![\w-])100vh\b", clean):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "视口单位",
                "使用了 100vh",
                "改用 100dvh",
            )
        )

    for m in re.finditer(r"(?<![\w-])100vw\b", clean):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "视口单位",
                "使用了 100vw（易触发横向滚动条）",
                "常规流改用 100% 或 flex/grid 布局",
            )
        )

    for m in re.finditer(r"url\(\s*['\"]?https?://[^'\")\s]+", clean, re.I):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "零外网依赖",
                "CSS url() 引用了外部 http(s) 资源",
                "本地化至 assets/ 并使用相对路径",
            )
        )

    # !important outside @layer reset
    for m in re.finditer(r"!\s*important\b", clean, re.I):
        if is_reset:
            # Allow only inside @layer reset for [hidden] and prefers-reduced-motion
            continue
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "超白名单 !important",
                "非 reset 层使用了 !important",
                "依靠 @layer 层序覆盖，移除 !important",
            )
        )

    # Raw colors outside palette.css
    if not is_palette:
        for m in re.finditer(r"(?<![\w-])#[0-9a-fA-F]{3,8}\b", clean):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "裸色值",
                    f"检测到原始十六进制色值 {m.group(0)}",
                    "迁入 palette.css 并经 tokens.css 语义变量消费",
                )
            )
        for m in re.finditer(r"\b(?:rgba?|hsla?)\s*\(", clean, re.I):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "裸色值",
                    f"检测到原始颜色函数 {m.group(0)}",
                    "使用 color-mix(in srgb, var(--token) var(--opacity-*), transparent)",
                )
            )

    # Direct palette token usage in business CSS
    if not is_palette and not is_tokens and palette_tokens:
        for m in re.finditer(r"var\(\s*(--[A-Za-z0-9_-]+)", clean):
            tok = m.group(1)
            if tok in palette_tokens:
                violations.append(
                    Violation(
                        rel,
                        line_of(raw, m.start()),
                        "越级引用 palette",
                        f"业务样式直接引用基础色阶 {tok}",
                        "改为引用 tokens.css 中的语义颜色变量",
                    )
                )

    # Component-level .theme-dark patches outside tokens.css
    if not is_tokens and not is_palette:
        for m in re.finditer(r"\.theme-dark\b", clean):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "组件级 .theme-dark",
                    "非 tokens.css 文件出现 .theme-dark 选择器补丁",
                    "将差异收敛至 tokens.css 对称语义变量（仅双图标主题开关显隐可豁免）",
                )
            )

    # Dual-theme symmetry & orphan token checks in tokens.css
    if is_tokens:
        light_vars: dict[str, int] = {}
        dark_vars: dict[str, int] = {}
        all_defined: dict[str, int] = {}
        has_dark_block = False

        for prelude, open_pos, _close_pos, inner in top_blocks:
            if not re.match(r"^@layer\s+tokens\b", prelude, re.I):
                continue
            inner_blocks = collect_top_level_blocks(inner)
            base_offset = open_pos + 1
            for sub_prelude, sub_open, _sub_close, sub_inner in inner_blocks:
                decls = extract_block_vars(sub_inner)
                sub_base = base_offset + sub_open + 1
                for k, off in decls.items():
                    all_defined.setdefault(k, sub_base + off)
                if sub_prelude.strip() == ":root":
                    for k, off in decls.items():
                        val_match = re.search(rf"{re.escape(k)}\s*:\s*([^;]+);", sub_inner)
                        val = val_match.group(1) if val_match else ""
                        if k.startswith("--color-") and (
                            any(f"var({pt})" in val for pt in palette_tokens)
                            or "--opacity-" in val
                            or "color-mix(" in val
                        ):
                            light_vars[k] = sub_base + off
                elif re.fullmatch(r":root\.theme-dark", sub_prelude.strip()):
                    has_dark_block = True
                    for k, off in decls.items():
                        if k.startswith("--color-"):
                            dark_vars[k] = sub_base + off

        if has_dark_block:
            for k in sorted(light_vars):
                if k not in dark_vars:
                    violations.append(
                        Violation(
                            rel,
                            line_of(raw, light_vars[k]),
                            "双主题不对称",
                            f":root.theme-dark 缺少语义颜色变量 {k}",
                            "在 :root.theme-dark 中对称定义该变量",
                        )
                    )
            for k in sorted(dark_vars):
                if k not in light_vars:
                    # Only flag if truly absent from :root altogether
                    if k not in all_defined or k not in extract_block_vars(
                        "\n".join(
                            si
                            for pr, _, _, inn in top_blocks
                            if re.match(r"^@layer\s+tokens\b", pr, re.I)
                            for sp, _, _, si in collect_top_level_blocks(inn)
                            if sp.strip() == ":root"
                        )
                    ):
                        violations.append(
                            Violation(
                                rel,
                                line_of(raw, dark_vars[k]),
                                "双主题不对称",
                                f":root.theme-dark 存在 :root 未定义的变量 {k}",
                                "在 :root 中补齐对应变量或移除冗余覆写",
                            )
                        )

        for tok, pos in sorted(all_defined.items(), key=lambda item: item[1]):
            if tok.startswith("--_"):
                continue
            if tok not in all_refs:
                violations.append(
                    Violation(
                        rel,
                        line_of(raw, pos),
                        "孤儿变量",
                        f"tokens.css 中定义的 {tok} 未被引用",
                        "移除无消费方的变量，或在对应样式中引用",
                    )
                )


def audit_js(path: Path, rel: str, violations: list[Violation]) -> None:
    raw = path.read_text(encoding="utf-8", errors="replace")
    no_comments = strip_js_comments_only(raw)
    code = strip_js_comments_and_strings(raw)

    patterns = [
        (r"\battachShadow\s*\(", "禁 Shadow DOM", "严禁使用 attachShadow()", "改用 Light DOM 自定义元素"),
        (
            r"\.(?:innerHTML|outerHTML)\s*=",
            "不安全 DOM",
            "检测到 innerHTML / outerHTML 赋值",
            "改用 textContent / createElement / replaceChildren",
        ),
        (
            r"\.insertAdjacentHTML\s*\(",
            "不安全 DOM",
            "检测到 insertAdjacentHTML() 调用",
            "改用安全 DOM API 构建节点",
        ),
        (r"\beval\s*\(|\bnew\s+Function\s*\(", "不安全 JS", "检测到 eval() 或 new Function()", "移除动态代码执行"),
        (
            r"(?<![.\w])(?:window\.)?(?:alert|confirm|prompt)\s*\(",
            "阻塞弹窗",
            "检测到阻塞式原生弹窗 alert/confirm/prompt",
            "改用原生 <dialog> 模态弹窗",
        ),
        (
            r"\blocalStorage\.clear\s*\(",
            "禁止 clear()",
            "检测到 localStorage.clear()",
            "仅按 <project>-* 键名前缀精确删除",
        ),
        (
            r"\bconsole\.log\s*\(",
            "残留调试代码",
            "检测到 console.log()",
            "交付前移除调试日志",
        ),
    ]

    for pat, rule, detail, fix in patterns:
        for m in re.finditer(pat, code):
            violations.append(Violation(rel, line_of(raw, m.start()), rule, detail, fix))

    # Imperative visual inline styles (.style.<prop> = or .style.cssText)
    for m in re.finditer(r"\.style\.([A-Za-z_][A-Za-z0-9_]*)\s*=", code):
        prop = m.group(1)
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "命令式样式",
                f"检测到命令式样式赋值 .style.{prop} =",
                "改用 class / data-* / aria-* / hidden 或 .style.setProperty('--_...', value)",
            )
        )

    # Relative imports missing .js suffix
    for m in re.finditer(r"""\b(?:import|export)\s+(?:[^'"]*?\s+from\s+)?(['"])(\.\.?/[^'"]+)\1""", no_comments):
        spec = m.group(2)
        if not spec.endswith(".js"):
            violations.append(
                Violation(
                    rel,
                    line_of(raw, m.start()),
                    "ESM 导入路径",
                    f"相对导入缺少 .js 后缀：{spec}",
                    f"改为 {spec}.js",
                )
            )

    # External http(s) URLs in fetch / .src / .href
    for m in re.finditer(r"""\b(?:fetch\s*\(\s*|\.src\s*=\s*|\.href\s*=\s*)(['"`])https?://[^'"`]+\1""", no_comments):
        violations.append(
            Violation(
                rel,
                line_of(raw, m.start()),
                "零外网依赖",
                "JS 中存在外部 http(s) 请求或资源 URL",
                "移除外网依赖，改用本地静态资源或本地模拟数据",
            )
        )


def run_audit(root: Path) -> list[Violation]:
    violations: list[Violation] = []
    palette_tokens = parse_palette_tokens(root / "css" / "palette.css")
    all_refs = collect_all_references(root)

    for html_path in sorted(root.glob("*.html")):
        audit_html(html_path, html_path.relative_to(root).as_posix(), violations)

    css_dir = root / "css"
    if css_dir.is_dir():
        for css_path in sorted(css_dir.rglob("*.css")):
            audit_css(
                css_path,
                css_path.relative_to(root).as_posix(),
                palette_tokens,
                all_refs,
                violations,
            )

    js_dir = root / "js"
    if js_dir.is_dir():
        for js_path in sorted(js_dir.rglob("*.js")):
            audit_js(js_path, js_path.relative_to(root).as_posix(), violations)

    violations.sort(key=lambda v: (v.path, v.line, v.rule))
    return violations


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python3 scripts/audit.py <prototype_dir>", file=sys.stderr)
        return 2

    target = Path(argv[1]).resolve()
    if not target.is_dir():
        print(f"Error: directory not found: {target}", file=sys.stderr)
        return 2

    violations = run_audit(target)
    for v in violations:
        print(f"{v.path}:{v.line} — [{v.rule}] {v.detail} → {v.fix}")

    if violations:
        print(f"\n汇总：不通过（共 {len(violations)} 项违规）")
        return 1
    print("汇总：通过（0 项静态违规）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
