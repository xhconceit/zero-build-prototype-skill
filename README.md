# zero-build-prototype

帮助 AI 编程助手用原生 HTML、分层 CSS、ES Modules 与 Light DOM Web Components 新建、复刻、迭代或审计高保真交互原型。**零构建、零运行时依赖、零外网请求**，支持离线演示与本地持久化。

[技能入口](./SKILL.md)说明任务模式和交付流程。[界面设计与质量规范](./SKILL.md#通用界面设计与质量规范)优先沿用用户已明确的要求。复杂能力可按[功能模拟规则](./SKILL.md#产品体验完整性与功能模拟)在本地实现，保留真实输入、反馈与后续操作。

## 参考规范

| 文件 | 职责 |
| --- | --- |
| [视觉设计](./references/visual-design.md) | 新建定调、业务状态与[交付前验收案例](./references/visual-design.md#交付前验收案例) |
| [迁移与复刻](./references/clone-parity.md) | 三份清单、分阶段还原和并排核对 |
| [视觉变量](./references/design-tokens.md) | 基础色阶、语义变量、取值与主题映射 |
| [CSS 布局与动效](./references/css-layout-states.md) | 级联分层、响应式排版、控件状态和动效验收 |
| [架构与交互](./references/architecture-js-a11y.md) | 原生组件、无障碍、安全渲染、路由与存储 |
| [Chrome 实现约束](./references/chrome-constraints.md) | 表单、输入法、焦点、浮层和系统偏好 |
| [设备框与演示](./references/device-frames.md) | 设备尺寸、安全区和悬浮面板 |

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

## 检查原型

在技能目录运行[静态审计脚本](./scripts/audit.py)，将参数替换为原型根目录。

```bash
python3 scripts/audit.py ./prototype
```

脚本检查根目录的 HTML、`css/` 和 `js/` 中的源码，报告文件、行号、规则和修复建议。退出码 `0` 表示未发现静态违规，`1` 表示发现违规，`2` 表示参数或目录错误。

还需按[验收清单](./SKILL.md#验收清单)进行浏览器实测。其他工程检查只在用户明确要求时执行。

## 目标运行环境与前提

- **浏览器**：桌面端最新稳定版 Chrome（直接使用现代 Web 标准，不为旧版或其他引擎写降级分支与 polyfill）。
- **启动方式**：通过本地静态 HTTP 服务器访问（如 `python3 -m http.server`，经 `http://localhost` 或 `http://127.0.0.1` 打开），不支持 `file://` 协议直接双击打开。

## 许可

本项目采用 [MIT + No Capture License (MITNC-1.1)](./LICENSE)。
