# Chrome 标准实现强制约束

以下 12 条均为面向桌面端最新稳定版 Chrome 与现代 Web 标准的**强制执行约束**（零例外），违反任意一条均视为合规缺陷：

1. **`@property` 顶层注册与字面量约束**：自定义属性注册规则 `@property` 必须声明在样式表顶层（严禁嵌套进 `@layer` 块内，否则解析失效）；其 `initial-value` 语法不支持 `var()`，必须使用计算独立的零值字面量（如 `0px`、`0`、`transparent`）。
2. **`@media` 断点严禁 `var()`**：CSS 规范不支持在 `@media` 条件中使用 `var()` 自定义属性（会导致整条查询静默失效），所有媒体查询必须直接使用 `tokens.css` 头部契约表登记的固定像素数值。
3. **表单自定义校验必须 `novalidate`**：带有 `required`、`minlength` 等原生约束属性的 `<form>` 若以 Design Tokens 内联错误提示替代浏览器默认气泡，必须在 `<form>` 上显式声明 `novalidate`，并在提交时调用原生 Constraint Validation API（`checkValidity()` / `validity`）同步错误文案、`aria-invalid="true"` 与 `aria-describedby`。
4. **`[aria-disabled="true"]` 必须主动拦截**：与原生 `:disabled` 不同，`[aria-disabled="true"]` 仍可被 Tab 聚焦且浏览器不会自动阻止点击或键盘回车触发，JS 事件处理器必须显式检测并拦截其激活行为。
5. **纯图标按钮 `title` 防重复朗读**：纯图标按钮必须声明 `aria-label`；`title` 属性仅在确需浏览器原生悬停提示且无自定义提示浮层时按需设置，严禁无差别重复挂载造成屏幕阅读器双重朗读。
6. **中文 IME 五重联合防误触**：支持 `Enter` 提交的输入框（多行放行 `Shift + Enter` 换行）必须复用统一公共辅助函数，联合校验 `compositionstart` / `compositionend` 组词状态、`!e.isComposing`、`e.key !== 'Process'`、`e.keyCode !== 229` 及 `compositionend` 后 `80ms–100ms` 冷却窗口（后两项用于防御特定系统输入法时序差）。
7. **复合输入内层焦点框高对比度兼容**：隐藏已由父容器外框 `:has(...)` 接管的内层裸输入控件焦点框时，必须优先使用 `outline-color: transparent` 而非 `outline: none`，确保系统 `forced-colors` 高对比度模式下焦点轮廓依然可见。
8. **`display: contents` 宿主零布局盒禁令**：自定义元素宿主无布局盒，严禁在其自身声明 `container-type`、`position`、`overflow`、`popover`，严禁对其自身读写 `scrollTop` 或调用 `focus()`、`scrollIntoView()`、`getBoundingClientRect()`、`ResizeObserver.observe()`；上述全部能力必须下沉至组件内部真实语义根容器。
9. **`<dialog closedby="any">` 禁叠加手写遮罩监听**：Chrome 134+ 原生 `closedby="any"` 已内置起止指针一致性校验（输入框拖选文字滑出弹窗外松手不会误关）；严禁在已启用 `closedby="any"` 的 `<dialog>` 上叠加手写遮罩点击关闭监听，防止重复关闭或绕过可取消的 `cancel` 事件。
10. **首屏防闪屏脚本严禁提前读样式变量**：位于 `<head>` 所有样式表之前的同步内联 classic `<script>` 中，严禁提前调用 `getComputedStyle` 读取 CSS 变量；`<meta name="theme-color">` 同步必须推迟至 `tokens.css` 解析完成后的模块逻辑及每次主题切换时执行。
11. **减弱动态效果必须守卫 JS 动画等待**：在 `transition: none` 下 `transitionend` 与 `animationend` 永不触发；任何等待 `getAnimations()`、`document.startViewTransition` 或 `transitionend` / `animationend` 推进业务状态的逻辑，必须先检测 `prefers-reduced-motion: reduce` 并直接放行，严禁造成交互死锁。
12. **`scrollbar-gutter: stable` 必须常驻声明**：`scrollbar-gutter: stable` 必须常驻声明在主滚动容器默认态上，严禁仅在模态弹窗打开时动态切换（否则仍会触发横向布局位移）。
