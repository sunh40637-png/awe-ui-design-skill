# AWE 跨平台代码转换规范 (`PLATFORM_ADAPTERS.md`)

> 适用于 **产研融合四节点工作流**：`HTML 交互原型（唯一视觉/交互真实源） → 平台代码转换（原生小程序 / Flutter） → 业务开发 → UI 验收（awe-ui-qa-acceptance）`

HTML 设计稿（`375×812`）负责以最低成本完成产品/设计/交互评审与定稿；定稿后，前端或前端 Agent 按本规范将其转换为目标端生产代码。

---

## 一、通用转换铁律（双端必守）

1. **剥离所有 HTML 预览壳**：
   - 严禁把桌面灰色背景（`#E5E7EB`）、`body` 外边距、固定 `375×812` `.ios-device` 容器、静态 `7088-8806` 状态栏 SVG、`7088-8807` 底部横条 SVG、`.mp-capsule` 模拟胶囊、以及画板外预览切换条（如 `.preview-role-bar`）带入生产代码。
   - 导航栏、状态栏、底部安全区必须改用宿主平台真实 API（微信小程序 `wx.getMenuButtonBoundingClientRect()` / `env(safe-area-inset-bottom)`；Flutter `SafeArea` / `MediaQuery.paddingOf(context)`）。
2. **先锁定页面与交互状态**：
   - AWE HTML 原型通常包含多个 Tab、弹窗、抽屉、空状态或内部角色视图（如仅顾问可见的「普通素材 | 优质素材」）。转码前必须确认本次需求对应的具体子页面与状态集合。
3. **仅限 Light Mode + 严守 5pt 间距网格 + 仅 `400/600` 字重**：
   - 允许间距：`1, 5, 10, 15, 20, 25, 30, 35`（小程序 `×2` 为 `2, 10, 20, 30, 40, 50, 60, 70rpx`；Flutter 直接 `.w`）。
   - 允许圆角：`2, 4, 6, 8, 12, 16` 或全胶囊（`9999px` / `50%`）。
   - 禁止在生产代码引入外链 CDN 图标字体（如 `cdn.jsdelivr.net/@phosphor-icons/...`）。

---

## 二、微信小程序端（原生 `WXML / WXSS`）转换规范

### 1. 单位换算与样式隔离
- **严格 `750rpx` 换算**：HTML `375px` 基准下，所有宽高、间距、圆角、字号 **严格 `1px = 2rpx`**。
- **自定义组件样式隔离**：组件 `index.json` / `index.js` 开启 `"styleIsolation": "apply-shared"`，直接继承全局 `app.wxss` Flex 工具类与 `style.wxss` / `originalStyle.wxss` 变量。

### 2. HTML → 小程序 `style.wxss` 新版 Token 映射表

> **硬性禁令**：`style.wxss` 文件**上半部**存在历史遗留旧规范（`--awe--color--brand--4: #e54750`、`--awe--space--size--*` 4pt 网格、`.O1/.B1/.C1` 字体类）。AI 转码时**严禁使用上半部旧变量**，必须 100% 映射至**下半部新版 Figma Token**！

| HTML 原型 Token (`assets/awe-tokens.css`) | 小程序 `style.wxss` 对应新版变量 / 工具类 | 实际值 |
| :--- | :--- | :--- |
| `--awe-color-text-sub-arbnb` | `var(--color-text_sub_arbnb, #222222)` | `#222222` |
| `--awe-color-text-title` | `var(--color-text_title, #333333)` | `#333333` |
| `--awe-color-text-body-primary` | `var(--color-text-body_primary, #333333)` | `#333333` |
| `--awe-color-text-body-secondary` | `var(--color-text-body_secondary, #555555)` | `#555555` |
| `--awe-color-text-secondary` | `var(--color-text_secondary, #666666)` | `#666666` |
| `--awe-color-text-explain` | `var(--color-text_explain, #999999)` | `#999999` |
| `--awe-color-text-brand` | `var(--color-text_button_brand, #ff304d)` | `#FF304D` |
| `--awe-color-text-white` | `var(--color-text_button_white, #ffffff)` | `#FFFFFF` |
| `--awe-btn-bg-brand` | `var(--color-button-color_button_backgrond_brand, #ff304d)` | `#FF304D` |
| `--awe-btn-bg-brand-pressed` | `var(--color-button-color_button_backgrond_brand_pressed, #e42b45)` | `#E42B45` |
| `--awe-btn-bg-brand-soft` | `var(--color-button-color_button_backgrond_brand_disabled, #ffe5e7)` | `#FFE5E7` |
| `--awe-btn-stroke-brand` | `var(--color-button-color_button_stroke_brand, #ff304d)` | `#FF304D` |
| `--awe-btn-bg-neutral` | `var(--color-button-background, #f7f7f7)` | `#F7F7F7` |
| `--awe-color-page-background` | `var(--color-other-page_background, #f3f3f5)` | `#F3F3F5` |
| `--awe-color-card-white` | `var(--color-other-card_background_white, #ffffff)` | `#FFFFFF` |
| `--awe-color-card-subtle` | `var(--color-other-card_card_background, #f5f5f5)` | `#F4F4F4 / #F5F5F5` |
| `--awe-color-line` | `var(--color-other-line, #e6e6e6)` | `#E6E6E6` |
| `--awe-bg-mark` | `var(--color-other-mark, rgba(10, 12, 14, 0.5))` | `rgba(10,12,14,0.5)` |
| `--awe-color-toast` | `var(--color-other-toast, rgba(10, 12, 14, 0.75))` | `rgba(10,12,14,0.75)` |
| `--awe-space-1` ~ `--awe-space-6a` | `var(--spacing-1, 2rpx)` ~ `var(--spacing-6a, 60rpx)` | `2 / 10 / 20 / 30 / 40 / 50 / 60rpx` |
| `--awe-space-7a` (`35px`) | 显式写 `70rpx`（`style.wxss` 暂缺 `--spacing-7a`） | `70rpx` |
| `--awe-radius-2` ~ `--awe-radius-16` | `var(--corners-2, 4rpx)` ~ `var(--corners-16, 32rpx)` | `4 / 8 / 12 / 16 / 24 / 32rpx` |

