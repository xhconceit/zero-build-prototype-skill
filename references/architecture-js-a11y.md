# 架构边界、HTML / A11y / 键盘、Light DOM 与 JS / 存储规范

## 1. 明确禁区

全项目严禁出现以下任意项：

- **框架与预处理器**：React / Vue / Svelte / Lit / Alpine 等任何前端框架或视图库；Tailwind / Sass / Less / PostCSS 等任何 CSS 框架、预处理器或 CSS-in-JS。
- **构建与编译链**：`package.json`、`node_modules`、TypeScript、JSX、打包器、压缩器、转译器与 polyfill。
- **外网依赖**：任何外部 CDN 脚本、样式表、图标库或远程 Web Fonts。
- **Shadow DOM**：严禁 `attachShadow()`（会阻断全局 Design Tokens、图标字体与排版规则的自然继承）。
- **不安全或阻塞 JS**：HTML 内联 `on*` 事件、`eval()` / `new Function()`、`window.alert()` / `confirm()` / `prompt()`、`localStorage.clear()`（防止同源 `localhost:<port>` 误删其他项目数据）。
- **过时兼容代码**：面向旧版浏览器或其他引擎的冗余降级分支与私有前缀补丁。

---

## 2. 推荐目录与模块边界

| 路径 | 归属 / 职责 |
| :--- | :--- |
| `prototype/index.html` | 唯一运行入口，浏览器直接加载源码 |
| `prototype/css/reset.css` | `@layer reset`：全局盒模型、`[hidden]`、减弱动态效果归零 |
| `prototype/css/palette.css` | `@layer tokens`：基础色阶表（唯一允许写原始色值） |
| `prototype/css/tokens.css` | `@layer tokens`：业务唯一消费表（亮/暗语义色 + 尺寸/动效档位） |
| `prototype/css/typography.css` | `@layer typography`：字阶、行高与阅读度量 |
| `prototype/css/ui.css` | `@layer components`：共享控件、六态/五态与弹窗样式 |
| `prototype/css/layout.css` | `@layer layout`：应用骨架、导航与页面级布局（可按需拆分） |
| `prototype/js/main.js` | 应用启动入口、组件注册与全局初始化 |
| `prototype/js/router.js` | Hash 路由切换、双层滚动与焦点管理 |
| `prototype/js/store.js` | 本地存储读写容错、前缀重置与预览内存态 |
| `prototype/js/theme.js` | 主题切换、`theme-color` 同步与过渡动效 |
| `prototype/js/dialog.js` | 原生 `<dialog>` 模态开闭、焦点归还与受控确认/输入弹窗 |
| `prototype/js/components/<prefix>-*.js` | 按视图或独立业务域拆分的 Light DOM 组件 |
| `prototype/assets/icons/` | 本地化图标样式、SVG / 字体与 `favicon.svg` |
| `prototype/assets/media/` | 本地示例图片与静态演示资源（按需） |

### 模块纪律

- **源码直出**：按浏览器原生加载粒度组织，不设编译合并层；所有 ES Modules 导入必须写完整相对路径与 `.js` 后缀。
- **单一职责 & 单向依赖**：每个业务组件仅维护所属功能域，严禁退化为数千行全局单文件；底层公共模块（`store`、`theme`、`dialog`、`router`）严禁反向依赖 `components/*`。
- **克制抽象**：公共模块保持最小必要集合，严禁自研框架、状态机或模板引擎。

---

## 3. HTML、可访问性（A11y）与键盘契约

### 原生原语与样式边界

- **原生控件与显隐**：交互控件必须用原生语义元素（严禁无语义 `<div>` / `<span>` 模拟按钮或弹窗）；非表单提交 `<button>`（含 JS 动态创建）必须显式声明 `type="button"`；显隐仅用 `hidden`、`<dialog>` 或 `[popover]`，严禁 `style.display`。
- **行内样式禁令**：HTML 与 JS 严禁写静态视觉 `style="..."` 或命令式 `el.style.<prop>` / `el.style.cssText`（状态统一经 `hidden`、`disabled`、`aria-*`、`data-*` 由 CSS 驱动）；仅滑块比例、浮层实测坐标、拖拽尺寸、实测滚动高度等连续动态量允许 `el.style.setProperty('--_<name>', value)`。
- **`theme-color` 与 SVG**：`<meta name="theme-color">` 严禁写死色值，由脚本读取 `tokens.css` 不透明表面语义色同步；随主题变色的 `<svg>` 采用内联 `currentColor` / 语义颜色变量或 CSS `mask-image`，尺寸由 CSS 图标档位 Token 控制（SVG `viewBox` / `d`、`<canvas>` 物理缓冲区 `width` / `height` 及内置 `prefers-color-scheme` 的独立 `favicon.svg` 除外）。

