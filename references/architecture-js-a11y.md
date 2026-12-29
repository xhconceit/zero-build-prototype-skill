# 架构、语义与交互

## 原型目录与依赖

以下路径相对原型目录。禁止在原型中引入前端框架或视图库、CSS 框架或预处理器、CSS-in-JS、`package.json`、`node_modules`、npm、TypeScript、JSX、打包、压缩、转译、polyfill 和旧浏览器兼容分支。

| 路径 | 职责 |
| --- | --- |
| `index.html` | 唯一运行入口，以 `<script type="module">` 在静态 HTML 解析后升级组件 |
| `css/reset.css` | 盒模型、隐藏与减弱动态效果 |
| `css/palette.css`、`css/tokens.css` | [基础色阶与语义变量](./design-tokens.md) |
| `css/typography.css`、`css/ui.css`、`css/layout.css` | 排版、共享控件与页面布局，按 [CSS 分层规范](./css-layout-states.md)组织 |
| `js/main.js` | 启动、组件注册、全局初始化 |
| `js/store.js` | 业务数据、持久化与演示重置 |
| `js/router.js`、`js/theme.js`、`js/dialog.js` | 路由、主题和弹窗 |
| `js/components/<prefix>-*.js` | 按视图或业务域拆分的 Light DOM 组件 |
| `assets/icons/`、`assets/media/` | 本地图标、字体、favicon 与示例媒体 |

ES Modules 导入使用完整相对路径和 `.js` 后缀。公共模块不得反向依赖组件。保持模块职责单一，避免全局大文件，不自建框架、状态机或模板引擎。

## HTML 与无障碍

