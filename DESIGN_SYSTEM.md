# AWE iOS Design System (`awe-ios-design-system`)

Standardize every AWE mobile UI screen across Figma design specs and HTML/CSS prototypes using exact Figma Variables, official Text Styles (`F23s` - `F10s`), Phosphor Icons (`regular`), official Awehome logos, a 5pt spacing grid, 375x812 iOS layout geometry, PingFang SC + SF Pro typography, and restrained Apple HIG native controls.

## Core Constraints

- **Light Mode Only**: AWE does not support Dark Mode. Never generate `prefers-color-scheme: dark` or dark themes.
- **Default Viewport**: `375 x 812` (iOS logical pt / CSS px; `750rpx` in WeChat Mini Program) with `44px` Status Bar, `44px` Navigation Bar, and `34px` Home Indicator.
- **Typography & Official Text Styles (`F23s` - `F10s`)**:
  - Chinese default `"PingFang SC"`, English & numbers `-apple-system, "SF Pro Text", "SF Pro Display"` with `tabular-nums`.
  - Only **2 font weights** (`400` Regular = `r`, `600` Semibold = `s`) and unified **`line-height: 1.5` (`150%`)**.
  - **`F17s` (`17px / 600 / 150%`) is locked for Page Navigation Titles**. Remaining 17 styles (`F23s`, `F18r/s`, `F16r/s`, `F15r/s`, `F14r/s`, `F13r/s`, `F12r/s`, `F11r/s`, `F10r/s`) are applied contextually by visual hierarchy.
- **Iconography**: Official [Phosphor Icons](https://phosphoricons.com) in **`regular`** weight (`@phosphor-icons/web`). Secondary list pages (Settings, Profile, Contact Us) default to clean text-only rows without decorative leading icons.
- **Brand Logos**: Use official RGB assets in `assets/logos/` (`logo-mark.png`, `logo-combo-horizontal.png`, etc.). Preserve aspect ratio (`object-fit: contain`), never stretch/distort/split; use `-white` variants strictly on brand-red `#FF304D` or dark `#333333` surfaces.
- **Spacing & Radii**: 5pt base grid (`1, 5, 10, 15, 20, 25, 30, 35px`); allowed radii (`2, 4, 6, 8, 12, 16px`, plus `9999px`/`50%` for circles/pills). Symmetrical `15px` inset separators (`left: 15px; right: 15px`) inside grouped cards.
- **Restrained UX & Copy Hygiene**:
  - Group logically, never invent unrequested progress bars or duplicate banners, choose controls by interaction frequency, and always set `min-height: 0` + `flex-shrink: 0` on scroll container children.
  - When user-provided copy contains typos, OCR garble, or punctuation errors, proactively fix them in the UI output, explicitly report the changes made, and ask whether any item needs individual adjustment. If the user does not reply in later turns, treat the copy adjustments as accepted by default.

## Files in This Repository

- `assets/awe-tokens.css`: Complete 1:1 CSS custom properties stylesheet (80 primitive + 69 semantic tokens).
- `assets/logos/`: 8 official Awehome / 集好家 RGB brand logo files.
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS screens.
