# AWE iOS Design System (`awe-ios-design-system`)

Standardize every AWE mobile UI screen across Figma design specs and HTML/CSS prototypes using exact Figma Variables, official Text Styles (`F23s` - `F10s`), Phosphor Icons (`regular` default, `fill` for solid focal anchors), official Awehome logos, a 5pt spacing grid, 375x812 iOS layout geometry, PingFang SC + SF Pro typography, and restrained Apple HIG native controls.

## Core Constraints

- **Light Mode Only**: AWE does not support Dark Mode. Never generate `prefers-color-scheme: dark` or dark themes.
- **Default Viewport**: `375 x 812` (iOS logical pt / CSS px; `750rpx` in WeChat Mini Program) with `44px` Status Bar, `44px` Navigation Bar, and `34px` Home Indicator.
- **Typography & Official Text Styles (`F23s` - `F10s`)**:
  - Chinese default `"PingFang SC"`, English & numbers `-apple-system, "SF Pro Text", "SF Pro Display"` with `tabular-nums`.
  - Only **2 font weights** (`400` Regular = `r`, `600` Semibold = `s`) and unified **`line-height: 1.5` (`150%`)**.
  - **`F17s` (`17px / 600 / 150%`) is locked for Page Navigation Titles**. Remaining 17 styles (`F23s`, `F18r/s`, `F16r/s`, `F15r/s`, `F14r/s`, `F13r/s`, `F12r/s`, `F11r/s`, `F10r/s`) are applied contextually by visual hierarchy.
- **Iconography**: Official [Phosphor Icons](https://phosphoricons.com) in **`regular`** weight by default, with **`fill`** used purposefully for solid focal anchors (system badges, notification strip icons, search clear buttons, active Tab Bar). Secondary list pages default to clean text-only rows without decorative leading icons.
- **Brand Logos**: Use official RGB assets in `assets/logos/`. Preserve aspect ratio (`object-fit: contain`), never stretch/distort/split; use `-white` variants strictly on brand-red `#FF304D` or dark `#333333` surfaces.
- **Spacing & Radii**: 5pt base grid (`1, 5, 10, 15, 20, 25, 30, 35px`); allowed radii (`2, 4, 6, 8, 12, 16px`, plus `9999px`/`50%` for circles/pills). Symmetrical `15px` inset separators (`left: 15px; right: 15px`) inside grouped cards.
- **Surface Strategy, Screen Utilization & Visual-First Restraint**:
  - **Context-Adaptive Gutters**: Use `10px` (`spacing 2a`) outer margins on IM chats (`285px` bubble width), feeds, notifications, and dense forms (`355px` cards); reserve `15px` (`spacing 3a`) for airy settings/reading pages.
  - Use **Full-Bleed White Canvas** (`#FFFFFF`) for high-frequency homogeneous lists (Message Lists, Feeds), **Pure White Reading Surface** for editorial guides, and **Inset Grouped Cards** (`#F3F3F5` + `#FFFFFF` `corners-12`) for multi-group settings/forms.
  - **Default Deliverable & WeChat Mini Program Capsule Chrome**: Default to standalone offline-ready `375 x 812` HTML/CSS prototypes with the authentic `87 x 32px` WeChat Mini Program capsule (`··· | ◎`) in the top-right of the `44px` nav bar; align `<`, concise city label (e.g. `伦敦`), and any adjacent `32 x 32px` circular capsule-bordered icon (such as History `8px` left of the capsule) on the exact `32px` centerline.
  - **Show, Don't Tell**: Prefer restrained visual state cues (a `7px` unread/unfilled dot that disappears into normal chip weight once filled; soft `#F2F3F5` active row + semibold text for current conversation) over verbose status text badges (`建议填写`, `已选 3 项`, `当前`).
  - **Complete Loops & Mobile AI/IM Ergonomics**: Preference sheets use dynamic `暂不填写` ↔ `重置` + `确定`; AI chats support streaming output + Stop (`■`) button, progressive timestamps, Like/Dislike/Copy/Regenerate actions, rich Apartment & Advisor cards, two-step new-chat confirmation, and auto-expanding multi-line `<textarea>` (1–4 lines) with hidden mobile scrollbars.
  - **Never add solid `1px` borders (`color/other/imag_stroke`) around avatars**; reserve `imag_stroke` strictly for large white-background listing/cover photos or QR cards.
  - **Never add redundant top/bottom borders** to tinted full-bleed notification strips.
  - **Progressive Timestamps**: Format mobile list dates progressively (`HH:mm` / `昨天` / `星期X` / `MM/DD` / `YY/MM/DD`) with SF Pro `tabular-nums` instead of wide raw `YYYY-MM-DD` strings.
  - Always set `min-height: 0` + `flex-shrink: 0` on scroll container children.
- **Copy Hygiene**: Fix obvious typos, OCR garble, or punctuation errors directly in the UI output, explicitly report adjustments and ask whether any item needs reverting; treat no reply in subsequent turns as default acceptance.

## Files in This Repository

- `references/PRODUCT_MEMORY.md`: Internal AWE product context, default HTML + WeChat Mini Program Capsule output rules, copy tone, and interaction preferences (loaded automatically on first skill invocation).
- `assets/awe-tokens.css`: Complete 1:1 CSS custom properties stylesheet (80 primitive + 69 semantic tokens).
- `assets/logos/`: 8 official Awehome / 集好家 RGB brand logo files.
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS screens.
