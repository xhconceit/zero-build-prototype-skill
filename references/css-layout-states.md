# CSS 分层、布局、状态与动效

## 级联与样式边界

在 `index.html` 的 `<head>` 内、所有样式表之前用内联 `<style>` 预声明层序。

```css
@layer reset, tokens, typography, icons, components, layout;
```

- 本地图标、选择器和条件规则都归入相应层。只允许本地 `@import` 并显式指定 `layer(...)`。插值自定义属性时按[注册约束](./chrome-constraints.md#css-与主题)在层外声明 `@property`。
- `components` 负责共享控件的外观、内边距、固有尺寸及内部定位所需的 `position: relative`。`layout` 负责页面骨架、外边距、容器占位、`fixed` / `sticky`、网格位置、排序、对齐和视图专属布局，不重复定义控件外观。
- 跨层优先靠层序。基础样式优先 `:where()`，合并选择器优先 `:is()`，原生嵌套最多三层。禁止用多层父级、重复类名或 `#id` 抢权重。

`!important` 仅允许在 `reset` 层用于以下两类声明。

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

## 流体布局

- 全局 `box-sizing: border-box`。Flex/Grid 可伸缩列设 `min-width: 0`，独立纵向滚动容器设 `min-height: 0`。允许换行的连续长字符串可用 `overflow-wrap: anywhere` 防止撑破容器。
- 全高外壳用 `100dvh`，常规流全宽用 `100%`，禁止 `100vh` 和 `100vw`。间距用 Flex/Grid 的 `gap`，优先逻辑属性，禁止用浮动或单侧外边距凑间距。
- 组件优先弹性网格或 `@container`，视口用[登记的断点](./chrome-constraints.md#css-与主题)和互补区间（`width < bp` 与 `width >= bp`）。
- 内部滚动容器用 `overscroll-behavior: contain`、`scrollbar-width: thin` 和 `scrollbar-color`，不混用 `::-webkit-scrollbar`。多行输入用 `field-sizing: content`。
- 在 `typography.css` 统一绑定字阶、行高与字重，组件不散写。选区背景、光标色和链接下划线偏移分别取对应颜色或尺寸变量。

### 对齐与断行

| 对象 | 要求 |
| --- | --- |
| 区块与卡片 | 同层内容共享对齐基准。按[间距与分组](./visual-design.md#视觉与排版)控制留白，不压缩点击热区、不遮挡焦点轮廓。并列区块按内容关系对齐，避免为强求等高而裁切内容。 |
| 图标与控件 | 同行同规格控件等高且中线齐平。图标容器等宽高、`line-height: 1`、`flex-shrink: 0`，图标字体字号同边长。图标光学居中，居中与同行等高偏差均不超过 `1px`。 |
| 文本与附属元素 | 保持语义上不可分的内容成组，避免孤字、标点错位或图标脱离关联文案。空间不足时优先调整布局。省略后仍须能区分对象、判断操作后果并查看完整内容。 |
| 选择与拖拽 | 防止连点或拖拽误选文字。单选框、复选框与标签共享点击热区，多行时对齐首行文字中线。 |
| 媒体与固定栏 | 媒体按原比例适配，裁剪时保留关键内容。固定栏与滚动内容之间有清晰分隔，滚动时不透字。 |

### 布局稳定性

全局与局部状态切换时，非目标元素和背景的位置、尺寸、滚动位置均须保持 **0px 非预期偏移**。有意展开、收起和内容自然增减的区块除外。

- **占位恒定**　同位切换时按实际内容、行高、内边距与边框确定共用占位，或隔离辅助区域使其显隐不影响文档流。不得靠估算最小高度或裁切内容消除跳动。媒体预留尺寸或比例。修改任一状态后复核其余状态与断点。
- **滚动稳定**　遵守[滚动条约束](./chrome-constraints.md#css-与主题)。打开模态时只锁定实际承担背景滚动的容器，保持滚动位置。

## 控件状态

直接绑定原生伪类、`[open]`、`[hidden]` 和 `aria-pressed`、`aria-selected`、`aria-expanded`、`aria-current`、`aria-invalid`、`aria-disabled`、`aria-busy` 等属性。禁用 `.active`、`.is-open` 等重复状态类。修改背景时同步核对前景色。

### 触发与选择类六态

按钮、导航项、选择器触发器、标签页、开关、单复选框、滑块手柄、可点击卡片和列表项按下列顺序声明。

1. **默认**　满足最小安全点击热区。
2. **悬停**　用 `:not(:disabled, [aria-disabled="true"]):hover`，避免覆盖常驻选中态。
3. **选中或激活**　与悬停色可辨。使用 `--color-bg-strong` 时配 `--color-fg-on-strong` 和按压色 `--color-bg-strong-pressed`。
4. **按下**　用 `:not(:disabled, [aria-disabled="true"]):active`，区分普通与主操作的专用按压色，不以降透明度代替。
5. **键盘焦点**　`:focus-visible` 叠加独立的 `outline` 和 `outline-offset`，禁止无替代地移除轮廓。
6. **禁用**　专用不透明前景、底色和边框，`opacity: 1; cursor: default`，幽灵和图标按钮保持透明底。同步执行[禁用拦截](./chrome-constraints.md#表单与键盘)。

### 文本输入五态

文本型 `<input>` 和 `<textarea>` 按默认、悬停、聚焦（`:focus-visible`）、校验错误（`[aria-invalid="true"]`）、只读或禁用（`:read-only` / `:disabled`）的顺序声明。不套用按钮按压色。禁用的 `<textarea>` 使用 `resize: none`。

复合输入由父容器通过 `:has(...)` 接管[焦点环](./chrome-constraints.md#表单与键盘)。只匹配主文本输入，排除 checkbox、radio、file、range 和内嵌浮层控件。

## 动效设计与验收

- **意图与全过程**　只为操作反馈、状态变化或空间关系添加动效。检查从触发、中间过程到稳定的完整表现，确保过渡真实播放、层级连贯、内容可读，无闪烁、跳变或错位。连续操作还要检查中断、反向和重复触发。界面中的动效设置必须实际生效。
- **过渡**　显式列出属性，禁用 `transition: all`。与开闭无关的定位、尺寸和内边距写在基础样式中，退场结束前保持生效。在常驻节点上插值，离散显隐用 `@starting-style` 和 `transition-behavior: allow-discrete`。不得销毁重建或用 `display: none` 硬切代替过渡。
- **顶层与折叠**　`showModal()` 的 `<dialog>`、`::backdrop` 和 `[popover]` 进退场配合 `overlay` 与离散显隐。收起或退场时为 `[hidden]`、`dialog:not([open])`、`[popover]:not(:popover-open)` 设置 `pointer-events: none`。折叠区用 `<details>`、`interpolate-size: allow-keywords`、`::details-content` 及 `content-visibility` 离散过渡。
- **系统偏好**　位移和缩放进场仅在 `prefers-reduced-motion: no-preference` 下启用，减弱动态时遵循 [JS 等待规则](./chrome-constraints.md#css-与主题)。`prefers-reduced-transparency: reduce` 时移除浮层和弹窗遮罩的 `backdrop-filter`，使用不透明语义色。
- **特性保护**　直接用 Chrome 稳定支持的标准属性。只有可选增强才用 `@supports`，如 `corner-shape` 以 `border-radius` 保底。
