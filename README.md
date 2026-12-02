# AWE iOS & WeChat Mini Program UI Design Skill (`awe-ios-design-system`)

> **AWE / Awehome（集好家全球租）内部产品与设计团队专用移动端 UI 设计规范 Skill**  
> **Internal Mobile UI Design System Skill for AWE / Awehome Product & Design Teams**

[中文文档](#-中文文档) · [English Documentation](#-english-documentation) · [在线示例 Examples](#-精选页面示例-examples) · [核心规范 DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md)

---

## 🇨🇳 中文文档

### 1. 项目简介与定位

`awe-ios-design-system` 是为 **AWE / Awehome（集好家全球租）公司内部团队**打造的 AI 辅助 UI 设计规范技能包。它让 AI Agent 能够按照公司统一的设计语言、Figma Variables 与微信小程序/iOS 工程规范，直接输出**可直接预览、可直接对接 Figma MCP 绑定变量**的高质量移动端原型。

> **⚠️ 适用边界（请务必先读）**
> - **✅ 强烈推荐使用**：**二级、三级功能型页面** —— 如设置页、个人资料、全局搜索、城市/条件选择器、搜索结果页、消息列表、IM 聊天详情、AI 找房对话、拼室友/免费找房表单、通知列表、弹窗与抽屉等。
> - **❌ 不建议使用**：**一级营销首页、创意社区发现页、活动专题页、强视觉插画/3D 贴纸氛围页**。一级页面需要高度定制化的创意排版与美术素材，请勿强行套用本功能型规范。

---

### 2. 技术栈与构成（本 Skill 是用什么写的）

本仓库采用 **AI Agent Skill 标准结构 + 轻量 Web/Python 工具链**构建，零构建依赖、开箱即用：

| 模块 | 文件路径 | 技术形式与作用 |
| :--- | :--- | :--- |
| **核心设计规范** | `DESIGN_SYSTEM.md` | Markdown 规范文档：定义 Light Mode、平铺 `375×812` 画板、`F23s–F10s` 字体层级、`5pt` 间距网格与完整 Figma Variables 映射 |
| **团队产品记忆** | `references/PRODUCT_MEMORY.md` | Markdown 偏好记忆文件：Agent 首次调用自动加载，沉淀公司文案语气、视觉优先原则、小程序胶囊与 Figma 交付避坑规则 |
| **CSS 变量表** | `assets/awe-tokens.css` | 原生 CSS Custom Properties：80 个基础色阶 + 69 个语义变量，1:1 对齐 Figma 文件 `设计规范_c` |
| **原生 iOS 控件** | `assets/ios-chrome/` | 官方导出的透明底 SVG（`ios-status-bar.svg` 对应节点 `7088-8806`、`ios-home-indicator.svg` 对应节点 `7088-8807`），支持 `currentColor` 随背景换色 |
| **官方品牌 Logo** | `assets/logos/` | 8 套 Awehome / 集好家官方 RGB 标志（常规色 + 反白版），仅在需要品牌露出时按需调用 |
| **精选示例页面** | `examples/` | 5 个零外部依赖、可直接双击浏览器打开的二级/三级功能页标准 HTML/CSS 原型 |
| **自动化校验脚本** | `scripts/audit_ui.py` | Python 3 静态检查脚本：自动审计生成 HTML 的字号、字重、间距、圆角与 Token 合规性 |

---

### 3. 推荐模型与调用 Agent

为获得最佳的排版审美、交互完整性与 Figma Variables 绑定准确率，公司内部推荐按以下组合调用：

- **首选模型**：**Gemini 4 Neon 系列模型**（对中文移动端细节、交互闭环、CSS 精确布局和 Figma MCP 工具调用表现最稳定）。
- **推荐 Agent / 工作流**：
  1. **Antigravity（搭配 Gemini 4 Neon + Figma MCP）**：适合「直接生成 / 读取 HTML 原型 → 自动写入公司 Figma 文件 `设计规范_c` → 绑定真实 Figma Variables 并替换原生组件实例 `7088-8806` / `7088-8807`」。
  2. **Gemini / Claude Code / Cursor**：适合快速生成和迭代高保真离线 HTML/CSS 交互原型（默认带微信小程序胶囊控件）。

---

### 4. 防误导原则与核心避坑指南（其他 Agent 必读）

本规范沉淀了内部实测中的核心踩坑经验，**所有调用本 Skill 的 Agent 必须遵守，切忌教条套用**：

1. **默认必带微信小程序胶囊控件**：除非需求明确指定「纯原生 iOS App 无小程序控件」，否则所有页面右上角 `44px` 导航栏**默认必须包含 `87×32px` 微信小程序胶囊（`··· | ◎`）**；导航栏右侧若有操作图标，需排在胶囊左侧 `8px` 处避免重叠。
2. **默认输出纯平 `375×812` 画板（禁止手机壳特效）**：输出 HTML/UI 图时，最外层 `.ios-device` 必须为**零外圆角（`border-radius: 0`）、零外描边（`border: none`）、零外投影（`box-shadow: none`）**，防止导入 Figma 产生脏图层。
3. **强制内联 `/* Figma Variable: ... */` 注释**：`:root` 中每一条颜色、间距、圆角变量后必须标注 Figma 精确变量路径（如 `/* Figma Variable: color/text/title */`），每个文本样式标注官方字号名（如 `/* F17s */`），方便 Figma MCP 直接 1:1 绑定。
4. **原生 iOS 系统控件替换标记**：顶部状态栏与底部安全区必须使用 `assets/ios-chrome/` 中的官方 SVG，并打上 `data-figma-native-chrome="7088-8806"` / `"7088-8807"`，写入 Figma 时直接替换为对应原生组件实例。
5. **特殊情况特殊分析（严禁机械堆砌素材）**：
   - **Logo**：仅在「关于我们、联系我们、登录页、品牌页脚」等天然需要品牌露出的页面使用，**禁止**强行塞进设置页、城市选择、搜索结果、聊天详情等功能页。
   - **IP 形象（贝吉 Beiji）**：仅在「AI 找房、新手引导、温情空状态」等需要情绪陪伴的场景调用，**禁止**强行放进常规表单、列表或设置页。
   - **列表前置图标**：设置/资料/表单页默认采用干净纯文字行，不加无意义装饰图标；仅在搜索结果页（区分城市/学校/房源/转租/供应）或通知页等混合实体列表中使用克制的分类图标。

---

### 5. 精选页面示例（Examples）

仓库内精选了 **5 个最典型的二级/三级功能页**作为标准参考（全部纯平 `375×812`、带原生 iOS SVG、带小程序胶囊、带完整 Figma Variable 注释、零外部依赖）：

| 编号 | 示例文件 | 页面类型 | 核心示范模式 |
| :--- | :--- | :--- | :--- |
| 01 | [01-settings.html](./examples/01-settings.html) | 设置页（三级功能页） | Inset Grouped 卡片分组、纯文字行、开关与退出操作 |
| 02 | [02-city-selector.html](./examples/02-city-selector.html) | 选择城市（二级选择器） | 左右双栏国家/城市联动 + 中英文实时检索高亮 |
| 03 | [03-search-results.html](./examples/03-search-results.html) | 搜索结果（二级列表页） | 6 分类标签切换 + 混合实体类型识别 + 等宽房源数 |
| 04 | [04-im-chat-detail.html](./examples/04-im-chat-detail.html) | IM 聊天详情（高频交互页） | `10px` 紧凑边距、表情/扩展抽屉、渐进时间戳、群成员子页 |
| 05 | [05-ai-finder.html](./examples/05-ai-finder.html) | AI 找房对话（复杂交互页） | 流式回复 + 停止生成、偏好抽屉闭环、房源/顾问卡片、二次确认弹窗 |

---

### 6. 公司内部使用方式

#### 方式 A：生成二级/三级页面 HTML 原型
在你的 AI Agent（推荐使用 **Gemini 4 Neon**）中加载本 Skill 后，直接粘贴需求文案即可：
```text
请使用 awe-ios-design-system 规范，帮我设计一个【页面名称，如：我的收藏 / 预约看房表单】页面，包含以下信息：
...
```

#### 方式 B：配合 Antigravity 写入 Figma 并绑定 Variables
先生成带注释的 HTML 原型，再将下面指令发给已接入 Figma MCP 的 Antigravity：
```text
请读取本地参考稿 <你的HTML路径>，在 Figma 文件 K3PpdnqVjZ1AlHTyPLLDCe（目标节点 <node-id>）中生成/改造页面：
1. 最外层 375×812 画板保持纯平，去掉圆角、外描边与外投影；
2. 按 data-figma-native-chrome 标记，将顶部状态栏和底部安全区替换为原生组件实例 7088-8806 和 7088-8807；
3. 按 HTML 中 /* Figma Variable: ... */ 注释与 F23s–F10s 字号注释，1:1 绑定本文件真实 Figma Variables 与 Text Styles。
```

#### 方式 C：本地自动化合规校验
```bash
python3 scripts/audit_ui.py examples/02-city-selector.html
```

---

## 🇬🇧 English Documentation

### 1. Overview & Scope

`awe-ios-design-system` is an internal AI UI design skill built for **AWE / Awehome (`集好家全球租`)** product and design teams. It standardizes standalone HTML/CSS interactive prototypes (`375×812`) and Figma Variable handoffs across WeChat Mini Program and iOS surfaces.

- **✅ Recommended For**: **Level-2 and Level-3 functional screens** — Settings, Profile, Forms, City/Filter Pickers, Global Search, Search Results, Message Lists, IM Chat Detail, AI Finder, Notifications, Modals, and Action Sheets.
- **❌ Not Recommended For**: **Level-1 marketing homepages, creative community hero pages, or bespoke illustration/3D campaign showcases.**

### 2. What It's Built With

- **Skill & Memory Layer**: Structured Markdown rules (`DESIGN_SYSTEM.md`, `references/PRODUCT_MEMORY.md`) auto-loaded by compatible AI agents.
- **Design Token Layer**: `assets/awe-tokens.css` (80 primitive + 69 semantic CSS custom properties mapped 1:1 to Figma file `设计规范_c`, Key `K3PpdnqVjZ1AlHTyPLLDCe`).
- **Official Vector Assets**: Transparent `currentColor` native iOS Chrome SVGs (`assets/ios-chrome/ios-status-bar.svg` → `7088-8806`, `ios-home-indicator.svg` → `7088-8807`), official RGB brand logos (`assets/logos/`), and Phosphor Icons v2.1.1 (`regular` / `fill`).
- **Reference Prototypes & Audit**: 5 zero-dependency HTML prototypes in `examples/` + Python 3 compliance checker (`scripts/audit_ui.py`).

### 3. Recommended Model & Agent Workflow

- **Recommended Model**: **Gemini 4 Neon series** (highest fidelity on Chinese mobile typography, interactive state loops, and Figma Variable binding).
- **Recommended Agents**: **Antigravity** (for direct Figma MCP canvas writing & variable binding) and **Gemini / Claude Code / Cursor** (for rapid standalone HTML prototyping).

### 4. Non-Negotiable Guardrails & Contextual Judgment

1. **WeChat Mini Program Capsule by Default**: Always render the `87×32px` Mini Program capsule (`··· | ◎`) in the top-right of the `44px` nav bar unless pure native iOS App chrome is explicitly requested.
2. **Flat `375×812` Figma-Ready Artboard**: Zero outer `border-radius`, zero outer `border`, and zero outer `box-shadow` on `.ios-device`.
3. **Mandatory Inline Figma Variable Annotations**: Annotate every `:root` token with `/* Figma Variable: <exact-path> */` and tag native iOS chrome with `data-figma-native-chrome="7088-8806"` / `"7088-8807"`.
4. **Contextual Asset Invocation (No Blind Over-Application)**:
   - Use **Awehome Logos** only on brand-identity screens (About Us, Contact Us, Login/Splash) — never force onto utility lists or settings.
   - Use **Beiji IP / Mascot** only on AI Finder, onboarding welcomes, or warm empty states — never force onto standard forms or settings.
   - Keep **Settings / Form rows text-only** by default; use subtle category icons only when disambiguating mixed-entity search results or notification feeds.

### 5. Curated Examples (`examples/`)

- [`01-settings.html`](./examples/01-settings.html) — Inset grouped settings screen
- [`02-city-selector.html`](./examples/02-city-selector.html) — Split-pane country/city picker with live bilingual search
- [`03-search-results.html`](./examples/03-search-results.html) — 6-tab mixed-entity search results list
- [`04-im-chat-detail.html`](./examples/04-im-chat-detail.html) — IM conversation with drawers & member detail sub-page
- [`05-ai-finder.html`](./examples/05-ai-finder.html) — Streaming AI assistant with preference sheet & rich cards

### 6. Quick Validation

```bash
python3 scripts/audit_ui.py examples/01-settings.html
```
