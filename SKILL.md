---
name: zero-build-prototype
description: >-
  Build, migrate/clone, or audit zero-build, zero-dependency, offline-ready
  interactive Web prototypes using native HTML, @layer CSS with dual-file design
  tokens, ES Modules, and Light DOM Web Components for latest stable desktop
  Chrome. Use this skill whenever creating or refactoring an offline/no-build
  HTML+CSS+JS prototype, cloning an existing project into a static prototype,
  or auditing prototype compliance (no React/Tailwind/npm/CDN).
---

# Zero-Build Prototype（零构建高保真交互原型）

在**零构建、零运行时依赖、零外网请求**前提下，以**全维度零豁免严格规范**交付桌面端最新稳定版 Chrome 原生运行、**前端体验完整的产品级交互原型**——以本地数据层驱动端到端核心业务闭环，上手即像真实上线产品，而非静态页面壳。

## 任务模式分流

- **新建（Build）**：按下方 1 → 4 步执行（视觉定调见 [references/visual-design.md](./references/visual-design.md)）。
- **迁移 / 基于现有项目复刻（Migrate / Clone）**：**必须先读 [references/clone-parity.md](./references/clone-parity.md)**，完成三清单强制盘点关卡（Gate）后再按 2 → 4 步分阶段推进；原项目真值高于新建默认范式。
- **合规审计（Audit）**：跳过 1 → 3 步，先运行 `python3 scripts/audit.py <prototype_dir>` 完成确定性静态扫描，再对照 `references/` 人工核对动态与视觉项；**仅输出违规项**（`path/to/file:line — [规则项] 问题描述 → 修复建议`），末尾附通过 / 不通过汇总。

## 4 步执行流程

1. **定调与清单确认**
   - Build：读 [references/visual-design.md](./references/visual-design.md)，完成行业对标与用户确认后写样式。
   - Migrate / Clone：读 [references/clone-parity.md](./references/clone-parity.md)，完成三清单 Gate（目标运行形态、控件形态与视觉/动效真值、降级模拟与省略确认）后再动工。
   - 同步确认端到端核心用户旅程（默认新用户冷启动起步 + `store.js` 预置完整种子数据）、默认终端形态与是否启用悬浮演示面板（[references/device-frames.md](./references/device-frames.md)）。
   - 运行前提：桌面端最新稳定版 Chrome + 本地静态 HTTP 服务（不支持 `file://`）。
2. **搭建目录与双文件 Token 底座**
   - 目录与模块边界见 [references/architecture-js-a11y.md](./references/architecture-js-a11y.md)。
   - `palette.css` + `tokens.css`（含单/双主题对称与断点契约表）见 [references/design-tokens.md](./references/design-tokens.md)。
   - `@layer` 分层、流体布局、状态矩阵与动效规则见 [references/css-layout-states.md](./references/css-layout-states.md)。
3. **先数据层、再持久外壳与增量渲染（Data First）**
   - 先完成 `store.js` 数据模型、种子数据与业务操作，再构建 Light DOM 组件实时派生渲染（**严禁在静态 HTML 写死业务数据**）。
   - 遵循零死控件、原生 `<dialog>` / `[popover]`、Hash 路由与存储容错（[references/architecture-js-a11y.md](./references/architecture-js-a11y.md)），全程遵守 [references/chrome-constraints.md](./references/chrome-constraints.md)。
4. **静态审计 + 浏览器闭环验收**
   - **静态扫描**：运行 `python3 scripts/audit.py <prototype_dir>`，修至退出码为 `0`。
   - **离线与动效/几何实测**：DevTools Network 勾选 **Disable cache** 核验 0 外网 / 0 本地 `404` / 0 Console 错误；实测 ① 图标与同行控件居中/等高偏差 `≤ 1px`、零横向溢出与异常折行；② 交互切换（弹窗/浮层/筛选/主题/设备框）背景与周围布局 **0px 位移**；③ 带过渡的状态切换期间宿主节点未被销毁重建、动效真实播放，且在 `prefers-reduced-motion: reduce` 下正常归零无死锁。
   - **关键态截图复核**：审视默认首屏、`[popover]` / `<dialog>` 展开态与设备框/双主题态；Migrate / Clone 按 [references/clone-parity.md](./references/clone-parity.md) 执行并排核对。

## 10 条核心铁律

