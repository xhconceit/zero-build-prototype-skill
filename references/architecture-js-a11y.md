# 架构边界、HTML/A11y/键盘、Web Components 与 JS/存储严格规范

## 1. 明确禁区

全项目严禁出现以下任意项：

- 任何前端框架或轻量视图库（React、Vue、Svelte、Lit、Alpine 等）、任何 CSS 框架/预处理器/CSS-in-JS（Tailwind、Sass、Less、PostCSS 等）。
- `package.json`、`node_modules`、TypeScript、JSX、打包器、压缩器、转译器与 polyfill。
- 任何运行时第三方外网依赖（外部 CDN 脚本、样式表、图标库或远程 Web Fonts）。
- Shadow DOM（`attachShadow`）：避免阻断全局 Design Tokens、图标字体与排版规则的自然继承。
- HTML 内联事件处理器（`onclick="..."` 等）及 `eval()` / `new Function()`。
- 阻塞式浏览器原生弹窗（`window.alert()`、`window.confirm()`、`window.prompt()`）。
- `localStorage.clear()`：避免本地同源 `localhost:<port>` 下误删其他项目数据。
- 面向旧版浏览器或其他引擎的冗余降级分支与私有前缀补丁。

## 2. 推荐目录与模块边界

- `prototype/index.html`：唯一运行入口，浏览器直接加载源码
- `prototype/css/reset.css`：`@layer reset`——全局盒模型、`[hidden]`、减弱动态效果归零
- `prototype/css/palette.css`：`@layer tokens`——基础色阶表（唯一允许写原始色值）
- `prototype/css/tokens.css`：`@layer tokens`——业务唯一消费表（亮/暗语义色 + 尺寸/动效档位）
- `prototype/css/typography.css`：`@layer typography`——字阶、行高与阅读度量
- `prototype/css/ui.css`：`@layer components`——共享控件、六态/五态与弹窗样式
- `prototype/css/layout.css`：`@layer layout`——应用骨架、导航与页面级布局（可按需拆分）
- `prototype/js/main.js`：应用启动入口、组件注册与全局初始化
- `prototype/js/router.js`：Hash 路由切换、双层滚动与焦点管理
- `prototype/js/store.js`：本地存储读写容错封装、前缀重置与预览内存态
- `prototype/js/theme.js`：主题切换、`theme-color` 同步与过渡动效
- `prototype/js/dialog.js`：原生 `<dialog>` 模态开闭、焦点归还与受控确认/输入弹窗
- `prototype/js/components/<prefix>-*.js`：按视图或独立业务域拆分的 Light DOM 组件
- `prototype/assets/icons/`：本地化图标样式、SVG / 字体与 `favicon.svg`
- `prototype/assets/media/`：本地示例图片与静态演示资源（按需）

模块纪律：

- **源码直出**：所有文件按浏览器原生加载粒度组织，不设编译合并层。
- **单一职责**：每个业务组件仅维护所属功能域的 DOM 与交互，严禁退化为数千行的全局单文件脚本。
- **单向依赖**：底层公共模块（`store`、`theme`、`dialog`、`router`）严禁反向依赖具体业务组件（`components/*`）。
- **克制抽象**：公共模块保持最小必要集合，严禁自研框架、状态机或模板引擎。

## 3. HTML、可访问性（A11y）与键盘交互契约

