# Chrome 标准实现 13 条强制约束

面向桌面端最新稳定版 Chrome 与现代 Web 标准，以下 13 条均为**零例外强制约束**，违反任意一条即视为合规缺陷：

| # | 约束主题 | 强制要求与避坑要点 |
| :--- | :--- | :--- |
| 1 | **`@property` 顶层注册** | 必须写在样式表顶层（严禁嵌套进 `@layer`，否则解析失效）；`initial-value` 语法不支持 `var()`，必须用计算独立的零值字面量（如 `0px`、`0`、`transparent`）。 |
| 2 | **`@media` 禁 `var()`** | CSS 规范不支持在 `@media` 条件中使用 `var()`（会导致整条查询静默失效）；必须直接使用 `tokens.css` 头部契约表登记的固定像素值。 |
| 3 | **自定义表单校验 `novalidate`** | 带 `required` / `minlength` 等原生约束的 `<form>` 若用 Design Tokens 内联提示替代浏览器默认气泡，必须在 `<form>` 上声明 `novalidate`，并在提交时调用 Constraint Validation API（`checkValidity()` / `validity`）同步错误文案、`aria-invalid="true"` 与 `aria-describedby`。 |
| 4 | **`[aria-disabled="true"]` 主动拦截** | 与原生 `:disabled` 不同，`[aria-disabled="true"]` 仍可 Tab 聚焦且浏览器不会阻止点击/回车触发；JS 事件处理器必须显式检测并拦截其激活行为。 |
| 5 | **纯图标按钮防重复朗读** | 纯图标按钮必须声明 `aria-label`；`title` 仅在确需原生悬停提示且无自定义浮层时按需设置，严禁无差别重复挂载导致屏幕阅读器双重朗读。 |
| 6 | **中文 IME 五重联合防误触** | 支持 `Enter` 提交的输入框（多行放行 `Shift + Enter` 换行）必须复用统一公共辅助函数，联合校验：① `compositionstart` / `compositionend` 组词态、② `!e.isComposing`、③ `e.key !== 'Process'`、④ `e.keyCode !== 229`、⑤ `compositionend` 后 `80ms–100ms` 冷却窗口（防特定输入法时序差）。 |
| 7 | **复合输入内层焦点框高对比度兼容** | 隐藏已被父容器 `:has(...)` 接管的内层裸输入框焦点框时，优先用 `outline-color: transparent` 而非 `outline: none`，确保 `forced-colors` 高对比度模式下焦点轮廓依然可见。 |
| 8 | **`display: contents` 宿主零布局盒禁令** | 自定义元素宿主无布局盒，严禁在其自身声明 `container-type`、`position`、`overflow`、`popover`，严禁对其自身读写 `scrollTop` 或调用 `focus()`、`scrollIntoView()`、`getBoundingClientRect()`、`ResizeObserver.observe()`；全部下沉至内部真实语义根容器。 |
| 9 | **`<dialog closedby="any">` 禁叠加遮罩监听** | Chrome 134+ 原生 `closedby="any"` 已内置起止指针一致性校验（拖选文字滑出弹窗外松手不会误关）；严禁再叠加手写遮罩点击关闭监听，防止重复关闭或绕过可取消的 `cancel` 事件。 |
| 10 | **首屏防闪屏脚本禁提前读变量** | 位于 `<head>` 所有样式表之前的同步内联 classic `<script>` 中，严禁提前调用 `getComputedStyle` 读 CSS 变量；`<meta name="theme-color">` 同步须推迟至 `tokens.css` 解析完成后的模块逻辑及每次主题切换时执行。 |
| 11 | **减弱动态效果守卫 JS 动画等待** | 在 `transition: none` 下 `transitionend` / `animationend` 永不触发；任何等待 `getAnimations()`、`document.startViewTransition` 或 `transitionend` / `animationend` 推进状态的逻辑，必须先检测 `prefers-reduced-motion: reduce` 并直接放行，严禁造成交互死锁。 |
| 12 | **`scrollbar-gutter: stable` 常驻且挂对容器** | 必须常驻声明在**真正产生纵向滚动条的容器**默认态上（含实际滚动根容器、动态列表、抽屉与弹窗内容区），严禁挂错 `html` / `body` 或仅在模态打开时动态切换，确保开弹窗锁滚动及列表增删时背景横纵向均零位移。 |
| 13 | **`[popover]` 显式锚定触发源与边界约束** | 原生 `[popover]` 位于 Top Layer，默认按整个浏览器视口定位而非父容器。凡由按钮触发的下拉菜单、目录、筛选或悬浮面板，必须显式声明 `inset: auto; margin: 0` 并优先使用 Chrome 原生 **CSS Anchor Positioning**（`anchor-name` + `position-anchor` + `position-area` + `position-try-fallbacks: flip-block, flip-inline`）或实测触发源坐标锚定在触发器旁，确保贴合触发源且不溢出当前视口或设备框边界。 |
