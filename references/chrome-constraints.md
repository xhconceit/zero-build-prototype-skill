# Chrome 实现约束

下列规则适用于使用了相应功能的原型。

## CSS 与主题

- **自定义属性注册**　本规范统一将 `@property` 放在样式表顶层。用计算独立的零值字面量初始化，如 `0px`、`0` 或 `transparent`，禁止用 `var()`。
- **媒体查询**　`@media` 条件不得使用 `var()`。宽度断点直接写 `tokens.css` 断点表登记的整数像素值。
- **主题读取时序**　首屏同步脚本不得提前调用 `getComputedStyle`。所有主题均在 `tokens.css` 解析完成后由模块读取不透明表面语义色并同步 `<meta name="theme-color">`，切换主题时再次同步，禁止硬编码。
- **稳定滚动条**　在真正承担滚动且可能跨过滚动阈值的纵向容器上常驻 `scrollbar-gutter: stable`，包括页面根滚动容器、列表、抽屉和弹窗内容区。禁止仅在打开弹窗时添加。
- **减弱动态效果**　若 `prefers-reduced-motion: reduce`，JS 直接执行最终状态，跳过 `getAnimations()`、`document.startViewTransition` 和对 `transitionend`、`animationend` 的等待，避免流程卡住。

## 表单与键盘

- **自定义校验**　使用内联错误替代原生校验气泡时，为带原生约束的表单声明 `novalidate`。提交时调用 `checkValidity()` 或读取 `validity`，同步错误文案、`aria-invalid` 和 `aria-describedby`。
- **禁用拦截**　`aria-disabled="true"` 不会自动拦截操作，JS 必须阻止鼠标和键盘激活。
- **图标按钮**　声明 `aria-label`。仅在确需原生悬停提示且没有自定义浮层时设置 `title`，避免重复朗读。
- **中文输入法**　所有支持 `Enter` 提交的输入共用同一守卫。跟踪 `compositionstart` / `compositionend`，仅在非组词态、`!e.isComposing`、`e.key !== 'Process'`、`e.keyCode !== 229` 且组词结束后已过 `80–100ms` 时提交。多行输入保留 `Shift + Enter` 换行。
- **复合焦点环**　父容器接管焦点环时，内层输入优先用 `outline-color: transparent`，保留 `forced-colors` 下的焦点轮廓。

## 宿主与浮层

- **无布局盒宿主**　`display: contents` 宿主不承载 `container-type`、`position`、`overflow` 或 `popover`。在内部真实语义容器上读写 `scrollTop`，调用 `focus()`、`scrollIntoView()`、`getBoundingClientRect()` 或 `ResizeObserver.observe()`。
- **模态轻关闭**　`closedby="any"` 由浏览器处理遮罩上的指针起止位置，禁止叠加手写遮罩点击监听或绕过 `cancel`。
- **浮层锚定**　按钮触发的 `[popover]` 显式声明 `inset: auto; margin: 0`。优先用 `anchor-name`、`position-anchor`、`position-area` 和 `position-try-fallbacks: flip-block, flip-inline`，也可实测触发源坐标。展开后贴合触发源且不超出浏览器或设备框视口。
