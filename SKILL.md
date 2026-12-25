---
name: zero-build-prototype
description: >-
  Build, migrate, or audit high-fidelity zero-build, zero-dependency, offline-ready
  interactive Web prototypes using native HTML, @layer CSS with dual-file design
  tokens, ES Modules, and Light DOM Web Components for latest stable desktop Chrome.
  适用于创建或重构高保真零构建交互原型、离线原型、HTML/CSS/JS 单文件原型迁移、
  原生 Web Components 原型及静态合规审计（无 React/Tailwind/npm/CDN）。
---

# Zero-Build Prototype（零构建高保真交互原型）

在**零构建、零运行时依赖、零外网请求**前提下，以**全维度零豁免严格规范**交付桌面端最新稳定版 Chrome 原生运行、**前端体验完整的产品级交互原型**——以本地数据层驱动端到端核心业务闭环，上手即像真实上线产品，而非静态页面壳。

## 任务模式分流

- **新建（Build）**：按下方 1 → 4 步完整执行。
- **迁移 / 基于现有项目复刻（Migrate / Clone）**：**1:1 忠实复刻既有项目/设计稿为最高优先级**（用于先在原型上迭代验证新功能、再回迁正式项目）——先过步骤 1 强制盘点关卡（锁定目标运行形态与条件分支，逐文件输出盘点清单，未盘点完禁止写第一行原型代码），再独立于原型目录按 2 → 4 步重构；多视图/多弹窗项目须按屏分阶段推进与核对，既有部分 1:1 还原不改版、新增功能自然融入原项目风格、原型演示辅助入口仅置于悬浮演示面板，不污染原项目生产源码。
- **合规审计（Audit）**：跳过 1 → 3 步，直接对照下方 7 项清单与 `references/` 逐项扫描，**仅输出违规项**，统一使用 `path/to/file:line — [规则项] 问题描述 → 修复建议` 格式，末尾附通过 / 不通过汇总。

## 4 步严格执行流程

1. **视觉定调与核心交互清单确认**
   - 必须先阅读 [references/visual-design.md](./references/visual-design.md)：有既有设计稿/参照基准时忠实还原基准视觉气质；从零新建原型时必须先结合产品领域联网调研行业对标、提出备选视觉方向并经用户确认后再编写样式，严禁擅自套用默认蓝灰模板。
   - **Migrate / Clone 强制盘点关卡（Gate）**：基于既有项目复刻时，**动工写第一行原型代码前**必须逐文件读完原项目相关源码并先列出三份清单——① **「目标运行形态与条件分支清单」**（明确以 Web / 桌面端 / 移动端哪一运行态为基准，逐条列出端型、平台或能力开关控制的条件渲染项及对应处理策略，严禁默认按简版静默裁掉目标形态的既有元素）；② **「原项目页面 / 弹窗 / 控件形态清单」**（含真实文件名、标题与关键文案、各控件的交互载体形态与选项档位——如弹层/抽屉/行内控件与交互方向——以及亮/暗实效语义色与大标题字阶真值）；③ **「因零依赖需降级模拟的能力清单」**（如本地存储、文件解析、原生桌面能力、外部接口及对应模拟方案；确需省略项须经用户确认，严禁静默裁剪）。未盘点完禁止进入步骤 2；当源项目含多个核心视图或弹窗时，严禁单轮盲写全量页面，须先完成底座与首屏真值核对后再按屏推进；后续多轮修改亦须对照清单全量对账，严禁只盯当次 diff 打补丁。
   - 同步梳理并确认本产品的**端到端核心用户旅程（从新用户冷启动起步的主流程 + 空态/错误态边界路径）、关键状态流转与本地数据模型**；按**“完整产品交互、新用户冷启动优先”**规划（默认首次打开进入新用户初始态，引导亲手走通第一步，同时在 `store.js` 备好完整种子数据供一键加载示例或切换老用户演示态），并按需确认默认终端形态与是否启用**可拖拽左右贴边悬浮演示控制面板**（详见 [references/device-frames.md](./references/device-frames.md)）。
   - 确认运行前提：桌面端最新稳定版 Chrome + 本地静态 HTTP 服务器（如 `python3 -m http.server`），不支持 `file://` 直接打开。
2. **搭建目录与双文件视觉变量底座**
   - 按 [references/architecture-js-a11y.md](./references/architecture-js-a11y.md) 建立扁平静态目录（`index.html`、`css/`、`js/`、`assets/`）。
   - 按 [references/design-tokens.md](./references/design-tokens.md) 建立 `palette.css`（唯一原始色值表）与 `tokens.css`（命名与引用纪律、单/双主题语义色——启用双主题时 100% 对称、六类必建变量完整明细与注释断点契约表）。
   - 按 [references/css-layout-states.md](./references/css-layout-states.md) 配置 `@layer` 级联分层、流体布局、六态/五态状态矩阵与动效退化规则。
