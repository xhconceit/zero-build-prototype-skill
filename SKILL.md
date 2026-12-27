---
name: zero-build-prototype
description: >-
  Build, migrate/clone, or audit zero-build, zero-dependency, offline-ready
  interactive Web prototypes using native HTML, @layer CSS with dual-file design
  tokens, ES Modules, and Light DOM Web Components for latest stable desktop
  Chrome. Use this skill when creating, iterating on, or refactoring an offline
  or no-build HTML+CSS+JS prototype, cloning a project into a static prototype,
  or auditing prototype compliance (no React/Tailwind/npm/CDN).
---

# Zero-Build Prototype（零构建高保真交互原型）

在**零构建、零运行时依赖、零外网请求**前提下，以**全维度零豁免严格规范**交付桌面端最新稳定版 Chrome 原生运行、**前端体验完整的产品级交互原型**——以本地数据层驱动端到端核心业务闭环，上手即像真实上线产品，而非静态页面壳。

## 产品体验完整性与功能模拟

以下规则适用于新建、迁移、复刻、迭代和审计。

- **按体验目标决定实现深度**。优先实现用户能直接操作和验证的部分。涉及专业引擎、复杂算法、外部服务或系统权限时，可以只模拟相应环节，无需为原型重建底层系统。用户明确要求真实执行、结果精度或特定兼容范围时，按该要求实现和验证。
- **保留完整操作路径**。默认用本地数据、预置资源或逻辑补足需要模拟的环节，保留目标产品的入口、正常输入、反馈和后续步骤。不得因实现受限而隐藏或禁用功能、只接受内置样本，或用提示代替操作。
- **让结果跟随用户操作**。保留用户输入、选择和编辑，按当前上下文生成结果。模拟结果与真实结果使用同一套状态更新和渲染逻辑，后续查看、修改和重开都能反映之前的操作。
- **业务界面只呈现产品本身**。页面、弹窗、提示和错误信息不暴露原型身份、模拟机制、开发进度、内部路径或技术限制。保留真实业务校验和可操作的错误反馈。调试和演示工具与业务界面隔离。
- **如实反映操作结果**。用户明确要求基于真实输入得出结果时，不得用预置内容冒充。不得虚报外部操作、数据保存、交易或安全敏感操作已完成。无法满足真实要求时，在对话中说明缺口和可行方案。
- **交付时向用户说明**哪些能力真实可用、哪些由本地模拟，以及这对结果和数据保留的影响。

## 功能验收与停止条件

- **仅在用户明确要求时使用工程检查工具**。新建、迁移、复刻、迭代和审计原型时，默认只执行本技能自带的静态审计和浏览器体验验收。即使所在仓库已配置 Biome、ESLint、Prettier、TypeScript 类型检查、项目构建或测试套件，也不主动运行这些工具或流程，不将其结果作为默认交付条件。“完整检查”或“全面复测”不代表授权使用工程检查工具。用户明确要求后，只执行其指定范围内的检查。
- **用代表性场景验证体验**。围绕核心流程和本次改动，选取常见的非预置输入，检查正常操作、更换输入、失败恢复和后续使用。模拟环节同样要验证结果与输入相符、状态联动正确。
- **按用户影响判断缺陷**。正常输入无法继续、结果与操作无关、数据丢失或反馈与实际状态不符都应列为问题。仅涉及约定范围外的专业精度或罕见兼容差异时，按需说明限制，不计为验收失败。
- **覆盖目标后停止扩展**。完成约定流程和必要检查后，除非有具体失败迹象或用户明确要求，不再穷举输入变体、追查底层实现差异或扩展兼容性测试。“完整检查”也遵循这一边界。

## 任务模式分流

- **新建（Build）**：按下方 1 → 4 步执行（视觉定调见 [references/visual-design.md](./references/visual-design.md)）。
- **迁移 / 基于现有项目复刻（Migrate / Clone）**：**必须先读 [references/clone-parity.md](./references/clone-parity.md)**，完成三清单强制盘点关卡（Gate）后再按 2 → 4 步分阶段推进；原项目真值高于新建默认范式。
- **迭代**沿用原项目所属模式，核对改动涉及的入口、状态与既有布局约束，重构局部组件时不得破坏已有的占位恒定与真实能力。
- **合规审计（Audit）**只执行第 4 步中的检查，不修改项目。静态通过不能代替浏览器验收。**仅输出违规项**（`path/to/file:line — [规则项] 问题描述 → 修复建议`），末尾附通过 / 不通过汇总。

## 4 步执行流程

