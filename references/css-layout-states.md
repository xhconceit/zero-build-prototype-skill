# CSS 级联分层、流体布局、交互状态与动效规范

## 1. `@layer` 级联分层

在 `index.html` `<head>` 所有样式表之前，先用内联 `<style>` 锁定层序（靠后优先级更高）：

```css
@layer reset, tokens, typography, icons, components, layout;
```

- **全量入层**：每个 CSS 文件（含本地图标 CSS）的全部选择器规则与 `@media` / `@supports` 内部规则都必须归入对应 `@layer`，严禁漏出未分层规则。
- **导入与 `@property`**：`@import`（外部或本地）必须显式携带 `layer(...)`；`@property` 必须写在样式表顶层（详见 [chrome-constraints.md](./chrome-constraints.md)）。
- **靠层序而非堆权重**：跨层覆盖依靠层序生效，严禁堆叠多层父级、重复类名或 `#id` 抢权重。

### 层间职责边界

| 层 | 允许职责 | 禁止事项 |
| :--- | :--- | :--- |
| `@layer components` | 共享控件的外观、内边距、固有尺寸（引用尺寸 Token），以及仅供内部子元素/伪元素定位的 `position: relative` | 外部 `margin`、页面定位 `fixed` / `sticky`、`align-self`、`justify-self`、`grid-area`、`order` |
| `@layer layout` | 应用骨架、容器占位与间隙、特定视图对共享组件的页面专有布局覆写 | 与 `components` 重复定义基础控件视觉 |

### `!important` 唯一白名单（仅限 `@layer reset`）

全站除以下两条系统底线外，严禁使用 `!important`：

```css
@layer reset {
  [hidden]:not([hidden="until-found"]) { display: none !important; }

  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after, ::backdrop, ::details-content,
    ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) {
      animation: none !important;
      transition: none !important;
      scroll-behavior: auto !important;
    }
  }
}
```

---

## 2. 流体布局与响应式

| 场景 | 必须做法 | 严禁做法 |
| :--- | :--- | :--- |
| 盒模型与防撑破 | 全局 `box-sizing: border-box`；Flex/Grid 可伸缩列加 `min-width: 0`；纵向独立滚动容器加 `min-height: 0`；长文本加 `overflow-wrap: anywhere` | 省略 `min-width: 0` / `min-height: 0` 导致网格撑破 |
| 排版归属 | 在 `typography.css` 统一绑定 `tokens.css` 字阶、行高与字重 | 在组件样式中散写字号、行高或字重 |
| 间距与逻辑属性 | 用 Flex/Grid `gap` 控距；优先使用 `padding-inline`、`padding-block`、`margin-inline`、`inset` | `float` 或单侧 `margin` 凑间隙 |
| 视口尺寸 | 全高外壳用 `100dvh`；常规文档流全宽用 `100%` | `100vh`；常规流滥用 `100vw` |
| 滚动与输入高度 | 内部滚动容器设 `overscroll-behavior: contain` + `scrollbar-width: thin` + `scrollbar-color`；多行输入框用 `field-sizing: content` | 混写 `::-webkit-scrollbar`；JS 赋值 `el.style.height` |
| 响应式断点 | 组件级优先弹性网格或 `@container`；视口 `@media` 用 `tokens.css` 契约表固定像素 + Level 4 互补区间（`width < bp` / `width >= bp`） | `@media` 中写 `var()`；散写临时像素断点 |
| 几何对齐铁律 | ① **垂直基准线统一**：上下相邻区块（顶栏 / 工具栏 / 内容区 / 列表项）共享同一水平起点与内边距；② **同行等高与光学居中**：同行控件（输入框 / 选择器 / 按钮）高度一致且中线齐平，组内紧、组间松，标题上方留白大于下方；③ **同排卡片齐底**：同排卡片等高，标题线与底部操作栏严格齐平 | 上下区块各自写不同左右缩进；同行控件高矮不一；同排卡片底部参差不齐 |

### 微工艺与细节底线

