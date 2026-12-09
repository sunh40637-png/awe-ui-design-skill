# AWE Mobile UI Design & Engineering Suite (`awe-ui-design-skill`)

> **AWE / Awehome（集好家全球租）移动端产研融合设计规范、跨平台代码转换与 UI 验收技能库**  
> **Internal Mobile Design System, Cross-Platform Translation Adapter & UI QA Acceptance Suite for AWE / Awehome**  
> 本仓库由 **Gemini** 协助构建、实测并持续迭代，最推荐使用 **Gemini 4 Neon 系列模型** 调用，同时兼容 Claude Code、Cursor 等所有支持 Skill / Markdown 规范上下文的 AI Agent。

`平台：微信小程序 · Flutter App` · `基准：375×812 | 750rpx | ScreenUtil .w` · `网格：Strict 5pt` · `主题：Light Mode Only` · `图标：Phosphor v2.1.1`

[中文文档](#-中文文档) · [产研融合工作流](#-1-产研融合四节点工作流) · [高清 UI 预览](#-4-精选页面示例与高清预览) · [跨平台转换规范](#-5-跨平台代码转换规范小程序--flutter) · [UI 验收体系](#-6-ui-验收体系awe-ui-qa-acceptance) · [Agent 调用话术](#-7-agent-全链路调用指南) · [English Documentation](#-english-documentation)

---

## 🇨🇳 中文文档

### 1. 产研融合四节点工作流

本仓库已从单一的 UI 设计规范升级为面向 **产品、设计、小程序前端、App（Flutter）前端** 的完整 AI 产研闭环：以**独立交互式 HTML 原型作为唯一视觉与交互真实源（Single Source of Truth）**，先用最低成本完成设计评审与定稿，再按双端规范转换生产代码，最后通过结构化 UI 验收把关上线质量。

```mermaid
flowchart LR
    A["1. 设计与评审<br/>awe-ios-design-system<br/>纯平 375×812 交互式 HTML"] --> B["2. 跨平台代码转换<br/>PLATFORM_ADAPTERS.md<br/>小程序 750rpx / Flutter .w"]
    B --> C["3. 业务开发与联调<br/>原生 WXML/WXSS & Dart<br/>接入真实接口与安全区"]
    C --> D["4. UI 验收走查<br/>awe-ui-qa-acceptance<br/>6维度 P0/P1/P2 + 一键修复"]
    D -. "发现 P0/P1 问题" .-> B
```

#### 按角色快速上手

| 角色 | 核心目标 | 必读/加载文件 | 典型产出 |
| :--- | :--- | :--- | :--- |
| **产品经理 / UI 设计师** | 低成本快速出高保真交互稿、评审定稿 | `DESIGN_SYSTEM.md`、`references/PRODUCT_MEMORY.md`、`assets/awe-tokens.css` | 纯平 `375×812` 独立 HTML 原型（自带 Figma Variable 注释） |
| **微信小程序前端** | 定稿 HTML 转原生 `WXML / WXSS` 组件 | `references/PLATFORM_ADAPTERS.md`、`examples/mp-components/home-city-modal/` | 复用 `style.wxss` 新版 Token 与 `750rpx` 的生产组件 |
| **App 前端（Flutter）** | 定稿 HTML 转 Flutter Widget | `references/PLATFORM_ADAPTERS.md`、`DESIGN_SYSTEM.md` | 基于 `flutter_screenutil`（`375` 基准 `.w`）的 1:1 还原代码 |
| **设计 / 测试 / 研发验收** | 对比定稿 HTML 检查转码还原度 | `skills/awe-ui-qa-acceptance/SKILL.md` | 6 维度走查报告（P0/P1/P2）+ 给前端 Agent 的一键修复指令 |

---

### 2. 适用边界与核心设计约束

#### 适用范围
- **✅ 强烈推荐使用**：**二级、三级功能型页面** —— 城市选择器、全局搜索与筛选结果、个人资料/设置、租房百科/信息流、房源相册、AI 找房对话、表单、消息列表、居中弹窗与底部抽屉等。
- **❌ 不建议使用**：**一级营销首页、创意社区发现页、活动专题页、强视觉插画/3D 贴纸氛围页**。此类页面需要定制化视觉排版，请勿强行套用本功能型规范。

#### 不可妥协的 6 条设计底线
1. **Light Mode Only**：全站锁定亮色模式，禁止引入深色模式反色或暗黑背景。
2. **纯平 `375×812` 画板**：`.ios-device` 必须保持 `border-radius: 0; border: none; box-shadow: none;`，不绘制手机外壳。
3. **默认微信小程序胶囊**：除明确指定纯原生 iOS App 外，`44px` 导航栏右上角默认必带 `87×32px` 微信胶囊（`··· | ◎`），并配合官方透明底原生 iOS SVG（`7088-8806` 状态栏 / `7088-8807` 底部安全区）。
4. **严格 5pt 间距网格**：所有 `padding / margin / gap` 仅允许 `1, 5, 10, 15, 20, 25, 30, 35px`（禁用 `4 / 6 / 8 / 12px`）；圆角仅允许 `2, 4, 6, 8, 12, 16px` 及全胶囊（`9999px` / `50%`）。
5. **极简字重与统一行高**：`PingFang SC` + `SF Pro Text/Display`，仅允许 `400`（Regular）与 `600`（Semibold），统一 `line-height: 1.5`，页面导航标题锁定 `F17s`，数字启用 `tabular-nums`。
6. **场景化素材克制（防机械堆砌）**：Logo 仅用于品牌/登录/关于页；贝吉（Beiji）IP 仅用于 AI 找房/空状态/新手引导；表单与设置列表默认纯文字行，不强加装饰图标。

---

### 3. 仓库架构一览

```text
awe-ui-design-skill/
├── DESIGN_SYSTEM.md                      # 核心视觉与交互规范（颜色/字体/5pt网格/控件）
├── README.md                             # 仓库总览与产研融合全链路手册（本文件）
├── references/
│   ├── PRODUCT_MEMORY.md                 # 团队产品记忆（文案语气、交互习惯、防踩坑规则）
│   └── PLATFORM_ADAPTERS.md              # 跨平台转码规范（原生小程序 750rpx & Flutter .w）
├── skills/
│   └── awe-ui-qa-acceptance/
│       └── SKILL.md                      # 互补 UI 验收 Skill（6维度审计 + P0/P1/P2 分级）
├── assets/
│   ├── awe-tokens.css                    # 80 基础色阶 + 69 语义变量（1:1 映射 Figma 设计规范_c）
│   ├── ios-chrome/                       # 官方透明底原生 iOS SVG（7088-8806 / 7088-8807）
│   └── logos/                            # 8 套 Awehome / 集好家官方 RGB 标志（常规 + 反白）
├── examples/
│   ├── 01-city-selector.html             # 示例 01：选择城市（二级选择器）
│   ├── 02-search.html                    # 示例 02：全局搜索（二级搜索页）
│   ├── 03-profile.html                   # 示例 03：我的资料（三级信息页）
│   ├── 04-rental-wiki.html               # 示例 04：租房百科（二级内容列表）
│   ├── 05-ai-finder.html                 # 示例 05：AI 找房（智能助手交互）
│   ├── previews/                         # 上述 5 页的 3x Retina 高清静态预览图（1125×2436）
│   └── mp-components/
│       └── home-city-modal/              # 原生微信小程序组件试转金标准样例（WXML/WXSS/JS/JSON）
└── scripts/
    ├── audit_ui.py                       # HTML 规范自动化审计脚本
    └── capture_previews.sh               # Chrome Headless 3x 零偏移高清截图脚本
```

---

### 4. 精选页面示例与高清预览

GitHub 无法直接渲染 HTML，下方为仓库内 **5 个代表性二级/三级功能页**的 `3x` 高清预览图（点击文件名查看源码，下载后双击即可在浏览器体验完整交互）：

| 01. 选择城市（二级选择器） | 02. 全局搜索（二级搜索页） | 03. 我的资料（三级信息页） |
| :---: | :---: | :---: |
| <img src="./examples/previews/01-city-selector.png" width="220" alt="选择城市页预览" /> | <img src="./examples/previews/02-search.png" width="220" alt="全局搜索页预览" /> | <img src="./examples/previews/03-profile.png" width="220" alt="我的资料页预览" /> |
| [`01-city-selector.html`](./examples/01-city-selector.html) | [`02-search.html`](./examples/02-search.html) | [`03-profile.html`](./examples/03-profile.html) |

| 04. 租房百科（二级内容列表） | 05. AI 找房（智能助手交互） | 06. 小程序试转参考组件 |
| :---: | :---: | :---: |
| <img src="./examples/previews/04-rental-wiki.png" width="220" alt="租房百科页预览" /> | <img src="./examples/previews/05-ai-finder.png" width="220" alt="AI 找房页预览" /> | **原生 `WXML / WXSS` 落地样例**<br/>完整展示如何剥离 HTML 预览壳、100% 复用 `style.wxss` 新版变量并避开 `app.wxss` 全局样式污染 |
| [`04-rental-wiki.html`](./examples/04-rental-wiki.html) | [`05-ai-finder.html`](./examples/05-ai-finder.html) | [`examples/mp-components/home-city-modal/`](./examples/mp-components/home-city-modal/) |

---

### 5. 跨平台代码转换规范（小程序 & Flutter）

HTML 设计稿中的状态栏（`7088-8806`）、底部横条（`7088-8807`）与微信小程序胶囊（`.mp-capsule`）**仅用于评审阶段的高保真示意**，转入生产代码时必须剥离并替换为宿主平台真实 API。完整映射表见 [`references/PLATFORM_ADAPTERS.md`](./references/PLATFORM_ADAPTERS.md)。

| 对比维度 | HTML 设计原型（真实源） | 微信小程序（原生 `WXML / WXSS`） | App（`Flutter` + `flutter_screenutil`） |
| :--- | :--- | :--- | :--- |
| **基准与单位** | `375×812`（`px`） | `750rpx` 严格 **`1px = 2rpx`** | `designSize: Size(375, 812)`，按 **`.w`** **`1:1`** 缩放 |
| **5pt 间距值** | `1 / 5 / 10 / 15 / 20 / 25 / 30 / 35px` | `2 / 10 / 20 / 30 / 40 / 50 / 60 / 70rpx` | `1.w / 5.w / 10.w / 15.w / 20.w / 25.w / 30.w / 35.w` |
| **Token 复用** | `assets/awe-tokens.css`（`--awe-*`） | 复用 `style.wxss` **下半部新版变量**（`--color-*` / `--spacing-*` / `--corners-*` / `.F*`），**严禁使用上半部旧版 `--awe--*`（`#e54750` / 4pt）** | 映射项目亮色 Theme 常量，锁定 Light Mode |
| **系统安全区** | 静态 SVG 示意（`7088-8806` / `7088-8807`） | 动态调用 `wx.getMenuButtonBoundingClientRect()` 与 `env(safe-area-inset-bottom)` | 使用 `SafeArea` / `MediaQuery.paddingOf(context)` |
| **图标方案** | `@phosphor-icons/web`（仅原型预览） | 禁止引入外链 CDN；使用本地 SVG / iconfont / 显式定宽高的 CDN PNG 或纯 WXSS | 本地 SVG / 图标字体 / 切图资源 |
| **高频避坑点** | 画板外角色切换条（`.preview-role-bar`）禁止带入生产 | 1) `app.wxss` 全局 `image: 100%` 会撑爆小图标；2) `app.wxss` 全局 `input` 污染需显式覆写；3) `style.wxss` 中 `.F10s/F15s/F15r/F16r/F18r` 当前误写为 `px` 且缺 `.F17s`；4) 遮罩层必加 `catchtouchmove="noop"` | 1) 字重仅限 `w400 / w600`；2) 数字加 `FontFeature.tabularFigures()`；3) 内部顾问专属模块必须接入真实角色权限判断 |

