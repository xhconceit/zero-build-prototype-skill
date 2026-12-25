# zero-build-prototype

> 面向高保真 Web 交互原型的 **零构建 / 零运行时依赖 / 零外网请求** 纯规范 Agent Skill。

帮助 AI Coding Agent（Antigravity、Claude Code、Cursor 等）在不引入 React / Tailwind / npm / 构建链 / CDN 的前提下，直接用**原生 HTML、`@layer` CSS + 双文件 Design Tokens、ES Modules 与 Light DOM Web Components**交付可持久化、可离线演示、符合桌面端最新稳定版 Chrome 现代标准的交互原型。

## 核心特点

- **零构建与离线可用**：源码即运行代码，无编译打包产物，无外网 CDN 或远程字体请求，断网可完整演示。
- **纯规范、渐进披露**：全部由精炼 Markdown 规则组成（不含任何代码文件），按需加载 `references/` 降低上下文消耗。
- **全维度严格规范**：覆盖视觉定调与界面完整性、双文件 Token（`palette.css` + `tokens.css`）、单主题与按需启用的亮 / 暗 100% 对称双主题、`@layer` 级联分层、六态 / 五态交互矩阵与零几何位移、HTML / A11y / 键盘交互、Light DOM 生命周期、安全 DOM、`localStorage` 容错以及 13 条 Chrome 标准实现强制约束。
- **双模式兼容**：有既有设计稿 / 参照基准时忠实还原基准；从零新建原型时先调研行业对标并与用户对齐视觉定调，避免千篇一律的默认蓝灰模板味。

## 目录结构

| 文件 | 职责 |
| :--- | :--- |
| [SKILL.md](./SKILL.md) | Skill 入口：触发描述、4 步严格执行流程、10 条核心铁律、6 项交付前自检清单 |
| [references/visual-design.md](./references/visual-design.md) | 双模式准入、行业对标调研与用户视觉定调、60/30/10 色彩秩序、反 AI 模板味、全业务状态与产品级完整交互闭环 |
| [references/design-tokens.md](./references/design-tokens.md) | `palette.css` + `tokens.css` 双文件职责、命名与引用深度、整数像素、六类必建变量完整明细与单/双主题对称规则 |
| [references/css-layout-states.md](./references/css-layout-states.md) | `@layer` 级联分层、`!important` 白名单、流体布局与 Level 4 断点、触发六态 / 输入五态矩阵与动效无障碍退化 |
| [references/architecture-js-a11y.md](./references/architecture-js-a11y.md) | 明确禁区、目录与模块边界、HTML / A11y / 键盘契约、Light DOM 组件、安全 DOM、原生 `<dialog>`、Hash 路由、存储容错与资源本地化 |
| [references/device-frames.md](./references/device-frames.md) | 按需加载：手机 / 平板 / PC 桌面应用真机框精确比例、同心圆角、舞台反差与可拖拽贴边紧凑控制面板规范 |
| [references/chrome-constraints.md](./references/chrome-constraints.md) | 13 条面向最新稳定版 Chrome 的强制实现约束（`@property`、`@media`、`novalidate`、`aria-disabled`、IME、`display: contents`、`closedby`、`[popover]` 锚定等） |

## 安装方式

建议将整个目录放到 GitHub 仓库根目录（或 `skills/zero-build-prototype/`）后，按所用工具安装：

- **项目级安装（推荐）**：复制本目录到目标项目的 `.agents/skills/zero-build-prototype/`（Antigravity）或 `.claude/skills/zero-build-prototype/`（Claude Code）。
- **全局安装**：复制到 `~/.agents/skills/zero-build-prototype/` 或 `~/.gemini/config/skills/zero-build-prototype/`，跨项目复用。
- **通过 Agent Skills CLI 安装**：执行 `npx skills add xhconceit/zero-build-prototype-skill`。

## 触发示例

安装后，在对话中提出类似需求即可自动激活：

- “帮我做一个离线可打开的高保真交互原型，不要 React 和 Tailwind。”
- “把这个单文件 HTML 原型按原生 Web Components + `@layer` CSS 重构。”
- “按 `zero-build-prototype` 规范审计这个原型目录的 CSS 变量、双主题和无障碍合规性。”
- “Create a zero-build, offline-ready interactive prototype with native HTML, CSS design tokens, and ES modules.”

## 目标运行环境与前提

- **浏览器**：桌面端最新稳定版 Chrome（直接使用现代 Web 标准，不为旧版或其他引擎写降级分支与 polyfill）。
- **启动方式**：通过本地静态 HTTP 服务器访问（如 `python3 -m http.server`，经 `http://localhost` 或 `http://127.0.0.1` 打开），不支持 `file://` 协议直接双击打开。

## 许可

本项目采用 [MIT + No Capture License (MITNC-1.1)](./LICENSE)。