3. **先数据层、再交互渲染与 Light DOM 组件（Data First）**
   - **先实现 `store.js` 数据层**：先定义本地数据模型、贴合语境的种子数据与全部业务操作方法（增删改查、搜索/筛选/排序、状态流转），再编写从 `store` 实时派生渲染全部列表、详情、徽标与统计计数的组件与事件绑定（**严禁先在静态 HTML 写死业务数据再打补丁**）。
   - **零死控件与原生组件**：按 [references/visual-design.md](./references/visual-design.md) 交互闭环要求，严禁 `href="#"` 空链接、死按钮与“开发中”占位弹窗；按 [references/architecture-js-a11y.md](./references/architecture-js-a11y.md) 实现 `<prefix>-*` Light DOM 自定义元素、安全 DOM、原生 `<dialog>` / `[popover]`、Hash 路由、键盘交互契约与 `localStorage` 容错。
   - 全程强制遵守 [references/chrome-constraints.md](./references/chrome-constraints.md) 中的 13 条 Chrome 标准实现强制约束。
4. **全维度核验与浏览器闭环验收（DOM 几何实测 + 多关键态截图复核）**
   - 逐项核对下方 7 项交付前自检清单（零豁免），并在本地静态 HTTP 服务 + 最新稳定版 Chrome 下完成离线检查（勾选 Disable cache）、纯键盘与系统无障碍偏好核验，以及以下两层硬验收：
   - **DOM 几何实测（硬数字兜底）**：在浏览器页面上下文中基于 `getBoundingClientRect()` 实测并确认——① 图标容器 / 纯图标按钮内图标中心偏差 `|Δx| ≤ 1px`、`|Δy| ≤ 1px`；② 同一水平行内兄弟控件高度差与垂直中线差 `≤ 1px`；③ 零意外横向溢出（`scrollWidth > clientWidth`）与按钮/Tab 意外折行；④ 实操核心交互（切 Tab、筛选、报错、增删改、开闭弹窗与浮层、切主题/设备框及刷新恢复）时状态真实联动且**背景与周围布局 0px 位移**。超标立刻修完重测。
   - **关键态截图目视复核（Critique & Polish）**：分别截取并亲眼审视 ① 默认首屏、② 展开代表性 `[popover]` / `<dialog>` 态（确认贴合触发源且不越界）、③ 启用设备框 / 悬浮控制面板 / 双主题时的展开与切换态；**若基于既有项目/设计稿复刻，必须结合原项目运行截图（无截图且可本地启动时先截同视口同主题参考图）或源码实际计算值做并排核对**，逐区确认目标运行形态元素、控件载体形态与档位、亮/暗实效配色与激活态、字阶比例、文案及交互链路 1:1 还原（无擅自增删、改版或将演示辅助控件侵入业务界面）；同时审视设备框拟真度、跨区垂直基准线、同行对齐与留白呼吸感；**发现任何偏差或瑕疵修完后必须重新截图复核**再交付。

## 10 条核心铁律

1. **零构建 / 零依赖 / 零外网**：严禁前端框架（React/Vue/Tailwind）、`npm`/`TS`/打包器、外网 CDN/字体与旧浏览器降级分支。
2. **视觉秩序与状态完备**：有基准必忠实还原，从零新建必先定调；全站唯一主强调色、严禁 Emoji 充当 UI 图标、同心圆角、数据区域常态/空态/错误态完备（涉及异步流程时补齐加载态）。
3. **原生原语优先**：严禁无语义 `<div>`/`<span>` 模拟控件；非提交 `<button>` 必须显式声明 `type="button"`；显隐仅走 `hidden` / `<dialog>` / `[popover]`。
4. **全量 `@layer` 入层**：`<head>` 必须预声明 `reset, tokens, typography, icons, components, layout`；除顶层 `@property` 外严禁未分层规则或裸 `@import`；`!important` 仅限 `@layer reset` 两条系统底线。
5. **双文件 Token 单一消费源**：`palette.css` 唯一存 `#xxxxxx` 与 `--opacity-*`（业务严禁直引）；其余样式、HTML、SVG、JS 仅消费 `tokens.css`（整数 `px`、无单位行高、`ms` 时长、无 `var()` 硬编码 fallback；复刻模式继承源项目流式字阶 `clamp()` 允许声明于 `tokens.css`）。
6. **主题一致性与双主题对称**：单主题在 `:root` 同步 `color-scheme` 与 `<meta name="theme-color">`；启用亮 / 暗双主题时 `.theme-dark` 仅挂 `:root`，双端键名 100% 对称且切换零尺寸变动，严禁自定义属性 `light-dark()` 与组件级 `.theme-dark` 补丁。
7. **产品级交互、新用户冷启动优先与零位移**：默认以**新用户冷启动初始态**开屏（如未初始化 / 0 数据 / 首次引导，引导亲手走完第一步，除非用户指定默认老用户态或既有基准另有规定；完整种子数据预置在 `store.js` 供加载示例或切换演示）；单数据源实时驱动全视图与计数，严禁静态 HTML 写死数据、死控件或 `href="#"`；交互态直绑原生伪类与 HTML/ARIA 属性（严禁 `.active`/`.is-open`）；触发类六态用专用按压色与不透明禁用色，文本输入五态严禁套按压色；所有状态切换零几何位移。
8. **Light DOM 零盒宿主**：严禁 `attachShadow()`；自定义元素宿主仅声明 `display: contents`，无障碍/几何/容器查询/滚动/路由 `hidden` 全部下沉内部语义根；全局监听（每次新建 `AbortController`）与 `Observer` 断开时必须销毁。
9. **安全 DOM 与原生弹窗**：严禁动态 `innerHTML` 拼接、内联 `on*`、`eval` 与阻塞弹窗（`alert`/`confirm`/`prompt`）；动态 URL 必须经白名单校验（预览走受控 `blob:`）；模态采用 `<dialog closedby="...">` + `requestClose()`。
10. **存储容错与源码清洁**：键名 `<project>-<domain>-v<n>`，严禁 `localStorage.clear()`；读写 `try/catch` + 结构校验 + 刷新恢复正常（含持久化异步任务时须将未完成中间态收敛为安全终态）+ `pagehide` 落盘；资源/Favicon 全本地化；零行内/命令式视觉样式、`console.log`、死代码与孤儿变量。