---

### 6. UI 验收体系（`awe-ui-qa-acceptance`）

前端或前端 Agent 完成转码后，使用 [`skills/awe-ui-qa-acceptance/SKILL.md`](./skills/awe-ui-qa-acceptance/SKILL.md) 对代码与模拟器/真机截图执行标准化走查：

1. **先锁定范围**：确认对照的 HTML 文件、目标子页面/交互状态（如默认态、弹窗展开态、内部顾问视角 vs 普通用户视角）与目标端（小程序 `750rpx` / Flutter `.w`）。
2. **6 大验收维度**：
   - 布局、5pt 间距网格、安全区与预览壳剥离检查
   - 颜色语义变量、小程序旧 Token 隔离与 Light Mode 锁定
   - `F23s–F10s` 字体层级、`400/600` 字重、小程序 `px/rpx` 漂移与 `tabular-nums`
   - 图标资源、图片比例、隐藏滚动条与 `app.wxss` 污染检查
   - 交互态（点击态、搜索高亮、空状态、防穿透滚动）与角色权限隔离
   - 中英文文案、全角标点与价格单位一致性
3. **三级定级与准出标准**：
   - **P0（阻断打回）**：做错页面/状态、布局错乱或胶囊遮挡、HTML 预览壳或画板外开关泄露上线、内部顾问 UI 泄露给普通用户、图标/图片失效或被 `app.wxss` 撑爆、深色模式反色。
   - **P1（上线前必改）**：语义色错误或误用旧版 `--awe--*`（`#e54750`/4pt）、非 5pt 间距漂移、字重错误、小程序 `px/rpx` 混用、缺失交互/空状态、硬编码静态状态栏 SVG。
   - **P2（建议打磨）**：`1–2pt` 微调对齐、缺少等宽数字、细微动效优化。
   - **放行结论**：存在任意 P0 → **不通过**；无 P0 有 P1/P2 → **有条件通过**；零 P0 且零 P1 → **通过验收**。每次走查都会附带一段**可直接复制给前端 Agent 的一键修复指令**。

