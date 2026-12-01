# AWE iOS Design System (`awe-ios-design-system`)

Standardize every AWE mobile UI screen across Figma design specs and HTML/CSS prototypes using exact Figma Variables, Phosphor Icons (`regular`), official Awehome logos, a 5pt spacing grid, 375x812 iOS layout geometry, PingFang SC + SF Pro typography, and restrained Apple HIG native controls.

## Core Constraints

- **Light Mode Only**: AWE does not support Dark Mode. Never generate `prefers-color-scheme: dark` or dark themes.
- **Default Viewport**: `375 x 812` (iOS logical pt / CSS px) with `44px` Status Bar, `44px` Navigation Bar, and `34px` Home Indicator.
- **Typography**: Chinese default `"PingFang SC"`, English & numbers `-apple-system, "SF Pro Text", "SF Pro Display"` with `tabular-nums`.
- **Iconography**: Official [Phosphor Icons](https://phosphoricons.com) in **`regular`** weight (`@phosphor-icons/web`). Secondary list pages (Settings, Profile, Contact Us) default to clean text-only rows without decorative leading icons.
- **Brand Logos**: Use official RGB assets in `assets/logos/` (`logo-mark.png`, `logo-combo-horizontal.png`, etc.). Preserve aspect ratio (`object-fit: contain`), never stretch/distort/split; use `-white` variants strictly on brand-red `#FF304D` or dark `#333333` surfaces.
- **Spacing & Radii**: 5pt base grid (`1, 5, 10, 15, 20, 25, 30, 35px`); allowed radii (`2, 4, 6, 8, 12, 16px`, plus `9999px`/`50%` for circles/pills). Symmetrical `15px` inset separators (`left: 15px; right: 15px`) inside grouped cards.
- **Restrained UX**: Group logically, never invent unrequested progress bars or duplicate banners, choose controls by interaction frequency, and always set `min-height: 0` + `flex-shrink: 0` on scroll container children.

## Files in This Repository

- `assets/awe-tokens.css`: Complete 1:1 CSS custom properties stylesheet (80 primitive + 69 semantic tokens).
- `assets/logos/`: 8 official Awehome / 集好家 RGB brand logo files.
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS screens.