- **原生原语与显隐驱动**：可交互控件必须采用语义化原生 HTML 原语（严禁无语义 `<div>` / `<span>` 模拟按钮或弹窗）；非表单提交用途 `<button>`（含 JS 动态创建）必须显式声明 `type="button"`；视图、面板与提示显隐必须使用原生 `hidden`、`<dialog>` 或 `[popover]`，严禁 `style.display`。
- **行内样式边界**：HTML 与 JS 严禁编写静态视觉 `style="..."` 或命令式 `el.style.<prop>` / `el.style.cssText` 切换状态（统一经 `hidden`、`disabled`、`aria-*`、`data-*` 由 CSS 驱动）；仅滑块比例、浮层实测坐标、拖拽尺寸、实测滚动高度等运行时连续动态量允许经 `el.style.setProperty('--_<name>', value)` 传入局部 CSS 变量。
- **主题色与 SVG**：`<meta name="theme-color">` 严禁写死色值，必须由脚本读取 `tokens.css` 不透明表面语义色同步；随主题变色的 `<svg>` 必须采用内联 `currentColor` / 语义颜色变量或 CSS `mask-image`，尺寸必须由 CSS 图标档位 Token 控制（SVG `viewBox` / `d` 几何属性、`<canvas>` 物理缓冲区 `width` / `height` 属性与内置 `prefers-color-scheme` 的独立 `favicon.svg` 除外）。
- **语义命名与实时区**：必须提供直达 `<main id="main-content" tabindex="-1">` 的 Skip Link；表单控件必须绑定 `<label for>` 或 `aria-label`，纯图标按钮必须声明 `aria-label`，装饰图标必须添加 `aria-hidden="true"`，`<dialog>` 与分组面板必须以 `aria-labelledby` 或 `aria-label` 关联标题；必须实时同步 `aria-expanded` / `aria-pressed` / `aria-selected` / `aria-current` / `aria-busy`，错误校验必须绑定 `aria-invalid="true"` + `aria-describedby`；消息流、状态提示与错误反馈必须分别声明 `role="log" | "status" | "alert"`（`log` / `status` 配合 `aria-live="polite"`）。
- **键盘交互完整契约**：全部核心流程必须 100% 纯键盘可达——`Tab` / `Shift + Tab` 焦点顺序符合视觉阅读流，`Enter` / `Space` 可激活按钮与开关，`Esc` 可关闭全部弹窗与非模态浮层，复合标签页与下拉菜单必须支持方向键导航及合理焦点闭环；输入框 `Enter` 提交必须执行 IME 防误触（详见 [chrome-constraints.md](./chrome-constraints.md)）。

## 4. Light DOM Web Components

- **命名与幂等注册**：同一项目统一短横线前缀 `<prefix>-*`（至少含一个连字符），调用 `customElements.define()` 前必须以 `customElements.get()` 做幂等守卫。
- **零盒模型宿主**：组件类继承 `HTMLElement`，严禁调用 `attachShadow()`，宿主必须仅声明 `display: contents` 且严禁挂载任何盒模型、视觉、语义或布局盒属性（见 [chrome-constraints.md](./chrome-constraints.md)）；自定义元素必须包裹完整语义子树，严禁插入 CSS `A > B` 或 `A + B` 依赖的两个节点之间。
- **生命周期与副作用清理**：内部静态 DOM 查询/构建与子树委托事件在 `connectedCallback()` 中必须以一次性守卫（如 `this.#initialized`）保护；挂载在 `window` / `document` 上的全局监听（每次挂载必须新建 `AbortController` 传入 `{ signal }`）、各类 `Observer` 及定时器严禁被一次性守卫跳过，必须在每次 `connectedCallback()` 建立并在 `disconnectedCallback()` 彻底销毁。
- **解析时序与通信**：应用入口必须使用 `<script type="module">`（天然 `defer`）保证静态 HTML 子树解析完毕后再升级；跨组件通信必须使用原生 `CustomEvent`（携带结构化 `detail` 载荷）与轻量共享 `store` 模块。

## 5. JavaScript、弹窗、路由、安全与本地存储

