# AWE Product & Team Design Memory (`PRODUCT_MEMORY.md`)

> Internal team reference loaded automatically on first invocation of `awe-ios-design-system`. Captures AWE / Awehome (集好家全球租) product conventions, default deliverable format, Figma handoff rules, copy tone, and micro-interaction preferences so every agent gets consistent, high-craft outputs without repeating past mistakes.

## 1. Scope & Default Output Rules

- **Product**: **AWE / Awehome (集好家全球租)** — overseas student rental platform (WeChat Mini Program & iOS App) covering UK, AU, US, CA, SG, JP, KR, NZ, and CN student apartments, global search, city picker, roommate matching (`拼室友`), IM advisor chat, free housing request forms, and AI housing assistant (`AI 找房`).
- **Strict Scope Boundary**:
  - Focus strictly on **secondary functional pages, search/picker pages, forms, lists, settings, modals, and IM/AI chat screens**.
  - **Do NOT apply this skill to Level-1 marketing or creative community hero pages.**
- **Default Deliverable (Flat Figma-Ready Artboard)**:
  - Always generate a **standalone, offline-ready HTML/CSS interactive prototype (`375 x 812` logical viewport)** by default.
  - **Zero Outer Mockup Shell**: NEVER put `border-radius`, `border`, or `box-shadow` on `.ios-device` — always render a pure flat `375 x 812` artboard (`border-radius: 0; border: none; box-shadow: none;`) so Figma imports stay clean.
- **Default to WeChat Mini Program Chrome (Mandatory Default)**: Always include the authentic **`87 x 32px` WeChat Mini Program Capsule (`··· | ◎`)** in the top-right of the `44px` navigation bar (unless pure native iOS App chrome is explicitly requested), keeping its safe zone clear (`margin-right: 95px` for adjacent right-side icons) and aligning left-side controls (`<` Back, concise City label) on the exact same `32px` vertical centerline.
- **Contextual Invocation (特殊情况特殊分析，禁止教条堆砌)**:
  - **Logos**: Only use on brand-identity screens (About Us, Contact Us, Login/Splash) — never force onto Settings, City Picker, Search Results, or IM Chat.
  - **IP / Mascot (Beiji 贝吉)**: Only use on AI Finder, onboarding welcomes, or warm empty states — never force onto utility forms or lists.
  - **Row Icons**: Keep Settings/Profile/Form rows text-only by default; use subtle category icons only for mixed-entity search results or notifications.

## 2. Figma Variable Binding & Native iOS Chrome Handoff

- **Master Figma File**: `设计规范_c` (File Key: `K3PpdnqVjZ1AlHTyPLLDCe`).
- **Mandatory Inline `/* Figma Variable: ... */` Comments**:
  - Every `:root` CSS variable MUST carry an inline comment naming the exact Figma Variable path (e.g., `/* Figma Variable: color/text/title */`, `/* Figma Variable: color/other/page_background */`, `/* Figma Variable: spacing 3a */`, `/* Figma Variable: corners-8 */`).
  - Every text class MUST note its official Text Style (`/* F17s */`, `/* F15r */`, etc.) so Figma MCP / Antigravity can bind real Figma Variables 1:1 without guessing.
- **Official Native iOS System Controls**:
  - Replace generic hand-coded iOS Status Bar and Home Indicator markup with AWE's official SVGs (`assets/ios-chrome/iOS 状态栏.svg` and `assets/ios-chrome/唯一底部系统安全区.svg`, color-adjustable via fill/currentColor) AND tag them with native Figma component node IDs:
    - Top iOS Status Bar (`iOS 状态栏.svg`): `data-figma-native-chrome="7088-8806"` (`https://www.figma.com/design/K3PpdnqVjZ1AlHTyPLLDCe/%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83_c?node-id=7088-8806`)
    - Bottom Home Indicator (`唯一底部系统安全区.svg`): `data-figma-native-chrome="7088-8807"` (`https://www.figma.com/design/K3PpdnqVjZ1AlHTyPLLDCe/%E8%AE%BE%E8%AE%A1%E8%A7%84%E8%8C%83_c?node-id=7088-8807`)

## 3. Copy, Tone & Naming Preferences

- **Natural, Tailored, Zero-Noise Copy**:
  - Prefer warm, personal, concise 4-character labels over rigid system phrasing (e.g. **`我的偏好`** instead of `找房需求`).
  - Omit redundant geographic qualifiers in navigation bars when city alone is clear (e.g. **`伦敦`** instead of `伦敦 · 英国`).
  - Match local rental currency and domain conventions automatically (e.g. London weekly rent `£199/周起`, `En-suite`, `Studio`, `50 周+`).
- **Show, Don't Tell (Visual State Cues Over Status Copy)**:
  - Never add noisy text badges (`建议填写`, `已选 3 项`, `当前`, `问 AI →`) when a restrained visual cue communicates the state cleanly:
    - Unfilled preference pill -> subtle **`7px` brand-red unread dot** only; once filled -> dot disappears and the pill calmly returns to standard chip weight.
    - Current conversation in History Sidebar -> soft **`#F2F3F5` rounded background + Semibold `#141518` text** only.
- **Proactive Copy & Punctuation Hygiene**:
  - Fix obvious typos (`用户`→`用于`, `qq.con`→`qq.com`, `Al`→`AI`, `Ensuite`→`En-suite`, `Koreaj`→`Korea`), OCR garble, and half-width Chinese punctuation directly in generated UI.
  - Briefly list all copy adjustments after delivering the screen; if the user moves on without replying, treat as implicitly accepted.

## 4. Core UX & Interaction Standards

- **Onboarding / Preference Sheets**: Dynamic left button (`暂不填写` when empty ↔ `重置` when any selection exists) + `确定`.
- **Mobile AI & IM Chat Ergonomics**:
  - Streaming output with blinking cursor + Stop (`■`) button; progressive centered timestamps (`刚刚`, `HH:mm`, `昨天 HH:mm`, `MM/DD HH:mm`) in SF Pro `tabular-nums`; mutually exclusive 点赞/点踩 + 复制 + 重新生成 toolbar; rich in-chat Apartment & Advisor cards; two-step confirmation modal before starting a new chat over active messages; auto-expanding `<textarea>` (1–4 lines) with **hidden mobile scrollbars**.
- **Visual Craft & Density**:
  - Context-adaptive outer gutters: `10px` (`spacing 2a`) on IM chats, feeds, notifications, and dense forms; `15px` (`spacing 3a`) on airy settings/reading/search pages.
  - Borderless rounded-square avatars (`corners-8`, no `1px` `imag_stroke`); zero top/bottom borders on tinted full-bleed strips.