| 细节 | 交付标准 |
| :--- | :--- |
| 图标居中 | 纯图标按钮与图标容器内的图标必须水平垂直光学居中、不变形不被压扁，无 1–2px 基线偏移 |
| 防折行与截断 | 按钮、Tab、徽章与短导航标签严禁异常折行；有限宽度的单行标题与多行摘要须优雅省略截断，不得撑破容器 |
| 排版防孤字 | 标题与正文段落保持均衡换行，避免末行残留孤立单字 |
| 防误选与勾选对齐 | 交互控件与拖拽手柄在连点或拖拽时不得误选中文字；单/复选框与标签共享完整点击热区，多行说明时勾选框对齐首行文字中线 |
| 媒体防变形 | 头像、封面与缩略图保持原比例裁剪填满，无拉伸变形与底部多余空隙 |
| 吸顶 / 吸底防透字 | 吸顶顶栏、表头与吸底操作栏必须具备明确背景遮挡与边界分隔，滚动经过时严禁下方文字透出重叠 |
| 原生表面主题化 | 文本选中高亮底色、输入框光标色与链接下划线偏移统一取自 `tokens.css` 色板，不留浏览器默认色 |

---

## 3. 控件交互状态矩阵

### 通用规则

- **低权重与嵌套上限**：基础默认样式优先 `:where()`，多选择器收敛优先 `:is()`，原生嵌套深度 **≤ 3 层**。
- **状态直绑原生属性**：直接绑定 `:hover`、`:active`、`:focus-visible`、`:disabled`、`:read-only`、`[open]`、`[hidden]` 及 `aria-pressed` / `aria-selected` / `aria-expanded` / `aria-current` / `aria-invalid` / `aria-disabled` / `aria-busy`；严禁造 `.active`、`.is-open`、`.is-disabled` 等重复状态类名。
- **成对配色**：任何修改 `background` / `background-color` 的规则必须同步确认或显式声明配对 `color`。
- **零布局偏移不变量（Zero Layout Shift）**：任意交互触发前后（悬停、选中、同位状态切换、加载、校验、筛选、切主题、浮层或弹窗开闭），**非目标元素与背景画布的几何位置、尺寸及滚动位必须保持 0px 偏移**（有意展开/收起或由内容自然增减的区块除外）。实现时从根因守住三条底线：
  1. **占位恒定**：不预期改变尺寸的状态切换不得改变盒尺寸或撑宽同行控件（如边框预留等宽、避免切换 `font-weight` 撑宽、加载态保持原宽、媒体锁尺寸/`aspect-ratio`）。同一槽位内就地互换的多个状态，由父槽位或共用尺寸约束统一控高；迭代重构其中任一态时，须同步核对其余状态及各断点，严禁单边拆离或改写尺寸。
  2. **插槽隔离**：动态显隐的提示、错误文案或辅助控件不得把周围/下方文档流顶跳（预留槽位、置末端或走独立浮层）。
  3. **滚动条稳定**：所有可能跨过滚动阈值的纵向容器（挂在真正产生滚动条的元素上）默认常驻 `scrollbar-gutter: stable`，开闭模态不得引起背景横纵向位移。

### 触发与选择类控件六态（必须按 1 → 6 顺序声明）

适用：按钮、导航项、选择器触发器、标签页、开关、单/复选框、滑块手柄、可点击卡片/列表项。

| 顺序 | 状态 | 选择器与实现要求 | 禁止事项 |
| :--- | :--- | :--- | :--- |
| 1 | 默认态 | 满足 `tokens.css` 最小安全点击热区尺寸档位 | 低于最小热区 |
| 2 | 悬停态 | `:not(:disabled, [aria-disabled="true"]):hover`（置于选中/按下态之前，避免冲掉常驻选中底色） | 未排除禁用态 |
| 3 | 选中 / 激活态 | 区分常驻选中底色与悬停底色；用 `--color-bg-strong` 时，按下须配对 `--color-bg-strong-pressed` + `--color-fg-on-strong`（复刻模式专属激活态见 [clone-parity.md](./clone-parity.md)） | 选中与悬停同色 |
| 4 | 按下态 | `:not(:disabled, [aria-disabled="true"]):active`，使用专用语义按压色（区分普通/主操作） | 用降透明（如 `opacity: 0.7`）敷衍 |
| 5 | 键盘焦点态 | `:focus-visible` + 语义焦点环（`outline` + `outline-offset`）正交叠加 | 无替代地写 `outline: none` |
| 6 | 禁用态 | 专用不透明禁用变量（前景/底色/边框）+ `opacity: 1; cursor: default;`；幽灵/图标按钮底色保持 `transparent`；`[aria-disabled="true"]` 须由 JS 拦截激活（见 [chrome-constraints.md](./chrome-constraints.md)） | 叠加半透明 `opacity` 导致透底与对比度失控 |

