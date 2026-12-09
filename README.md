# AWE iOS & WeChat Mini Program UI Design Skill (`awe-ios-design-system`)

> **AWE / Awehome（集好家全球租）内部产品与设计团队专用移动端 UI 设计规范 Skill**  
> **Internal Mobile UI Design System Skill for AWE / Awehome Product & Design Teams**  
> 本 Skill 由 **Gemini** 协助构建、实测并持续迭代，最推荐使用 **Gemini 4 Neon 系列模型** 调用。

[中文文档](#-中文文档) · [English Documentation](#-english-documentation) · [高清 UI 预览](#-精选页面示例与高清预览) · [如何调用与对话](#-如何调用本-skill-及向-agent-提需求) · [图标库 Phosphor Icons](https://phosphoricons.com)

---

## 🇨🇳 中文文档

### 1. 项目定位与适用边界

`awe-ios-design-system` 是为 **AWE / Awehome（集好家全球租）公司内部团队**打造的移动端 UI 设计规范技能包。它把公司统一的设计语言、Figma Variables、`F23s–F10s` 字体规范、原生 iOS 控件与微信小程序胶囊规则沉淀为 Agent 可直接执行的标准。

- **产出优先级**：**🥇 最推荐直接输出交互式 HTML/CSS 原型**（开箱即预览、真实交互、零依赖、自带完整 Figma Variable 注释）；**🥈 其次才是 Figma 设计稿**。
- **✅ 强烈推荐使用**：**二级、三级功能型页面** —— 如城市选择器、全局搜索页、个人资料页、租房百科/信息流页、AI 找房对话页、表单页、设置页、消息列表、弹窗与抽屉等。
- **❌ 不建议使用**：**一级营销首页、创意社区发现页、活动专题页、强视觉插画/3D 贴纸氛围页**。一级页面需要高度定制化的创意排版与美术素材，请勿强行套用本功能型规范。

---

### 2. 精选页面示例与高清预览

GitHub 无法直接预览 HTML 文件，下方为仓库内 **5 个代表性二级/三级功能页**的 `3x` 高清静态 UI 预览图（点击文件名可查看对应完整 HTML/CSS 源码，下载后双击即可在浏览器体验完整交互）：

| 01. 选择城市（二级选择器） | 02. 全局搜索（二级搜索页） | 03. 我的资料（三级信息页） |
| :---: | :---: | :---: |
| <img src="./examples/previews/01-city-selector.png" width="220" alt="选择城市页预览" /> | <img src="./examples/previews/02-search.png" width="220" alt="全局搜索页预览" /> | <img src="./examples/previews/03-profile.png" width="220" alt="我的资料页预览" /> |
| [`01-city-selector.html`](./examples/01-city-selector.html) | [`02-search.html`](./examples/02-search.html) | [`03-profile.html`](./examples/03-profile.html) |

| 04. 租房百科（二级内容列表） | 05. AI 找房（智能助手交互） | |
| :---: | :---: | :---: |
| <img src="./examples/previews/04-rental-wiki.png" width="220" alt="租房百科页预览" /> | <img src="./examples/previews/05-ai-finder.png" width="220" alt="AI 找房页预览" /> | |
| [`04-rental-wiki.html`](./examples/04-rental-wiki.html) | [`05-ai-finder.html`](./examples/05-ai-finder.html) | |

---

### 3. 本 Skill 是用什么写的（技术构成）

本仓库由 **Gemini** 协助编写与打磨，采用标准 AI Agent Skill 结构 + 零构建 Web/Python 工具链：

| 模块 | 路径 | 说明 |
| :--- | :--- | :--- |
| **核心设计规范** | `DESIGN_SYSTEM.md` | Markdown 规范：Light Mode、纯平 `375×812` 画板、`F23s–F10s` 字体层级、`5pt` 间距网格与完整语义变量表 |
| **团队产品记忆** | `references/PRODUCT_MEMORY.md` | Markdown 记忆文件：Agent 首次调用自动加载，沉淀文案语气、视觉优先原则、小程序胶囊与防踩坑规则 |
| **跨平台转换规范** | `references/PLATFORM_ADAPTERS.md` | **产研融合核心**：HTML (`375px`) → 原生微信小程序 (`750rpx` 复用 `style.wxss`/`app.wxss`) 与 Flutter (`ScreenUtil` `.w` `375`基准) 转换规则与避坑清单 |
| **UI 验收 Skill** | `skills/awe-ui-qa-acceptance/SKILL.md` | 与设计 Skill 互补：针对前端转码后的小程序/Flutter 页面执行 6 维度走查，输出 P0/P1/P2 报告及给前端 Agent 的一键修复指令 |
| **CSS 变量表** | `assets/awe-tokens.css` | 原生 CSS Custom Properties：80 个基础色阶 + 69 个语义变量，1:1 对应公司 Figma 文件 `设计规范_c` |
| **官方图标库** | [Phosphor Icons v2.1.1](https://phosphoricons.com) | 默认使用 `regular` 线型图标，`fill` 仅用于实心焦点锚点（激活态 Tab、清除按钮、角标） |
| **原生 iOS 控件** | `assets/ios-chrome/` | 官方导出的透明底 SVG（`ios-status-bar.svg` → `7088-8806`、`ios-home-indicator.svg` → `7088-8807`），支持 `currentColor` 换色 |
| **官方品牌 Logo** | `assets/logos/` | 8 套 Awehome / 集好家官方 RGB 标志（常规色 + 反白版），仅在品牌露出场景按需调用 |
| **示例与预览图** | `examples/` & `examples/mp-components/` | 5 个标准 HTML 页面（含 `3x` 高清预览图）+ 1 个原生小程序组件试转参考样例（`home-city-modal`） |
| **自动化工具脚本** | `scripts/audit_ui.py` & `scripts/capture_previews.sh` | Python 合规检查脚本 + Chrome `3x` 高清截图生成脚本 |

---

### 4. 推荐模型与 Agent

- **最推荐模型**：**Gemini 4 Neon 系列模型**（对中文移动端细节、交互闭环、CSS 精确布局及规范遵循度表现最佳）。
- **推荐产出形式**：**首选直接生成独立 HTML/CSS 交互原型**（双击浏览器即可评审与体验交互），评审定稿后再按需参考 HTML 中的 `/* Figma Variable: ... */` 注释落地 Figma。
- **兼容 Agent**：Gemini、Claude Code、Cursor 等所有支持自定义 Skill / Markdown 规范上下文的 AI Agent。

---

### 5. 如何调用本 Skill 及向 Agent 提需求（重点）

内部同事第一次使用时，只需把本仓库接入自己的 Agent（或直接在对话中贴仓库地址/本地路径），并按下面 3 种最常用的话术向 Agent 提需求：

#### 场景 A：首次接入并生成一个新页面（最常用）
直接把页面里的文字信息（哪怕是粗糙的草稿、OCR 文本或产品文档）粘贴给 Agent：
```text
请先读取并严格遵循我们团队的 AWE 移动端设计规范仓库：
https://github.com/sunh40637-png/awe-ui-design-skill
（重点加载 DESIGN_SYSTEM.md、references/PRODUCT_MEMORY.md、assets/awe-tokens.css 与 assets/ios-chrome/ 原生 iOS SVG）
帮我设计一个【页面名称，例如：我的收藏 / 预约看房表单 / 优惠券列表】页面，默认输出纯平 375×812、带微信小程序胶囊的独立 HTML 交互原型。

页面包含以下信息：
（直接粘贴你的字段、文案或截图）
```

#### 场景 B：对已生成的 HTML 页面做交互与细节迭代
```text
这一版布局可以，帮我补充以下细节，继续严格遵循 awe-ios-design-system：
1. 点击【某按钮】时弹出底部选择抽屉，左侧按钮无选中项显示「暂不填写」，有选中项切换为「重置」；
2. 列表支持顶部关键词实时搜索并高亮匹配字；
3. 保持纯平画板、不要出现移动端滚动条、保留所有 Figma Variable 注释。
```

#### 场景 C：对已有页面做规范自检
```text
请用 awe-ios-design-system 规范检查这个 HTML 文件是否违规（字重是否仅限 400/600、是否带微信小程序胶囊、是否去掉外框圆角投影、是否替换原生 iOS 状态栏与底部安全区 SVG、变量注释是否完整），并直接修复。
```
也可以在本地终端运行自动化检查：
```bash
python3 scripts/audit_ui.py examples/01-city-selector.html
```

#### 场景 D：前端将定稿 HTML 转为原生小程序或 Flutter 代码（产研融合）
```text
请先读取仓库中的 references/PLATFORM_ADAPTERS.md 和参考组件 examples/mp-components/home-city-modal/，
把这份已定稿的 HTML 原型中的【目标页面/弹窗状态】转换为【原生微信小程序 WXML/WXSS（750rpx） / Flutter（ScreenUtil 按 .w，375 基准）】生产代码：
1. 剥离 HTML 预览壳（状态栏、胶囊、底部安全区、模拟背景），改用宿主平台真实安全区 API；
2. 小程序端严格复用 style.wxss 下半部新版 Token（--color-* / --spacing-* / --corners-* / .F*）并避开 app.wxss 全局 image/input 污染；
3. 完整保留交互状态与角色权限隔离逻辑。
```

#### 场景 E：前端转码完成后做 UI 验收走查
```text
请加载 skills/awe-ui-qa-acceptance/SKILL.md，以这份定稿 HTML 中的【具体页面/状态】为基准，
验收我发给你的【原生小程序 / Flutter】实现代码与模拟器截图，按 6 大维度输出 P0/P1/P2 问题清单和可直接发给前端 Agent 的修复指令。
```

---

### 6. 防误导原则与核心避坑指南（其他 Agent 必读）

1. **默认必带微信小程序胶囊控件**：除非明确指定「纯原生 iOS App」，所有页面 `44px` 导航栏右上角**默认必须包含 `87×32px` 微信小程序胶囊（`··· | ◎`）**；右侧操作按钮需排在胶囊左侧 `8px` 处避让。
2. **默认输出纯平 `375×812` 画板**：最外层 `.ios-device` 必须为**零外圆角（`border-radius: 0`）、零外描边（`border: none`）、零外投影（`box-shadow: none`）**，不要画手机壳。
3. **强制内联 `/* Figma Variable: ... */` 注释**：`:root` 中所有颜色、间距、圆角变量必须标注精确 Figma 变量路径，所有文本类标注 `F23s–F10s`，原生状态栏/安全区打上 `data-figma-native-chrome="7088-8806"` / `"7088-8807"`。
4. **特殊情况特殊分析（严禁机械堆砌素材）**：
   - **Logo**：仅用于「关于我们、联系我们、登录页、品牌页脚」等品牌页，**禁止**强行塞进搜索、城市选择、设置、聊天等功能页。
   - **IP 形象（贝吉 Beiji）**：仅用于「AI 找房、新手引导、温情空状态」等场景，**禁止**强行放进常规表单、设置或列表页。
   - **列表图标**：设置/资料/表单页默认纯文字行；仅在混合实体列表（如搜索结果、通知列表）中使用克制的 Phosphor 分类图标。

---

## 🇬🇧 English Documentation

### 1. Overview & Recommended Scope

`awe-ios-design-system` is an internal mobile UI design system skill built for **AWE / Awehome (`集好家全球租`)** product and design teams. It was authored and refined with **Gemini**, and works best with **Gemini 4 Neon series** models.

- **Output Priority**: **#1 Standalone Interactive HTML/CSS Prototypes** (default, instant browser preview, full Figma Variable annotations); **#2 Figma** (secondary).
- **✅ Recommended For**: **Level-2 / Level-3 functional screens** — City Pickers, Global Search, Profile/Account, Rental Wiki/Feeds, AI Finder, Forms, Settings, Message Lists, and Modals.
- **❌ Not Recommended For**: **Level-1 marketing homepages, creative community hero pages, or bespoke illustration/3D campaigns.**

### 2. Visual Previews & Tech Stack

- **Icon Library**: [Phosphor Icons](https://phosphoricons.com) (`regular` default, `fill` for solid focal anchors).
- **Tokens & Assets**: `assets/awe-tokens.css` (80 primitive + 69 semantic CSS tokens), official native iOS Chrome SVGs (`assets/ios-chrome/ios-status-bar.svg` → `7088-8806`, `ios-home-indicator.svg` → `7088-8807`), official RGB brand logos (`assets/logos/`), and 5 standalone prototypes in `examples/` with `3x` HD previews in `examples/previews/`.
- **Platform Translation & UI QA**: `references/PLATFORM_ADAPTERS.md` (HTML `375px` → Native WeChat Mini Program `750rpx` & Flutter `ScreenUtil` `.w` adapter), `skills/awe-ui-qa-acceptance/SKILL.md` (6-dimension design-to-dev QA skill), and a verified reference Mini Program component in `examples/mp-components/home-city-modal/`.
- **Scripts**: `scripts/audit_ui.py` (compliance validator) and `scripts/capture_previews.sh` (3x Retina PNG preview generator).

### 3. How to Invoke This Skill

Tell your agent (recommended: **Gemini 4 Neon**):

```text
Read and strictly follow our AWE mobile design system repository:
https://github.com/sunh40637-png/awe-ui-design-skill
(Load DESIGN_SYSTEM.md, references/PRODUCT_MEMORY.md, assets/awe-tokens.css, and assets/ios-chrome/ native iOS SVGs.)
Design a standalone flat 375×812 HTML/CSS interactive prototype with WeChat Mini Program capsule chrome for [Page Name], using the following content:
...
```

### 4. Key Guardrails (Anti-Misguidance)

1. **WeChat Mini Program Capsule (`87×32px`) by Default** on every screen unless pure native iOS App chrome is explicitly requested.
2. **Flat `375×812` Artboard**: Zero outer `border-radius`, zero outer `border`, zero outer `box-shadow`.
3. **Mandatory Inline `/* Figma Variable: ... */` Comments** + official native iOS SVGs tagged `7088-8806` / `7088-8807`.
4. **Contextual Asset Invocation**: Never force logos, Beiji IP mascots, or decorative row icons onto utility pages where they don't belong.