## 交付前自检清单（7 项全过，零豁免）

- [ ] **离线与零报错**：DevTools Network 勾选 **Disable cache** 走完核心流程，**0 外网请求、0 本地 `404`**（含 Favicon/字体），Console **0 错误/异常**。
- [ ] **既有项目 1:1 逐屏核对（Migrate / Clone 必检）**：逐页、逐弹窗对照原项目运行截图（或实际展开的计算值）与三份盘点清单完成并排核对——目标运行形态与条件渲染元素未静默裁剪；标题栏、首屏构图、字阶比例、控件载体形态与选项档位未被概括改版；亮/暗实效语义色、激活态与主题开关策略未被 Skill 默认范式覆盖；零依赖降级模拟已完整兜底，原型专用演示辅助入口均收归悬浮控制面板、未侵入业务界面。
- [ ] **视觉秩序与界面完备性**：有基准则忠实还原、新建则完成定调；唯一主强调色、无 Emoji 功能图标、同心圆角、单视图唯一 `<h1>`、数值 `tabular-nums`；数据区域常态/空态/错误态完备（涉及异步流程时补齐加载态），真实演示数据完备。
- [ ] **CSS 分层与变量纯净度**：选择器规则全量入 `@layer` 无泄漏（`@property` 顶层注册除外）、无裸 `@import`；无越级直引 `palette.css`、无裸色值/裸圆角/裸阴影/亚像素 `px`、无 `transition: all`、无 `var()` 硬编码 fallback、无 `light-dark()`、无 `100vh`/常流 `100vw`、无超白名单 `!important`、无组件级 `.theme-dark` 补丁、无孤儿变量。
- [ ] **主题与对比度**：`color-scheme`、Canvas 与 `theme-color` 同步；启用双主题时亮/暗键名 100% 对称、首屏零闪烁、切换零重排；正文对比度 ≥ 4.5:1，大标题/边框/图标 ≥ 3:1（WCAG AA）。
- [ ] **HTML、Light DOM 与安全**：非提交 `<button>` 100% `type="button"`；零静态行内 `style` / 命令式 `el.style` / `cssText` / 内联 `on*` / `eval` / 动态 `innerHTML`；动态 URL 经白名单校验；无 `attachShadow`，宿主零盒合规且断开时监听/Observer 完整释放。
- [ ] **产品级交互（新用户冷启动优先）、键盘、无障碍与存储自愈**：首次打开默认进入新用户冷启动态并可顺畅走通第一步创建/初始化（同时可通过示例入口或演示面板切至完整种子数据态）；单一本地数据源实时驱动全视图与统计计数（严禁写死静态数据穿帮），零死控件与占位假交互（已在浏览器中实操验证端到端核心流程：冷启动起步、搜索/筛选/排序、晚报早消表单校验、增删改与反馈/撤销全部真实联动）；六态/五态完整且**任意状态切换与弹窗/浮层开闭背景及周围布局 0px 位移**（`[aria-disabled="true"]` 已拦截）；无阻塞弹窗，`closedby` / `requestClose()` / 顶层退场 / 异步下载释放正常；纯键盘全流程可达、中文 IME 防误触正常；减弱动态效果、降低透明度与高对比度模式退化无死锁；刷新恢复正常（含持久化异步任务时须将未完成中间态收敛为安全终态）、脏数据/配额异常自愈正常，无 `localStorage.clear()`。

## 按需参考

- 视觉设计与界面完整性严格规范 → [references/visual-design.md](./references/visual-design.md)
- CSS 变量（Design Tokens）与亮 / 暗双主题完整规范 → [references/design-tokens.md](./references/design-tokens.md)
- CSS 级联分层、流体布局、交互状态与动效规范 → [references/css-layout-states.md](./references/css-layout-states.md)
- 禁区、目录边界、HTML/A11y/键盘、Light DOM、JS/弹窗/路由/存储 → [references/architecture-js-a11y.md](./references/architecture-js-a11y.md)
- 真机设备框比例与悬浮演示控制面板规范（按需） → [references/device-frames.md](./references/device-frames.md)
- Chrome 标准实现 13 条强制约束 → [references/chrome-constraints.md](./references/chrome-constraints.md)