### 文本输入类控件五态与复合焦点环

适用：文本型 `<input>`、`<textarea>`。**严禁套用按钮按压底色。**

- **声明顺序**：`默认` → `悬停` → `聚焦 (:focus-visible)` → `校验错误 ([aria-invalid="true"])` → `只读 / 禁用 (:read-only / :disabled)`（禁用态 `<textarea>` 须声明 `resize: none`）。
- **复合输入容器**：由父容器 `:has(...)` 将焦点环提升至外框，内层裸输入框优先设 `outline-color: transparent`（兼顾 `forced-colors` 高对比度模式）；`:has(...)` 选择器必须精确限定主文本输入控件，排除 `checkbox`、`radio`、`file`、`range` 及内嵌浮层控件。

---

## 4. 动效执行与系统无障碍适配

### 动效设计与验收

- **动效应有明确的设计意图**。根据变化的语义、对象的连续性和用户的操作预期决定是否使用动效。动效应有助于传达操作反馈、解释状态变化或建立空间关系。避免因组件复用、样式继承或技术实现方式引入缺乏设计意图的动效。
- **验收完整的动态过程**。从操作触发到界面稳定，检查起始状态、中间过程和最终状态。确保全过程视觉连贯、层级清晰、信息可读、反馈符合预期，无意外闪烁、跳变、错位或视觉干扰。支持连续操作时，同时检查动效中断、反向与重复触发时的衔接表现。

### 过渡与原生顶层进退场

- **显式属性**：严禁 `transition: all`，必须列出具体过渡属性；对局部自定义属性做连续插值前，须在顶层用 `@property` 注册。
- **可过渡属性与常驻节点**：凡需连续过渡的显隐、尺寸或位移变化，**必须**作用于常驻 DOM 节点的可插值属性（或经 `@starting-style` + `transition-behavior: allow-discrete` 管理的离散显隐）；**严禁**以无过渡的 `display: none` 硬切或销毁重建节点替代过渡。
- **动效配置须真实生效**：凡在界面中暴露动效模式或开关选项，**必须**真实驱动对应视觉过渡执行，严禁仅保存状态值而无对应动效实现。
- **Top Layer 进退场**：`showModal()` 的 `<dialog>`、`::backdrop`、`[popover]` 直接使用 `@starting-style` + `transition-behavior: allow-discrete` + `overlay`。
- **折叠面板**：`<details>` 展开结合 `interpolate-size: allow-keywords` 与 `::details-content`（配合 `content-visibility` 的 `allow-discrete`）。
- **特性保护**：Chrome 已稳定支持的属性（如无前缀 `backdrop-filter`）直接写；仅对演进中或可选视觉增强（如以标准 `border-radius` 保底的 `corner-shape`）包裹 `@supports`。

### 背景防滚、退场防误点与无障碍退化

- **滚动锁定与防跳动**：所有可能动态跨越滚动阈值的纵向滚动容器（实际承担页面滚动的根容器、列表区、抽屉与弹窗内容区）必须在默认态**常驻 `scrollbar-gutter: stable`**，且必须声明在**真正产生滚动条的那个元素**上（避免挂错 `html` / `body` 导致开弹窗时背景横跳）；模态打开时仅锁定实际承担背景滚动的容器且不得改变其滚动位置，确保弹窗开闭瞬间背景横纵向均零位移；可滚动 `<dialog>` 自身设 `overscroll-behavior: contain`。
- **浮层与退场防误点**：非模态浮层优先 `[popover="auto"]`；收起或退场态节点（`[hidden]`、`:not([open])`、`:not(:popover-open)`）必须同步声明 `pointer-events: none`。
- **减弱动态效果**：位移与缩放进场规则必须包在 `@media (prefers-reduced-motion: no-preference)` 内；JS 等待动画结束前须检测该偏好并直接放行。
- **降低透明度**：必须实现 `@media (prefers-reduced-transparency: reduce)`，全局关闭浮层与弹窗遮罩的 `backdrop-filter` 并回退为不透明语义实色背景。