### 语义命名、实时区与键盘可达

- **Skip Link 与命名**：提供直达 `<main id="main-content" tabindex="-1">` 的 Skip Link；表单控件绑定 `<label for>` 或 `aria-label`；纯图标按钮声明 `aria-label`；装饰图标加 `aria-hidden="true"`；`<dialog>` 与分组面板以 `aria-labelledby` 或 `aria-label` 关联标题。
- **状态同步与实时区**：实时同步 `aria-expanded` / `aria-pressed` / `aria-selected` / `aria-current` / `aria-busy`；校验错误绑定 `aria-invalid="true"` + `aria-describedby`；消息流、状态提示与错误反馈分别声明 `role="log" | "status" | "alert"`（`log` / `status` 配 `aria-live="polite"`）。
- **纯键盘闭环**：核心流程 100% 纯键盘可达——`Tab` / `Shift + Tab` 顺序符合视觉阅读流，`Enter` / `Space` 激活按钮与开关，`Esc` 关闭全部弹窗与非模态浮层，复合标签页与下拉菜单支持方向键导航与合理焦点闭环；输入框 `Enter` 提交须做 IME 防误触（见 [chrome-constraints.md](./chrome-constraints.md)）。

---

## 4. Light DOM Web Components

- **命名与幂等注册**：统一项目前缀 `<prefix>-*`（至少含一个连字符）；`customElements.define()` 前用 `customElements.get()` 做幂等守卫。
- **零盒模型宿主**：继承 `HTMLElement`，严禁 `attachShadow()`；宿主仅声明 `display: contents`，严禁挂载盒模型、视觉、语义或布局盒属性（见 [chrome-constraints.md](./chrome-constraints.md)）；自定义元素须包裹完整语义子树，严禁插入 CSS `A > B` 或 `A + B` 依赖的两个节点之间。
- **生命周期与副作用清理**：
  - 内部静态 DOM 查询/构建与子树委托事件在 `connectedCallback()` 中用一次性守卫（如 `this.#initialized`）保护。
  - 挂在 `window` / `document` 上的全局监听（每次挂载必须新建 `AbortController` 传 `{ signal }`）、各类 `Observer` 与定时器**严禁被一次性守卫跳过**，必须在每次 `connectedCallback()` 建立并在 `disconnectedCallback()` 彻底销毁。
- **DOM 持久性与增量更新**：
  - 稳定结构外壳与过渡容器**必须**在首次挂载的初始化守卫内创建并常驻；后续状态同步**必须**通过更新属性（`hidden`、`inert`、`aria-*`、`data-*`）、局部 CSS 变量或仅刷新局部内容槽位完成。
  - **严禁**在状态变更时对包含活跃过渡容器、当前输入焦点或已打开 `[popover]` 的祖先节点执行整树 `replaceChildren()` 销毁重建。

```js
// ✅ 持久外壳 + 属性/局部槽位更新（CSS 过渡、焦点与浮层存活）
this.#panel.dataset.open = String(state.open);
this.#bodySlot.replaceChildren(renderItems(state.items));

// ❌ 整树销毁重建（直接中断 CSS transition、闪断浮层、丢失焦点）
this.#root.replaceChildren(buildWholeView(state));
```
- **解析时序与通信**：入口用 `<script type="module">`（天然 `defer`）保证静态 HTML 解析完毕后再升级；跨组件通信用原生 `CustomEvent`（带结构化 `detail`）与轻量共享 `store`。

---

## 5. JavaScript、安全、弹窗、路由与本地存储

### 视觉参数读取与 Canvas

- JS 严禁硬编码视觉常量：全局 `tokens.css` 变量经 `getComputedStyle(document.documentElement)` 读取，组件局部 `--_<name>` 经声明它的真实元素 `getComputedStyle(el)` 读取；需已求值像素/RGB（含 `calc()` / `color-mix()` 结果）时读取真实元素的标准 CSS 属性。
- Canvas 2D 按 `window.devicePixelRatio` 校准物理像素缓冲区，并在 `ResizeObserver` 与明暗主题切换时重绘。

### 安全 DOM 与动态 URL 白名单