- **原生控件**　不得用无语义 `<div>` 或 `<span>` 模拟按钮或弹窗。静态和动态按钮都显式声明 `type`，提交用 `submit`，普通操作用 `button`。通用显隐用 `hidden`，弹窗、浮层和折叠区使用 `<dialog>`、`[popover]` 和 `<details>` 的原生状态。
- **样式边界**　用属性驱动 CSS，禁止行内 `style`、`el.style.<prop>` 赋值和 `cssText`。仅滑块比例、浮层坐标、拖拽尺寸、实测滚动高度等连续动态量可用 `el.style.setProperty('--_<name>', value)`。
- **名称**　提供直达 `<main id="main-content" tabindex="-1">` 的跳过链接。表单控件关联 `<label for>` 或 `aria-label`，装饰图标用 `aria-hidden="true"`，弹窗和分组面板用 `aria-labelledby` 或 `aria-label` 命名。
- **状态与播报**　交互时同步相应的原生与 ARIA 属性。消息流、状态和错误分别用 `role="log"`、`role="status"`、`role="alert"`，前两者配 `aria-live="polite"`。字段错误关联 `aria-invalid` 和 `aria-describedby`。
- **键盘**　`Tab` / `Shift + Tab` 遵循阅读顺序，`Enter` / `Space` 激活按钮与开关。复合标签页和菜单支持方向键及合理焦点循环。图标按钮、校验、禁用拦截和中文输入法见 [Chrome 表单与键盘约束](./chrome-constraints.md#表单与键盘)。

## Light DOM Web Components

- 继承 `HTMLElement`，统一用含连字符的 `<prefix>-*` 名称。调用 `customElements.define()` 前用 `customElements.get()` 防止重复注册。禁止 `attachShadow()`。
- 宿主只声明 `display: contents`。内部包裹完整语义子树，布局、测量和焦点遵守[宿主与浮层约束](./chrome-constraints.md#宿主与浮层)。不要把宿主插在依赖 `A > B` 或 `A + B` 的节点之间。
- 首次 `connectedCallback()` 用一次性守卫完成静态 DOM 构建、查询与子树事件委托。每次挂载都新建 `AbortController`，以 `{ signal }` 注册全局监听并建立 Observer 和定时器，在 `disconnectedCallback()` 中彻底清理。
- 跨组件使用带结构化 `detail` 的 `CustomEvent` 和共享 `store`。用属性、局部变量或内容槽位更新界面。禁止对含活跃过渡、输入焦点或已打开浮层的祖先节点整树 `replaceChildren()`。

## 渲染与安全

- **动态内容**　使用 `textContent`、`createElement()`、局部 `replaceChildren()` 或克隆 `<template>`。禁止写入 `innerHTML`、`outerHTML`，禁止 `insertAdjacentHTML()`、内联 `on*`、`eval()`、`new Function()` 及阻塞式 `alert()`、`confirm()`、`prompt()`。
- **动态 URL**　`href` 和 `src` 仅允许有效页内锚点、同源相对路径或受控 `blob:`。本地预览用 `URL.createObjectURL()`，替换或卸载时释放。下载触发后用 `setTimeout` 延迟调用 `URL.revokeObjectURL()`。
- **绘制**　按[变量读取规则](./design-tokens.md#变量读取)取得视觉参数。Canvas 2D 按 `devicePixelRatio` 校准物理缓冲区，在 `ResizeObserver` 回调和切换主题时重绘。
- **嵌入预览**　支持 `<iframe>` 时通过只读 URL 参数初始化并使用纯内存态。接收 `message` 必须检查 `event.source === window.parent`、同源或白名单 `event.origin` 和载荷白名单，拒绝 `"*"` 与 `"null"` 来源。

## 弹窗与浮层

- 模态用 `<dialog>` 和 `showModal()`，集中处理开闭及触发源焦点归还。普通模态用 `closedby="any"`，表单或高危确认用 `closerequest`，强阻断用 `none`。破坏性确认初始焦点落在“取消”或“关闭”。
- 非模态菜单与轻浮层优先用 `popover="auto"`。遮罩和定位见[宿主与浮层约束](./chrome-constraints.md#宿主与浮层)。
- `Esc` 仅请求关闭允许轻关闭的最上层弹窗或浮层，尊重 `cancel` 拦截。程序化请求关闭且允许拦截时用 `dialog.requestClose()`。强阻断弹窗提供明确的完成或退出操作。

## Hash 路由与滚动

- 单页多视图用 URL Hash 和 `hashchange`。空或未知路由回退默认视图。用 `#/view` 前缀或单独处理跳过链接，避免把 `#main-content` 当作路由。
- 同步视图内语义根的 `hidden`、导航的 `aria-current="page"` 与 `document.title`。移除 `hidden` 后在 `requestAnimationFrame` 中恢复窗口和视图滚动容器两层位置。
- 首屏不抢焦点。用户主动切页或路由变化时聚焦目标主标题，使用 `tabindex="-1"` 和 `focus({ preventScroll: true })`。

## 本地存储与恢复

- **分层**　轻量结构化状态存 `localStorage`，会话状态存 `sessionStorage`，需持久化的大体积二进制用 IndexedDB，禁止将大文件或高分辨率 Base64 写入 `localStorage`。
- **重置**　键名为 `<project>-<domain>-v<n>`。重置只清理本项目 `<project>-*` 前缀的键，禁止 `localStorage.clear()`。演示面板启用时在面板内提供重置入口。
- **读取**　用 `try / catch` 保护 `getItem` 和 `JSON.parse`，校验结构、类型、枚举和跨对象引用。过滤脏数据，无法恢复时回到约定初始态。刷新后把未完成的异步或流式任务收敛到已中断、失败或待重试等安全状态。
- **写入**　用 `try / catch` 捕获配额或访问异常，保留内存态并提供非阻塞提示和重试入口。滚动与草稿写入防抖，监听 `pagehide` 和 `visibilitychange` 兜底保存。有未提交草稿时按需监听 `beforeunload`，禁止使用 `unload`。

## 静态资源与源码清理

- 所有资源落盘，使用相对路径，禁止 CDN 和远程字体。默认用系统无衬线和等宽字体栈，特殊字体本地化并提供系统回退。`index.html` 声明本地 `<link rel="icon">`，图标字体推荐 `font-display: block`。
- 随主题变化的 SVG 用 `currentColor`、语义色或 CSS `mask-image`。尺寸取图标变量，SVG 的 `viewBox`、`d`，Canvas 缓冲区宽高及自带 `prefers-color-scheme` 的独立 `favicon.svg` 除外。
- 交付前移除 `console.log`、临时注释块和死代码。