---

### 7. Agent 全链路调用指南

将本仓库克隆至本地工作区（或在支持仓库上下文的 Agent 中挂载 `awe-ui-design-skill`）后，直接复用下方对应场景的话术：

#### 场景 A：设计新页面（生成纯平 `375×812` HTML 原型）
```text
请先读取 awe-ui-design-skill 仓库中的 DESIGN_SYSTEM.md、references/PRODUCT_MEMORY.md、assets/awe-tokens.css 与 assets/ios-chrome/ 原生 iOS SVG，
帮我设计一个【页面名称，例如：我的收藏 / 预约看房表单 / 优惠券列表】页面，默认输出纯平 375×812、带微信小程序胶囊的独立 HTML 交互原型。

页面包含以下信息：
（直接粘贴你的字段、文案或截图）
```

#### 场景 B：迭代已生成的 HTML 交互与细节
```text
这一版布局可以，帮我补充以下细节，继续严格遵循 awe-ios-design-system：
1. 点击【某按钮】时弹出底部选择抽屉，左侧按钮无选中项显示「暂不填写」，有选中项切换为「重置」；
2. 列表支持顶部关键词实时搜索并高亮匹配字；
3. 严守 5pt 间距网格、保持纯平画板、不出现滚动条、保留全部 Figma Variable 注释。
```

