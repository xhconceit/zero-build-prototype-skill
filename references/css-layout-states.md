# CSS 级联分层、流体布局、交互状态与动效严格规范

## 1. `@layer` 级联分层

在 `index.html` `<head>` 所有样式表之前，必须通过内联 `<style>` 预声明固定层序：`@layer reset, tokens, typography, icons, components, layout;`（普通样式越靠后优先级越高）。

- **全量入层**：每个 CSS 文件（含本地图标 CSS）的全部选择器样式规则（含 `@media` / `@supports` 内部规则）必须包裹入对应 `@layer`，严禁漏出任何未分层规则；外部或本地 `@import` 必须显式携带 `layer(...)`；`@property` 必须置于样式表顶层（详见 [chrome-constraints.md](./chrome-constraints.md)）。
- **层间职责与低权重**：跨层覆盖必须依靠层序生效，严禁堆砌多层父级、重复类名或 `#id` 抢权重。
  - `@layer components`：仅负责共享控件自身外观、内边距、自身固有尺寸（引用尺寸 Token）及仅供内部子元素/伪元素定位用的局部 `position: relative`；严禁写面向父容器或页面的外部布局属性（外部 `margin`、页面定位 `fixed` / `sticky`、`align-self`、`justify-self`、`grid-area`、`order`）。
  - `@layer layout`：位于 `components` 之后，负责应用骨架、容器占位/间隙及特定视图对共享组件的页面专有布局覆写。
- **`!important` 唯一白名单（统一置于 `@layer reset`）**：除以下两条系统底线外，全站样式表严禁使用 `!important`：
  - 原生隐藏属性：`[hidden]:not([hidden="until-found"])` 声明 `display: none !important`。
  - 减弱动态效果：`@media (prefers-reduced-motion: reduce)` 下对 `*, *::before, *::after, ::backdrop, ::details-content, ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*)` 声明 `animation: none !important; transition: none !important; scroll-behavior: auto !important;`。

## 2. 流体布局与响应式

- **盒模型与防撑破**：全局必须声明 `box-sizing: border-box`；Flex 与 CSS Grid 下的可伸缩容器或文本列必须声明 `min-width: 0`，纵向独立滚动容器必须声明 `min-height: 0`；长文本容器必须声明 `overflow-wrap: anywhere`；所有文字在 `typography.css` 中统一绑定 `tokens.css` 的字阶、行高与字重档位，严禁在组件中散写字号、行高或字重。
- **网格间隙、视口与滚动隔离**：布局间距必须由 Flex / Grid 的 `gap` 控制（严禁 `float` 或单侧 `margin` 凑间隙），边距与定位优先采用逻辑属性（`padding-inline`、`padding-block`、`margin-inline`、`inset`）；全高应用外壳必须使用 `100dvh`（严禁 `100vh`），常规文档流全宽优先使用 `100%`（严禁滥用 `100vw`）；内部滚动容器必须声明 `overscroll-behavior: contain` 与标准细滚动条（`scrollbar-width: thin` + `scrollbar-color`，严禁混写 `::-webkit-scrollbar`）；多行输入框自适应高度必须直接使用原生 `field-sizing: content`（严禁赋值 `el.style.height`）。
- **容器查询与标准断点**：组件级自适应优先采用弹性网格或 `@container` 容器查询；视口 `@media` 必须直接使用 `tokens.css` 头部契约表登记的固定像素断点值（严禁 `var()`），并统一采用 Media Queries Level 4 互补区间语法（向下收窄用 `width < bp`，向上扩展用 `width >= bp`），严禁散写临时像素断点。

## 3. 控件交互状态矩阵

