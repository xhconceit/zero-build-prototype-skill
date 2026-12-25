# 视觉变量（Design Tokens）与亮 / 暗双主题规范

全站严禁在业务代码中散写原始色值或零散尺寸，必须拆分为 `palette.css` 与 `tokens.css` 两份文件，在 `index.html` 中并排 `<link>` 依次加载（`palette.css` 在前、`tokens.css` 在后），全部包裹入 `@layer tokens`。

---

## 1. 双文件职责与消费边界

| 文件 | 职责与允许内容 | 禁止事项 |
| :--- | :--- | :--- |
| `css/palette.css` | **唯一允许写 `#xxxxxx` 原始色值**；仅存不透明基础色阶（中性灰、品牌色、红/黄/绿/蓝状态色）与 `--opacity-*` 透明度档位 | 含业务组件名、`light`/`dark` 字眼；**被业务组件或其余样式表直接引用** |
| `css/tokens.css` | **全站业务唯一消费表**；存 ① 引用 `palette.css` 配好的亮/暗语义色（含阴影/毛玻璃/遮罩），② 排版、间距（`--space-*`）、控件/图标尺寸、圆角、边框、焦点环、`z-index`、动效与断点契约表 | 另设平行视觉常量表或硬编码镜像值；把固定尺寸强行套两层语义名（仅颜色强制走语义层） |

### 运行时单向读取与组件局部变量

- **全局 Token 读取**：JS 运行时（`element.animate()`、Canvas 绘图、`<meta name="theme-color">` 同步）经 `getComputedStyle(document.documentElement).getPropertyValue('--...').trim()` 单向读取。
- **JS 解析安全**：供 JS 数值解析（如时长、线宽）或 `<meta name="theme-color">` 读取的 Token 必须为直接基础值或不透明颜色变量（**不经 `calc()` / `color-mix()` 嵌套**）；若需已求值的像素或 RGB 值，须从应用该变量的真实元素的标准 CSS 属性读取。
- **组件局部变量 `--_<name>`**：组件运行时动态量及单组件专属内部几何（开关圆点、滑块轨道、画笔粗细）在组件作用域内用 `--_<name>` 或 `--space-*` 网格定义（不入全局 `tokens.css`，取值须基于或推导自 `tokens.css` 档位）；JS 读取时经声明它的真实元素 `getComputedStyle(el)` 读取。

---

## 2. 命名规则与引用深度

- **基础色阶（`palette.css`）**：按 `--<色相>-<步进>` 与 `--opacity-<比例>` 命名，严禁含业务组件名或 `light` / `dark`。
- **语义颜色（`tokens.css`）**：统一 Tailwind v4 风格前缀，每组附单行适用范围注释，**只表达用途、不表达视觉外观**（严禁 `light`、`dark`、`white`、`black`、`--blue-text`、`--big-radius`）：
  - `--color-bg-*`（背景） / `--color-fg-*`（前景文字与图标） / `--color-border-*`（边框与焦点） / `--color-<状态>-*`（功能状态色）
- **单步引用，禁多层套娃**：颜色坚持 `palette.css 基础色阶 → tokens.css 语义颜色` 单步引用；`tokens.css` 内仅允许必要单步同层派生（侧栏底色跟随主画布底色、毛玻璃由实色底 `color-mix()` 生成、开关行程由自身宽高 `calc()` 算出），严禁跨业务组件多层套娃。

### 统一前缀速查表

| 类别 | 前缀 |
| :--- | :--- |
| 颜色语义 | `--color-bg-*`、`--color-fg-*`、`--color-border-*`、`--color-<状态>-*` |
| 排版与容器 | `--font-*`、`--text-*`、`--leading-*`、`--tracking-*`、`--container-*` |
| 间距与尺寸 | `--space-*`、`--control-*`、`--icon-*` |
| 圆角、边框与焦点环 | `--radius-*`、`--border-width-*`、`--focus-ring-*` |
| 阴影、模糊与层级 | `--shadow-*`、`--blur-*`、`--z-*` |
| 动效 | `--duration-*`、`--ease-*` |

---

## 3. 单位、整数像素与使用禁令