#### 场景 C：对 HTML 设计稿做规范自检
```text
请用 awe-ios-design-system 规范检查这个 HTML 文件是否违规（5pt 间距、字重仅限 400/600、微信胶囊、纯平画板、原生 iOS SVG 替换、变量注释完整），并直接修复。
```
本地 CLI 检查与 `3x` 高清预览图生成：
```bash
# 合规审计
python3 scripts/audit_ui.py examples/01-city-selector.html

# 批量生成 3x Retina 高清预览图
bash scripts/capture_previews.sh
```

#### 场景 D：前端将定稿 HTML 转为原生小程序或 Flutter 代码
```text
请先读取 awe-ui-design-skill 仓库中的 references/PLATFORM_ADAPTERS.md 和参考组件 examples/mp-components/home-city-modal/，
把这份已定稿的 HTML 原型中的【目标页面/弹窗状态】转换为【原生微信小程序 WXML/WXSS（750rpx） / Flutter（ScreenUtil 按 .w，375 基准）】生产代码：
1. 剥离 HTML 预览壳（状态栏、胶囊、底部安全区、模拟背景），改用宿主平台真实安全区 API；
2. 小程序端严格复用 style.wxss 下半部新版 Token（--color-* / --spacing-* / --corners-* / .F*）并避开 app.wxss 全局 image/input 污染；
3. 完整保留交互状态与角色权限隔离逻辑。
```