1. **零构建 / 零依赖 / 零外网**：严禁前端框架（React/Vue/Tailwind）、`npm`/`TS`/打包器、外网 CDN/字体与旧浏览器降级分支。
2. **视觉秩序与状态完备**：有基准必忠实还原，新建必先定调；全站唯一主强调色、严禁 Emoji 充当 UI 图标、同心圆角、常态/空态/错误态完备（异步区域补加载态）。
3. **原生原语优先**：严禁无语义 `<div>`/`<span>` 模拟控件；非提交 `<button>` 显式声明 `type="button"`；显隐仅走 `hidden` / `<dialog>` / `[popover]`。
4. **全量 `@layer` 入层**：`<head>` 预声明 `reset, tokens, typography, icons, components, layout`；除顶层 `@property` 外严禁未分层规则或裸 `@import`；`!important` 仅限 `@layer reset` 两条系统底线。
5. **双文件 Token 单一消费源**：`palette.css` 唯一存 `#xxxxxx` 与 `--opacity-*`（业务严禁直引）；其余代码仅消费 `tokens.css`（整数 `px`、无单位行高、`ms` 时长、无 `var()` 硬编码 fallback；复刻模式允许继承源项目 `clamp()` 流式字阶，见 `clone-parity.md`）。
6. **主题一致性与双主题对称**：单主题同步 `color-scheme` 与 `<meta name="theme-color">`；双主题 `.theme-dark` 仅挂 `:root`，键名 100% 对称且零尺寸变动，严禁自定义属性 `light-dark()` 与组件级 `.theme-dark` 补丁。
7. **产品级交互与零位移**：默认新用户冷启动态开屏（种子数据预置在 `store.js`）；单数据源实时驱动全视图，零死控件与 `href="#"`；交互态直绑原生伪类与 HTML/ARIA 属性；六态/五态完整且状态切换零几何位移。
8. **Light DOM 持久外壳**：严禁 `attachShadow()`；宿主仅声明 `display: contents`；稳定外壳须持久挂载并增量更新，**严禁整树 `replaceChildren()` 销毁重建中断 CSS 过渡、焦点或打开态浮层**；全局监听（每次新建 `AbortController`）与 `Observer` 断开时销毁。
9. **安全 DOM 与原生弹窗**：严禁动态 `innerHTML` 拼接、内联 `on*`、`eval` 与阻塞弹窗（`alert`/`confirm`/`prompt`）；动态 URL 经白名单校验；模态采用 `<dialog closedby="...">` + `requestClose()`。
10. **存储容错与源码清洁**：键名 `<project>-<domain>-v<n>`，严禁 `localStorage.clear()`；读写 `try/catch` + 结构校验 + 异步中间态收敛 + `pagehide` 落盘；资源本地化；零行内/命令式视觉样式、`console.log` 与孤儿变量。

## 交付前自检清单（7 项全过，零豁免）

- [ ] **静态合规审计通过**：`python3 scripts/audit.py <prototype_dir>` 退出码为 `0`（0 违规）。
- [ ] **离线与零报错**：DevTools Network 勾选 **Disable cache** 走完核心流程，**0 外网请求、0 本地 `404`**，Console **0 错误/异常**。
- [ ] **既有项目 1:1 核对（Migrate / Clone 必检）**：按 [references/clone-parity.md](./references/clone-parity.md) 完成三清单与并排复核（运行形态、控件载体与档位、亮/暗实效配色、字阶、动效真值及演示辅助隔离）。
- [ ] **视觉秩序与界面完备性**：单视图唯一 `<h1>`、数值 `tabular-nums`、同心圆角、无 Emoji 图标；常态/空态/错误态与真实演示数据完备。
- [ ] **主题与对比度**：`color-scheme`、Canvas 与 `theme-color` 同步；双主题首屏零闪烁、切换零重排；正文对比度 ≥ 4.5:1，大标题/边框/图标 ≥ 3:1（WCAG AA）。
- [ ] **壳层持久性与无障碍**：稳定外壳持久挂载、增量更新（未销毁重建中断过渡/焦点/浮层）；纯键盘全流程可达、中文 IME 防误触、`[aria-disabled="true"]` 已拦截、`closedby` / `requestClose()` 正常。
- [ ] **产品级交互与存储自愈**：新用户冷启动可走通核心闭环；筛选/排序/晚报早消校验/增删改撤销真实联动；状态切换与弹窗开闭 **0px 位移**；过渡真实生效且减弱动态/降低透明度退化无死锁；刷新恢复与脏数据自愈正常。

## 按需参考与工具

- 静态合规审计脚本 → [scripts/audit.py](./scripts/audit.py)
- 既有项目 1:1 复刻规范（Migrate / Clone） → [references/clone-parity.md](./references/clone-parity.md)
- 视觉设计与界面完整性规范 → [references/visual-design.md](./references/visual-design.md)
- CSS 变量（Design Tokens）与亮 / 暗双主题规范 → [references/design-tokens.md](./references/design-tokens.md)
- CSS 级联分层、流体布局、交互状态与动效规范 → [references/css-layout-states.md](./references/css-layout-states.md)
- 禁区、目录边界、HTML/A11y/键盘、Light DOM、JS/弹窗/路由/存储 → [references/architecture-js-a11y.md](./references/architecture-js-a11y.md)
- 真机设备框比例与悬浮演示控制面板规范（按需） → [references/device-frames.md](./references/device-frames.md)
- Chrome 标准实现 13 条强制约束 → [references/chrome-constraints.md](./references/chrome-constraints.md)