| 维度 | 必须遵守 | 严禁做法 / 豁免白名单 |
| :--- | :--- | :--- |
| 行高与时长 | 行高用无单位纯比例（`1.25`、`1.5`）；时长统一 `ms` | 固定 `px` 行高；混用 `s` |
| 固定像素取整 | 字号、间距、宽高、圆角、线宽、阴影偏移与模糊半径一律**整数 `px`** | `0.5px`、`1.5px`、`13.5px` 等亚像素（豁免：`letter-spacing` 可小数 `em`/整数 `px`、`scale` 无单位小数、阅读行宽 `ch`、弹性容器 `%`/`fr`/`dvh`） |
| 裸值禁令 | 业务 CSS 一律消费 `tokens.css` 变量 | 散写裸色值（含 `rgb`/`rgba`/`hsl`/`hsla`）或非档位裸尺寸；**仅豁免**：颜色 `transparent`/`currentColor`/`inherit`/`none`；间距定位 `0`/`auto`/`%`/`fr`/`dvh`；显隐 `opacity` `0`/`1`；`z-index` 局部 `isolation: isolate` 垫底 `-1` 及 `0`/`1`/`auto`；`@property` `initial-value` 的独立零值字面量（`0px`/`0`/`transparent`） |
| `var()` 与算式 | 直接写 `var(--token)`；`calc()`/`min()`/`max()`/`clamp()` 仅限结构几何推导（复刻模式流式字阶继承见 [clone-parity.md](./clone-parity.md)） | 硬编码 fallback（如 `var(--space-3, 12px)`、`var(--color-bg-surface, #fff)`）；`calc(var(--space-2) + 3px)` 变相凑数 |
| 扩档与清理 | 微小差异优先靠拢最近现有档位；确有层次/对比度不足再扩档（复刻模式见 [clone-parity.md](./clone-parity.md)） | 在 `36px` 旁造 `34px`/`38px`；残留无消费方的孤儿变量 |

---

## 4. 六类必建视觉变量明细

### 4.1 颜色与功能状态（`palette.css` → `tokens.css`）

- **基础色阶（`palette.css`）**：中性灰（必须含纯白与纯黑/极深端点）、品牌色、红/黄/绿/蓝状态色由浅到深连续建档，配套 `--opacity-*`。
- **界面语义色（`tokens.css`）**：覆盖画布、面板、文本、边框、主次操作与交互态；强底色（如 `--color-bg-strong`）必须成对定义专属前景色（如 `--color-fg-on-strong`）。
- **功能状态色组（`tokens.css`）**：预置 **Error / Warning / Success / Highlight**（按需含 Info），每组含前景、弱底色、边框。
- **半透明色合成（`tokens.css`）**：阴影、毛玻璃、遮罩统一用 `color-mix()` 合成，两份文件内均严禁手写裸半透明色值：

```css
--color-scrim: color-mix(in srgb, var(--neutral-950) var(--opacity-40), transparent);
```

### 4.2 排版与阅读行宽（`tokens.css`）

- **字体族与等宽数字**：定义 **UI、标题、长文阅读、等宽代码** 四类字体族变量（共用系统字体栈时仍保留独立变量名），以及 `tabular-nums` 等宽数字变量。
- **字阶与行高字重**：字号按 `--text-xs` / `sm` / `base` / `lg` / `xl` / `2xl` / `3xl` / `4xl` 按需取用（严禁 `xxxl`/`xxxxl` 连写或同像素重名）；配套无单位行高（`--leading-tight` / `normal` / `loose`）、字重与字距档位。
- **容器与阅读行宽**：统一 `--container-*`（如 `--container-reading: 65ch`、`--container-narrow`、`--container-content`、`--container-wide`，可按实际业务视图补充）。

### 4.3 间距与标准断点表（`tokens.css`）

- **线性 `4px` 间距网格**：`--space-*` 编号 × `4px` = 实际像素（如 `--space-1: 4px`、`--space-2: 8px`、`--space-3: 12px`、`--space-4: 16px`、`--space-6: 24px`、`--space-8: 32px`、`--space-12: 48px`、`--space-16: 64px`），布局外框、页面内边距、`gap`、`inset` 直接引用，严禁游离于 `4px` 网格外的零散像素。
- **标准断点契约表**：在 `tokens.css` 头部注释集中登记全局唯一标准断点，并在 `tokens.css` 内按断点重映射窄屏布局变量；严禁写 `@media (width < var(--bp-*))`（CSS 规范不支持）。

### 4.4 控件与图标尺寸（`tokens.css`）

- **控件与容器尺寸**：定义紧凑控件高度、标准控件高度、**最小安全点击热区**（如 `40px` / `44px`）、单行/多行列表最小高度、侧栏宽度及 `--container-*` 主内容区最大宽度。
- **图标边长档位**：定义辅助小图标、常规按钮图标、主导航图标的固定边长档位，严禁在组件中散写 `12px` / `16px` / `18px` / `20px` 裸宽高。

### 4.5 圆角、边框、阴影与遮挡层（`tokens.css`）

- **圆角**：按控件体量从微圆角、常规控件、面板、弹窗/外框大圆角到全圆胶囊（`9999px`）建档（连续曲率同步由变量控制）。
- **边框与焦点环**：定义基础边框线宽（`--border-width-1: 1px`、`--border-width-2: 2px`）与焦点环几何（`--focus-ring-width`、`--focus-ring-offset`），严禁散写裸线宽。
- **阴影、模糊与层级**：常规流阴影、背景模糊半径（`4px` 倍数，如 `4px` / `8px` / `12px`）与 `z-index` 按 **卡片 → 浮层 → 固定提示 / 跳过链接** 成套建档；原生 `<dialog>` 与 `[popover]` 走 Top Layer 置顶，严禁叠高 `z-index`。

### 4.6 动效时长与缓动（`tokens.css`）