- **低权重、原生属性与成对配色**：基础默认规则优先使用零权重 `:where()`，多选择器收敛优先使用 `:is()`，CSS 原生嵌套深度严禁超过 3 层；交互状态必须直绑原生伪类与 HTML / ARIA 属性（`:hover`、`:active`、`:focus-visible`、`:disabled`、`:read-only`、`[open]`、`[hidden]`、`[aria-pressed="true"]`、`[aria-selected="true"]`、`[aria-expanded="true"]`、`[aria-current]`、`[aria-invalid="true"]`、`[aria-disabled="true"]`、`[aria-busy="true"]`），严禁制造重复状态类名（如 `.active`、`.is-open`、`.is-disabled`）；任何修改 `background` / `background-color` 的规则必须同步确认或显式声明配对 `color`。
- **触发与选择类控件六态**（按钮、导航项、选择器触发器、标签页、开关、单/复选框、滑块手柄、可点击卡片/列表项，严格按先后顺序声明，防止普通 `:hover` 冲掉常驻选中底色）：
  1. **默认态**：满足 `tokens.css` 最小安全点击热区尺寸档位。
  2. **悬停态**：限定 `:not(:disabled, [aria-disabled="true"]):hover`，位于选中态与按下态之前。
  3. **选中 / 激活态**：区分常驻选中底色与瞬时悬停底色；采用 `--color-bg-strong` 强底色的选中控件按下时须配对 `--color-bg-strong-pressed` 与 `--color-fg-on-strong`。
  4. **按下态**：限定 `:not(:disabled, [aria-disabled="true"]):active` 并使用专用语义按压色（区分普通按压与主操作按压），严禁仅用降透明（如 `opacity: 0.7`）敷衍按压态。
  5. **键盘焦点态**：统一使用 `:focus-visible` 配合语义焦点环（`outline` + `outline-offset`）正交叠加，严禁无替代地设置 `outline: none`。
  6. **禁用态**：使用专用不透明禁用语义变量（前景、底色、边框）并固定 `opacity: 1; cursor: default;`（幽灵/图标按钮禁用时底色保持 `transparent`），严禁叠加半透明 `opacity` 导致透底串色与对比度失控；`[aria-disabled="true"]` 必须由 JS 主动拦截激活（见 [chrome-constraints.md](./chrome-constraints.md)）。
- **文本输入类控件五态与复合焦点环**（文本型 `<input>`、`<textarea>`）：严禁套用按钮按压底色；严格按 `默认 → 悬停 → 聚焦（:focus-visible） → 校验错误（[aria-invalid="true"]） → 只读 / 禁用（:read-only / :disabled，禁用态 <textarea> 声明 resize: none）` 顺序实现；复合输入容器必须通过父容器 `:has(...)` 将焦点环提升至外框并隐藏内层裸输入框焦点框（内层优先用 `outline-color: transparent` 兼顾 `forced-colors`），选择器必须精确限定主文本输入控件并排除 `checkbox`、`radio`、`file`、`range` 及内嵌浮层控件。
- **状态切换零几何位移**：任意状态切换严禁改变元素原有的盒模型占位尺寸；状态边框变化必须通过预留等宽 `transparent` 边框、绝对定位伪元素内框或独立 `outline` 实现。

## 4. 动效执行与系统无障碍适配

- **过渡纪律与顶层进退场**：严禁 `transition: all`（每条 `transition` 必须显式列明具体过渡属性）；需要对局部自定义属性做连续过渡插值时必须先在顶层通过 `@property` 注册；Top Layer 元素（`showModal()` 的 `<dialog>`、`::backdrop`、`[popover]`）进出场必须直接使用原生 `@starting-style` + `transition-behavior: allow-discrete` + `overlay`；折叠面板 `<details>` 展开必须结合 `interpolate-size: allow-keywords` 与 `::details-content`（配合 `content-visibility` 的 `allow-discrete`）。
- **背景防滚与退场防误点**：主滚动容器默认态必须常驻声明 `scrollbar-gutter: stable`；模态弹窗打开时按布局形态精确锁定实际承担背景滚动的容器（避免同时盲目锁定 `html` 与 `body` 引发滚动位异常），可滚动 `<dialog>` 自身必须声明 `overscroll-behavior: contain`；非模态浮层优先采用 `[popover="auto"]`，所有处于收起或退场过渡态的节点（`[hidden]`、`:not([open])`、`:not(:popover-open)`）必须同步声明 `pointer-events: none`。
- **特性保护与系统无障碍退化**：最新稳定版 Chrome 已稳定支持的标准属性（如无前缀 `backdrop-filter`）可直接使用，仅对仍在演进中的实验性增强属性或可选视觉增强（如以标准 `border-radius` 保底的 `corner-shape`）包裹 `@supports`；位移与缩放进场规则必须置于 `@media (prefers-reduced-motion: no-preference)` 内，JS 等待动画结束前必须检测减弱动态效果偏好；必须实现 `@media (prefers-reduced-transparency: reduce)` 全局关闭所有浮层与弹窗遮罩的 `backdrop-filter` 并自动回退为不透明语义实色背景。