### 3. 复用 `app.wxss` 与 `style.wxss` 时的已知避坑清单
1. **全局 `image` 撑爆陷阱**：`app.wxss` 定义了全局 `image { width: 100%; height: 100%; }`。所有图标、头像、缩略图 `<image>` **必须**在自身 class 中显式写死 `width` 和 `height`（单位 `rpx`）及 `flex-shrink: 0`。
2. **全局 `input` 样式污染陷阱**：`app.wxss` 对全局 `input` 写了边框、圆角、`88rpx` 高度及 `input:focus` 残留样式（`background-color: #cad; height: 44rpx;`）。转码搜索框或表单输入框时必须显式重置 `border`、`background-color`、`height`、`padding`。
3. **`view` 未全局设置 `border-box`**：`app.wxss` 仅对 `button, input, textarea, select, text` 设了 `box-sizing: border-box`。带 `padding` 的 `<view>` 卡片/按钮务必显式写 `box-sizing: border-box`。
4. **`.F*` 字体类 `px/rpx` 混用避坑**：当前 `style.wxss` 中 `.F10s`、`F15s`、`F15r`、`F16r`、`F18r` 误写了 `px` 且缺 `.F17s`。在 `style.wxss` 统一修复前：
   - 可安全直接复用类名：`.F10r`、`F12r`、`F12s`、`F13r`、`F13s`、`F14r`、`F14s`、`F16s`、`F18s`、`F20s`、`F23s`。
   - 涉及 `10s / 15r / 15s / 16r / 17s / 18r` 时，建议在组件 WXSS 中显式写 `font-size: 20rpx / 30rpx / 32rpx / 34rpx / 36rpx; line-height: 1.5;`。
5. **交互组件最佳实践**：
   - 用 `<view hover-class="...">` 替代原生 `<button>`（除非需要微信开放能力 `open-type`）。
   - 弹窗遮罩层必加 `catchtouchmove="noop"` 防止底层页面穿透滚动。
   - 滚动容器使用 `<scroll-view scroll-y enhanced show-scrollbar="{{false}}">`。
6. **参考试转样例**：见 [`examples/mp-components/home-city-modal/`](../examples/mp-components/home-city-modal/)。

---

## 三、App 端（Flutter + `flutter_screenutil`）转换规范

### 1. 缩放基准（与 HTML 1:1 对齐）
- **基准画布**：`ScreenUtilInit(designSize: const Size(375, 812))`，与 HTML 原型 `375×812` **1:1 数值直出**。
- **缩放方法**：项目统一按 **`.w`** 进行缩放（HTML 中的 `15px` 直接写 `15.w`，`12px` 圆角写 `12.w` 或 `12.r`，字号按项目习惯写 `14.w` 或 `14.sp`）。

### 2. 核心转换规则
- **安全区与导航栏**：移除 HTML 状态栏与底部横条，使用 `SafeArea`、`AppBar` 或自定义顶部栏（配合 `MediaQuery.paddingOf(context).top` / `.bottom`）。
- **Light Mode 锁定**：固定亮色主题，不随系统深色模式反色。
- **字体与数字对齐**：仅用 `FontWeight.w400`（Regular）与 `FontWeight.w600`（Semibold），统一 `height: 1.5`；价格/数字/倒计时加 `fontFeatures: [FontFeature.tabularFigures()]`。
- **列表与滚动**：隐藏多余滚动条；横向图片轨道使用 `ListView.separated` + 固定卡片宽高（单图不拉伸占满全宽）。
- **权限隔离**：HTML 中标明「仅内部顾问可见」的模块（如素材质量 Tab），在 Flutter 中必须接入真实角色权限判断，普通用户态完全不渲染。