- **毫秒时长**：按交互幅度（微交互反馈、浮层展开、面板/弹窗收起与进场、全局主题过渡）建立 `ms` 档位。
- **三档缓动（互不重复）**：常规反馈与收起用 `--ease-out`（`ease-out`）、主题扩散等对称过渡用 `--ease-in-out`（`ease-in-out`）、弹窗与菜单展开用 `--ease-popup`（如 `cubic-bezier(0.2, 0, 0, 1)`）；严禁同曲线重名或保留未用 `ease-in`。
- **进退场幅度**：统一定义浮层/弹窗收起的缩放比例与位移距离档位（位移优先复用 `--space-*`）。
- **源项目动效 Token 继承**：Migrate / Clone 模式下，源项目定义的时长档位与自定义缓动函数（含 `cubic-bezier()` 及 `linear()` 曲线）**必须**完整映射至 `tokens.css` 并按原语义消费，严禁降级替换为通用 `ease-out` 或擅自合并档位。

---

## 5. 主题模式与亮 / 暗双主题规则

主题模式在视觉定调阶段与用户确认（或忠实遵循既有设计稿），支持**单主题（仅亮色 / 仅暗色）**与**亮 / 暗双主题**：

- **单主题模式**：直接在 `:root` 定义该主题完整语义色并声明对应 `color-scheme`（`light` 或 `dark`），同步 `<meta name="theme-color">`，无需冗余的 `.theme-dark` 覆写、主题切换按钮及首屏防闪屏脚本；若为单暗色原型，仍须严格遵守下方“暗色视觉校准”与 WCAG AA 对比度标准。
- **亮 / 暗双主题模式（启用时严格执行以下全部规则）**：`:root` 定义默认亮色基准并声明 `color-scheme: light`；`:root.theme-dark` 定义暗色覆写并声明 `color-scheme: dark`。

### 结构与映射铁律

- **单一色阶 & 仅挂 `:root`**：亮/暗共用 `palette.css` 同一套不透明基础色阶（严禁拆 `--light-gray-*` / `--dark-gray-*`）；`.theme-dark` 仅挂 `:root`（`<html>`），严禁在局部子树挂载。
- **键名 100% 对称**：`:root.theme-dark` 必须 100% 对称覆写所有直接绑定色阶或独立透明度的语义颜色变量（不漏键、不私增暗色独有变量；纯引用同层已覆写语义色且混合公式一致的派生变量自然继承）。
- **切主题零重排**：`:root.theme-dark` 仅改颜色与透明度映射，严禁改动字号、间距、圆角、尺寸、线宽或动效时长。
- **零组件补丁 & 禁 `light-dark()`**：严禁在自定义属性中使用 `light-dark()`（会破坏双端对称并让 `getPropertyValue()` 返回未求值字符串）；严禁在布局/组件写 `.theme-dark .some-card` 补丁（仅当产品本身采用双图标切换时，才对该图标显隐做唯一豁免；若源项目采用固定图标或固定文案开关，须 1:1 保留原设计，严禁擅自改为动态图标切换）。

### 暗色视觉校准

- **按空间层级微幅提亮**：严禁按色阶首尾机械反色；遵循 **外框最深 → 主画布次深 → 内容面板略亮 → 悬浮菜单/弹窗更亮**，辅以语义分隔边框勾勒轮廓。
- **半透明双端独立校准**：阴影、毛玻璃、遮罩共用几何偏移与模糊半径，但亮/暗分别绑定独立校准的 `--opacity-*`。
- **交互变色方向反转**：`默认 → 悬停 → 选中 → 按下` 在亮色普通表面沿色阶**逐级加深**（深色主按钮按下向浅回退一档），在暗色普通表面沿色阶**逐级提亮**（浅色主按钮按下向深回退一档）；禁用态双端各自绑定独立校准的不透明禁用变量。
- **彩色柔和提亮与对比度**：暗色彩色状态色重映射至同色相更高明度、低眩光柔和浅档（弱状态底色取极深暗调或低透明度合成）；双端正文对比度 **≥ 4.5:1**，大标题/交互边框/图标 **≥ 3:1**（WCAG AA）。

### 首屏防闪屏与切换时序

1. **首屏同步脚本**：在 `index.html` `<head>` 最顶部（所有样式表之前）放置同步内联 classic `<script>`（严禁 `type="module"`），在 `try / catch` 内按 `只读预览 URL 参数 → localStorage 已存偏好 → 项目默认主题（或 prefers-color-scheme）` 顺序写入根元素 `theme-dark`。
2. **键名同源 & 禁提前读变量**：内联脚本与 `theme.js` / `store.js` 共享同一存储键名来源（如 `<html data-theme-key="<project>-theme-v1">`）；严禁在该内联脚本内提前调用 `getComputedStyle` 读取 CSS 变量。
3. **`theme-color` 与过渡增强**：`<meta name="theme-color">` 在 `tokens.css` 解析完成后的模块逻辑及每次切换主题时同步刷新；交互切主题用 `document.startViewTransition` 渐进增强，须同时检测存在性、`!matchMedia('(prefers-reduced-motion: reduce)').matches` 及 `try / catch` 容错。
