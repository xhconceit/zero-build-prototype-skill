# zero-build-prototype

> 面向高保真 Web 交互原型的 **零构建 / 零运行时依赖 / 零外网请求** 纯规范 Agent Skill。

帮助 AI Coding Agent（Antigravity、Claude Code、Cursor 等）在不引入 React / Tailwind / npm / 构建链 / CDN 的前提下，直接用**原生 HTML、`@layer` CSS + 双文件 Design Tokens、ES Modules 与 Light DOM Web Components**交付可持久化、可离线演示、符合桌面端最新稳定版 Chrome 现代标准的交互原型。

## 核心特点

- **零构建与离线可用**：源码即运行代码，无编译打包产物，无外网 CDN 或远程字体请求，断网可完整演示。
- **优先实现完整交互**，允许[本地模拟复杂底层能力](./SKILL.md#产品体验完整性与功能模拟)，保留用户输入、操作反馈和后续流程。开发和审计遵循同一套[功能验收与停止条件](./SKILL.md#功能验收与停止条件)，避免穷举超出目标的兼容性差异。
- **工程检查仅按用户明确要求执行**。默认只运行技能自带的静态审计并进行浏览器体验验收。仓库已有工具配置或用户要求“完整检查”均不触发额外工程检查。
- **规范 + 可执行审计**：由按需加载的精炼 Markdown 规范与零依赖静态审计脚本（`scripts/audit.py`）组成，把确定性静态检查交给脚本，把判断力留给架构、动效与视觉保真。
- **双模式隔离**：从零新建与既有项目复刻（`references/clone-parity.md`）职责分离，按需加载、规则互不冲突。

## 目录结构

| 文件 | 职责 |
| :--- | :--- |
| [SKILL.md](./SKILL.md) | Skill 入口：触发描述、模式路由、4 步流程、10 条核心铁律、7 项交付前自检清单 |
| [scripts/audit.py](./scripts/audit.py) | 零依赖 Python 3 静态合规审计脚本（HTML / CSS / JS / 双主题对称 / 孤儿变量检查） |
| [references/clone-parity.md](./references/clone-parity.md) | 按需加载：既有项目 1:1 复刻专章（三清单 Gate、分阶段推进、动效/视觉真值继承与并排核对） |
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

## 静态合规审计

```bash
python3 scripts/audit.py ./prototype
```

输出格式统一为 `path/to/file:line — [规则项] 问题描述 → 修复建议`，0 违规返回退出码 `0`，存在违规返回 `1`。

静态扫描通过后，还需在浏览器中用非预置输入走通核心流程，核对结果联动、错误恢复与业务文案。

## 目标运行环境与前提

- **浏览器**：桌面端最新稳定版 Chrome（直接使用现代 Web 标准，不为旧版或其他引擎写降级分支与 polyfill）。
- **启动方式**：通过本地静态 HTTP 服务器访问（如 `python3 -m http.server`，经 `http://localhost` 或 `http://127.0.0.1` 打开），不支持 `file://` 协议直接双击打开。

## 许可

本项目采用 [MIT + No Capture License (MITNC-1.1)](./LICENSE)。