- **模块与视觉参数读取**：所有 ES Modules 导入必须书写完整相对路径与 `.js` 后缀。JS 严禁硬编码任何视觉常量：全局 `tokens.css` 变量经 `getComputedStyle(document.documentElement)` 单向读取，单组件私有变量 `--_<name>` 经声明它的真实元素 `getComputedStyle(el)` 读取（取值必须仍基于或推导自 `tokens.css` 档位）；需要已求值像素/RGB（含 `calc()` / `color-mix()` 结果）时必须读取真实元素的标准 CSS 属性。Canvas 2D 必须按 `window.devicePixelRatio` 校准物理像素缓冲区，并在 `ResizeObserver` 与明暗主题切换时重绘。
- **安全 DOM 与动态 URL 白名单**：渲染用户输入、本地文件内容或 `localStorage` 恢复数据时，必须使用 `textContent`、`createElement()` / `replaceChildren()` 或克隆 `<template>`，严禁将动态字符串拼接进 `innerHTML` / `outerHTML` / `insertAdjacentHTML`。动态写入 `href` / `src` 必须校验协议白名单（仅允许页内 `#hash`、同源相对路径或受控 `blob:`，严禁 `javascript:`、`data:text/html` 与外网 `http(s)://`；本地预览必须统一经 `URL.createObjectURL()` 生成受控 `blob:`）。
- **原生 `<dialog>` 与 Popover**：阻断背景交互的模态弹窗必须使用 `<dialog>` + `showModal()`，集中封装开关与触发源焦点归还；程序化请求关闭且允许 `cancel` 拦截时必须优先调用 `dialog.requestClose()`；轻关闭必须唯一采用原生 `closedby` 属性（普通模态 `any`、高危确认/表单 `closerequest`、强阻断 `none`）；删除/清空等破坏性确认弹窗打开时初始焦点必须落在安全的“取消/关闭”按钮。非模态菜单与轻量浮层优先采用原生 `popover="auto"`。
- **Hash 路由、双层滚动与焦点纪律**：单页多视图优先采用 URL Hash（配合 `hashchange`），遇空或未知 Hash 必须平滑回退至默认主视图且严禁白屏；必须隔离 Skip Link（`#main-content`）等页内锚点（路由加前缀如 `#/view` 或拦截 Skip Link 点击直焦）。切页时必须同步更新视图内部真实语义根容器的 `hidden`、导航项 `aria-current="page"`、`document.title`，以及 `window` 与视图内部主滚动容器的双层 `scrollTop`（恢复历史滚动位置必须置于移除 `hidden` 后的 `requestAnimationFrame` 内）。仅在用户主动切页或 `hashchange` 时将焦点移至目标视图主标题（`tabindex="-1"` + `focus({ preventScroll: true })`），首屏初次加载严禁强抢焦点。
- **资源释放、草稿保护与宿主嵌入预览**：`<a download>` 触发后必须经 `setTimeout` 异步延迟调用 `URL.revokeObjectURL()`（严禁同步释放），预览用 Object URL 在卸载或替换时必须及时释放。存在未提交用户输入草稿时按需绑定 `beforeunload` 提醒。支持宿主 `<iframe>` 嵌入预览时必须通过只读 URL 查询参数初始化并自动退化为纯内存状态，接收 `message` 必须同时校验 `event.source === window.parent`、`event.origin`（同源或显式白名单，严禁包含 `"*"` 或 `"null"`）与消息载荷白名单。
- **本地存储容错**：轻量结构化状态存 `localStorage`（纯会话级用 `sessionStorage`，大体积二进制确需离线持久化时用 IndexedDB）。键名必须采用 `<project>-<domain>-v<n>` 格式，严禁 `localStorage.clear()`，必须提供仅按 `<project>-*` 前缀精确清理的“重置演示数据”入口。所有 `getItem` 与 `JSON.parse` 必须包裹 `try / catch` 并校验数据结构、字段类型、枚举与跨对象引用（脏数据自动过滤或回退内置种子数据）；刷新初始化恢复时必须将未完成的异步模拟中间态收敛为 `stopped` / `failed` 终态；`setItem` 必须捕获异常（配额耗尽/无痕受限）并保留内存态给出非阻塞提示与重试入口；滚动与草稿等高频写入必须防抖，兜底落盘必须监听 `pagehide` / `visibilitychange`（严禁已废弃的 `unload`）；严禁将大体积二进制或高分辨率 Base64 写入 `localStorage`。

## 6. 静态资源与源码清洁

- 全部图标（SVG 或锁定版本的本地图标字体）、字体与示例媒体必须完整落盘于 `assets/` 下按相对路径加载，本地图标 `@font-face` 中严禁残留外网 CDN 备用引用。
- `index.html` 必须显式声明指向本地资源的 `<link rel="icon">`，严禁触发 `/favicon.ico` `404`。
- 本地图标字体推荐声明 `font-display: block` 避免冷启动字符闪烁，图标容器必须锁定等值 `width`、`height`、`font-size` 与 `line-height: 1; flex-shrink: 0`。
- 默认必须采用跨平台系统无衬线与等宽字体栈（特殊字体必须本地化并配齐系统回退栈）；严禁遗留调试用 `console.log`、临时注释块、死代码或无人消费的孤儿视觉变量。