1. **定调与清单确认**
   - Build：读 [references/visual-design.md](./references/visual-design.md)，完成行业对标与用户确认后写样式。
   - Migrate / Clone：读 [references/clone-parity.md](./references/clone-parity.md)，完成三清单 Gate（目标运行形态、控件形态与视觉/动效真值、能力模拟与省略确认）后再动工。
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
   - **静态扫描**运行 `python3 scripts/audit.py <prototype_dir>`，退出码为 `0` 才算静态检查通过。
   - **业务流程实测**按[功能验收与停止条件](#功能验收与停止条件)选取非预置的有效输入，从入口走到结果，再更换输入或重开记录，核对关联视图与后续操作。验证无效输入、取消或失败后能正确恢复。检查各状态的业务文案，确认没有样本限制、实现说明或虚假成功反馈。
   - **离线与动效/几何实测**：DevTools Network 勾选 **Disable cache** 核验 0 外网 / 0 本地 `404` / 0 Console 错误；实测 ① 图标与同行控件居中/等高偏差 `≤ 1px`、零横向溢出与异常折行；② 全局切换（弹窗/浮层/筛选/主题/设备框）与局部同位状态切换（填充/清空/加载/校验）前后，背景与相邻元素均无非预期位移（**0px**）；③ 带过渡的状态切换期间宿主节点未被销毁重建、动效真实播放，且在 `prefers-reduced-motion: reduce` 下正常归零无死锁。按[动效设计与验收](./references/css-layout-states.md#动效设计与验收)复核切换过程。
   - **关键态截图复核**：审视默认首屏、`[popover]` / `<dialog>` 展开态与设备框/双主题态；Migrate / Clone 按 [references/clone-parity.md](./references/clone-parity.md) 执行并排核对。修复可见偏差或硬性指标不达标的问题后，重新截图并复测受影响的页面与状态。

## 视觉验收与停止条件

适用于新建、复刻和后续精修。默认以**正常观看时视觉一致、交互完整、合规零违规、代码易维护**为交付标准。

1. **按实际使用条件判断。** 复刻时在相同视口、主题、内容和状态下，以浏览器 100% 缩放、原图原尺寸并排核对。检查视觉层级、布局、断行、可读性和控件状态。新建项目按已确认的设计目标检查。
2. **先指出问题，再动手。** 每轮修改前应能说明哪一页、哪个状态存在什么可见或可测的问题。放大图、像素差异率和平均误差仅用于定位。只有用户明确要求逐像素验收或指定量化阈值时，才将其作为交付条件。“尽可能 1:1”本身不要求像素差归零。
3. **达到视觉目标就停止调参。** 如果只剩正常观看难以辨别的字体栅格化、抗锯齿、亚像素取整差异，或为满足对比度和无障碍要求保留的必要差异，立即结束视觉精修。保留已验证的有效改善。禁止仅为降低差异数字而穷举参数、改写字体、叠加滤镜或添加逐字、逐页特例。没有可感知收益的试验改动不纳入交付。
4. **完成验收后定稿。** 对最终版本完成浏览器验收和下方七项合规检查。可见缺陷、交互故障、几何超标、对比度不足和其他违规仍须修复并复测。全部通过即定稿，简要说明必要的保留差异。不得仅因像素统计仍有差值而开启下一轮。未完成的检查须如实标明。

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
- [ ] **产品级交互与存储自愈**已通过冷启动和非预置输入实测，核对了模拟范围和反馈。筛选、排序、晚报早消校验、增删改与撤销联动。状态切换与弹窗开闭 **0px 位移**，过渡生效，减弱动态和降低透明度时无死锁，刷新恢复与脏数据自愈正常。

## 按需参考与工具

- 静态合规审计脚本 → [scripts/audit.py](./scripts/audit.py)
- 既有项目 1:1 复刻规范（Migrate / Clone） → [references/clone-parity.md](./references/clone-parity.md)
- 视觉设计与界面完整性规范 → [references/visual-design.md](./references/visual-design.md)
- CSS 变量（Design Tokens）与亮 / 暗双主题规范 → [references/design-tokens.md](./references/design-tokens.md)
- CSS 级联分层、流体布局、交互状态与动效规范 → [references/css-layout-states.md](./references/css-layout-states.md)
- 禁区、目录边界、HTML/A11y/键盘、Light DOM、JS/弹窗/路由/存储 → [references/architecture-js-a11y.md](./references/architecture-js-a11y.md)
- 真机设备框比例与悬浮演示控制面板规范（按需） → [references/device-frames.md](./references/device-frames.md)
- Chrome 标准实现 13 条强制约束 → [references/chrome-constraints.md](./references/chrome-constraints.md)