#### 场景 E：前端转码完成后做 UI 验收走查
```text
请加载 awe-ui-design-skill 仓库中的 skills/awe-ui-qa-acceptance/SKILL.md，以这份定稿 HTML 中的【具体页面/状态】为基准，
验收我发给你的【原生小程序 / Flutter】实现代码与模拟器截图，按 6 大维度输出 P0/P1/P2 问题清单和可直接发给前端 Agent 的修复指令。
```

---

## 🇬🇧 English Documentation

### 1. Overview & Product–Design–Dev Workflow

`awe-ui-design-skill` is the internal mobile UI design system, cross-platform translation adapter, and UI QA acceptance suite for **AWE / Awehome (`集好家全球租`)**. Built and refined with **Gemini** (recommended model: **Gemini 4 Neon series**), it powers a 4-stage AI-native workflow:

1. **Design (`awe-ios-design-system`)**: Produce flat `375×812` standalone interactive HTML/CSS prototypes as the **Single Source of Truth** (Light Mode only, strict 5pt spacing grid, `F23s–F10s` `400/600` weights, inline `/* Figma Variable: ... */` annotations, default `87×32px` WeChat Mini Program capsule, and official native iOS SVGs `7088-8806` / `7088-8807`).
2. **Translate (`references/PLATFORM_ADAPTERS.md`)**: Convert finalized HTML states into production **WeChat Mini Program (`WXML/WXSS`, `750rpx` 1:2 scale)** or **Flutter (`flutter_screenutil`, `.w` 1:1 scale on `375` design width)** while stripping HTML preview shells and guarding against legacy CSS pollution.
3. **Integrate**: Connect live APIs, native safe-area APIs, and production role-gating.
4. **Accept (`skills/awe-ui-qa-acceptance/SKILL.md`)**: Audit converted code and screenshots across 6 dimensions, grade issues (`P0 / P1 / P2`), and generate a one-shot fix prompt for the frontend coding agent.

### 2. Scope Boundaries

- **✅ Recommended**: **Level-2 / Level-3 functional screens** — City Pickers, Global Search & Results, Profile/Settings, Rental Wiki, Apartment Albums, AI Finder, Forms, Message Lists, Center Dialogs, and Bottom Sheets.
- **❌ Not Recommended**: **Level-1 marketing homepages, creative community hero pages, or bespoke illustration/3D campaigns.**

### 3. Key Repository Modules

- **Design System & Memory**: `DESIGN_SYSTEM.md`, `references/PRODUCT_MEMORY.md`, `assets/awe-tokens.css` (80 primitive + 69 semantic tokens), `assets/ios-chrome/`, `assets/logos/`.
- **Platform Translation & UI QA**: `references/PLATFORM_ADAPTERS.md`, `skills/awe-ui-qa-acceptance/SKILL.md`, and a verified native Mini Program reference component in `examples/mp-components/home-city-modal/`.
- **Prototypes & Tooling**: 5 standalone HTML screens in `examples/` with `3x` Retina previews in `examples/previews/`, plus `scripts/audit_ui.py` and `scripts/capture_previews.sh`.

### 4. Quick Invocation

Mount or clone `awe-ui-design-skill` into your agent workspace, then prompt:

```text
Load DESIGN_SYSTEM.md, references/PRODUCT_MEMORY.md, assets/awe-tokens.css, and assets/ios-chrome/ from awe-ui-design-skill.
Design a standalone flat 375×812 HTML/CSS interactive prototype with WeChat Mini Program capsule chrome for [Page Name], using the following content:
...
```

For platform translation and QA acceptance, instruct your agent to load `references/PLATFORM_ADAPTERS.md` (using `examples/mp-components/home-city-modal/` as reference) or `skills/awe-ui-qa-acceptance/SKILL.md`.
