# AWE iOS Design System (`awe-ios-design-system`)

Standardize every internal AWE / Awehome (`集好家全球租`) **secondary functional** mobile UI screen across Figma design specs and HTML/CSS prototypes using exact Figma Variables, official Text Styles (`F23s` - `F10s`), Phosphor Icons (`regular` default, `fill` for solid focal anchors), official Awehome logos, a 5pt spacing grid, flat `375x812` Figma-ready geometry, PingFang SC + SF Pro typography, and restrained native controls.

## Scope & Figma Handoff Guardrails (Lessons Learned)

- **Secondary Functional Pages Only**: Designed for Search, City Picker, Search Results, Lists, Forms, Settings, Personal Center, Profile, Contact Us, Message Lists, IM Chats, AI Finder, Roommate Finder, Details, and Modals. **Do NOT use for Level-1 marketing or creative community hero pages.**
- **Flat `375 x 812` Artboard (Zero Mockup Shell)**: NEVER add outer `border-radius`, `border`, or `box-shadow` to `.ios-device` — output a pure flat `375 x 812` frame (`border-radius: 0; border: none; box-shadow: none;`).
- **Mandatory Inline `/* Figma Variable: ... */` Comments**: Every `:root` CSS custom property (colors, spacing, radii) MUST include its exact Figma Variable name comment (e.g., `/* Figma Variable: color/text/title */`) and every text selector its official Text Style (`/* F17s */`–`/* F10r */`) so Figma MCP / Antigravity can bind real Figma Variables 1:1.
- **Official Native iOS System Controls**: Use AWE's official SVGs (`assets/ios-chrome/ios-status-bar.svg` / `ios-home-indicator.svg`, tinted via `currentColor`) and tag them with native component node IDs in `设计规范_c` (`K3PpdnqVjZ1AlHTyPLLDCe`):
  - Status Bar: `data-figma-native-chrome="7088-8806"`
  - Home Indicator: `data-figma-native-chrome="7088-8807"`
- **Mandatory Default WeChat Mini Program Capsule (`87 x 32px`, `··· | ◎`)**: Always include the capsule in the top-right of the `44px` nav bar unless pure native iOS App chrome is explicitly requested; keep adjacent right-side action buttons `8px` left of the capsule (`margin-right: 95px`).
- **Contextual Invocation & Anti-Over-Application (特殊情况特殊分析)**:
  - **Brand Logos**: Only place on brand-identity pages (About Us, Contact Us, Login/Splash, Brand Footer) — never force onto utility pages (Settings, City Picker, Search Results, IM Chat).
  - **IP / Mascot (Beiji 贝吉)**: Only invoke on AI Finder, onboarding welcomes, or warm empty states — never force onto standard forms, settings, or lists.
  - **Leading Row Icons**: Default to clean text-only rows on Settings/Profile/Forms; use subtle `28x28` category icons only when disambiguating mixed-entity lists (e.g., Search Results) or notifications.

## Core Constraints

- **Light Mode Only**: AWE does not support Dark Mode. Never generate `prefers-color-scheme: dark` or dark themes.
- **Default Viewport**: Flat `375 x 812` (iOS logical pt / CSS px; `750rpx` in WeChat Mini Program) with `44px` Status Bar, `44px` Navigation Bar, and `34px` Home Indicator.
- **Typography & Official Text Styles (`F23s` - `F10s`)**:
  - Chinese default `"PingFang SC"`, English & numbers `-apple-system, "SF Pro Text", "SF Pro Display"` with `tabular-nums`.
  - Only **2 font weights** (`400` Regular = `r`, `600` Semibold = `s`) and unified **`line-height: 1.5` (`150%`)**.
  - **`F17s` (`17px / 600 / 150%`) is locked for Page Navigation Titles**. Remaining 17 styles (`F23s`, `F18r/s`, `F16r/s`, `F15r/s`, `F14r/s`, `F13r/s`, `F12r/s`, `F11r/s`, `F10r/s`) are applied contextually by visual hierarchy.
- **Iconography (Optical Stroke-Weight Compensation)**: Official [Phosphor Icons](https://phosphoricons.com) across **`regular`**, **`bold`**, and **`fill`**. Never scale `regular` (`1.5px` stroke at `24px`) uniformly down to `11–18px` where strokes thin into sub-pixel hairlines:
  - **`bold` (`ph-bold`)**: Navigation bar arrows & sheet close `×` (`16–18px` → `~1.33–1.5px` stroke, matching `600` Semibold titles and the `1.5px` WeChat capsule), inline button icons (`14–16px`), and small UI/metadata line icons (`12–14px` → `~1.0–1.17px` stroke).
  - **`regular` (`ph`)**: Standard `20–24px` feature and empty-state icons (`~1.25–1.5px` stroke).
  - **`fill` (`ph-fill`)**: Solid focal anchors (system badges, notification strip icons, search clear buttons, active Tab Bar, or optional `11–12px` solid micro-indicators).
- **Brand Logos**: Use official RGB assets in `assets/logos/`. Preserve aspect ratio (`object-fit: contain`), never stretch/distort/split; use `-white` variants strictly on brand-red `#FF304D` or dark `#333333` surfaces.
- **Spacing & Radii**: 5pt base grid (`1, 5, 10, 15, 20, 25, 30, 35px`); allowed radii (`2, 4, 6, 8, 12, 16px`, plus `9999px`/`50%` for circles/pills). Symmetrical `15px` inset separators (`left: 15px; right: 15px`) inside grouped cards.
- **Surface Strategy, Screen Utilization & Visual-First Restraint**:
  - **Context-Adaptive Gutters**: Use `10px` (`spacing 2a`) outer margins on IM chats (`285px` bubble width), feeds, notifications, and dense forms (`355px` cards); reserve `15px` (`spacing 3a`) for airy settings/reading/search pages.
  - **Default Deliverable & WeChat Mini Program Capsule Chrome**: Default to standalone offline-ready flat `375 x 812` HTML/CSS prototypes with the authentic `87 x 32px` WeChat Mini Program capsule (`··· | ◎`) in the top-right of the `44px` nav bar.
  - **Show, Don't Tell**: Prefer restrained visual state cues (`7px` unread/unfilled dot; soft `#F2F3F5` active row + semibold text) over verbose status text badges (`建议填写`, `已选 3 项`, `当前`).
  - **Complete Loops & Mobile AI/IM Ergonomics**: Dynamic `暂不填写` ↔ `重置` + `确定`; streaming AI output + Stop (`■`) button; progressive timestamps; Like/Dislike/Copy/Regenerate; rich Apartment & Advisor cards; two-step new-chat confirmation; auto-expanding `<textarea>` with hidden mobile scrollbars.
  - **Zero Double-Encoding**: Never add `1px` borders around avatars; never add top/bottom strokes to tinted full-bleed notification strips; always set `min-height: 0` + `flex-shrink: 0` on scroll container children.
- **Copy Hygiene**: Fix obvious typos, OCR garble, or punctuation errors directly in the UI output and report adjustments after delivery.

## Files in This Repository

- `references/PRODUCT_MEMORY.md`: Internal AWE product context, flat Figma-ready output rules, native iOS chrome node mappings, copy tone, and interaction preferences.
- `assets/awe-tokens.css`: Complete 1:1 CSS custom properties stylesheet (80 primitive + 69 semantic tokens).
- `assets/logos/`: 8 official Awehome / 集好家 RGB brand logo files.
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS screens.