- **安全渲染**：渲染用户输入、本地文件内容或 `localStorage` 恢复数据时，必须用 `textContent`、`createElement()` / `replaceChildren()` 或克隆 `<template>`，严禁将动态字符串拼接进 `innerHTML` / `outerHTML` / `insertAdjacentHTML`。
- **URL 协议白名单**：动态写入 `href` / `src` 仅允许页内 `#hash`、同源相对路径或受控 `blob:`，严禁 `javascript:`、`data:text/html` 与外网 `http(s)://`；本地预览统一经 `URL.createObjectURL()` 生成受控 `blob:`。

### 原生 `<dialog>` 与 Popover

- 阻断背景交互的模态弹窗使用 `<dialog>` + `showModal()`，集中封装开闭与触发源焦点归还；程序化请求关闭且允许 `cancel` 拦截时优先调用 `dialog.requestClose()`。
- 轻关闭唯一采用原生 `closedby` 属性：普通模态 `any`、高危确认/表单 `closerequest`、强阻断 `none`。
- 删除/清空等破坏性确认弹窗打开时，初始焦点必须落在安全的“取消/关闭”按钮；非模态菜单与轻量浮层优先用 `popover="auto"`。

### Hash 路由、双层滚动与焦点纪律

- 单页多视图采用 URL Hash + `hashchange`，空或未知 Hash 平滑回退至默认主视图（严禁白屏）；隔离 Skip Link（`#main-content`）等页内锚点（路由加 `#/view` 前缀或拦截 Skip Link 点击直焦）。
- 切页同步更新：视图内部真实语义根容器的 `hidden`、导航项 `aria-current="page"`、`document.title`，以及 `window` 与视图主滚动容器的双层 `scrollTop`（恢复历史滚动位置置于移除 `hidden` 后的 `requestAnimationFrame` 内）。
- 焦点纪律：仅在用户主动切页或 `hashchange` 时将焦点移至目标视图主标题（`tabindex="-1"` + `focus({ preventScroll: true })`），首屏初次加载严禁强抢焦点。

### 资源释放、草稿保护与 `<iframe>` 嵌入预览

- `<a download>` 触发后经 `setTimeout` 异步延迟调用 `URL.revokeObjectURL()`（严禁同步释放）；预览用 Object URL 在卸载或替换时及时释放。
- 存在未提交输入草稿时按需绑定 `beforeunload` 提醒。
- 支持宿主 `<iframe>` 嵌入预览时，通过只读 URL 查询参数初始化并退化为纯内存态；接收 `message` 须同时校验 `event.source === window.parent`、`event.origin`（同源或显式白名单，严禁 `"*"` 或 `"null"`）与消息载荷白名单。

### 本地存储容错

- **分层存储**：轻量结构化状态存 `localStorage`，纯会话级用 `sessionStorage`，大体积二进制确需离线持久化时用 IndexedDB；严禁将大体积二进制或高分辨率 Base64 写入 `localStorage`。
- **命名与重置**：键名格式 `<project>-<domain>-v<n>`，严禁 `localStorage.clear()`；提供仅按 `<project>-*` 前缀精确清理的“重置演示数据”入口。
- **读取自愈**：`getItem` 与 `JSON.parse` 包裹 `try / catch`，校验结构、字段类型、枚举与跨对象引用（脏数据自动过滤或回退内置种子数据）；**若项目包含持久化的异步或流式任务**，刷新恢复时必须将未完成的中间态（如 `loading` / `running`）收敛为安全终态（如已中断 / 失败 / 待重试），避免页面永久卡在假运行状态。
- **写入容错与落盘**：`setItem` 捕获配额耗尽/无痕受限异常，保留内存态并给出非阻塞提示与重试入口；滚动与草稿等高频写入做防抖；兜底落盘监听 `pagehide` / `visibilitychange`（严禁已废弃的 `unload`）。

---

## 6. 静态资源与源码清洁

- **资源全本地化**：全部图标（SVG 或锁定版本的本地图标字体）、字体与示例媒体落盘于 `assets/` 按相对路径加载，本地 `@font-face` 严禁残留外网 CDN 备用引用。
- **Favicon 与图标字体**：`index.html` 显式声明指向本地资源的 `<link rel="icon">`（严禁 `/favicon.ico` `404`）；本地图标字体推荐 `font-display: block` 防冷启动闪烁，图标容器锁定等值 `width`、`height`、`font-size` 与 `line-height: 1; flex-shrink: 0`。
- **字体栈与清洁度**：默认采用跨平台系统无衬线与等宽字体栈（特殊字体本地化并配齐系统回退栈）；严禁遗留 `console.log`、临时注释块、死代码或孤儿视觉变量。
