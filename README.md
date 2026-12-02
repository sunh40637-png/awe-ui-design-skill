# AWE iOS & Mini Program UI Design Skill (`awe-ios-design-system`)

Internal design system skill for **AWE / Awehome (集好家全球租)** product teams. Guides AI agents to generate consistent, Figma-ready **secondary functional** mobile UI prototypes in **standalone HTML/CSS** (default, flat `375x812` artboard with authentic WeChat Mini Program capsule chrome) and **Figma** specs.

> **Scope Boundary**: Use strictly for secondary functional pages (Search, City Picker, Search Results, Lists, Forms, Settings, Personal Center, Profile, Contact Us, Message Lists, IM Chats, AI Finder, Roommate Finder, Details, and Modals). **Do NOT use for Level-1 marketing or creative community hero pages.**

## Key Handoff Rules (Preventing Common Agent Mistakes)

1. **Flat `375 × 812` Artboard Only**: Never add outer `border-radius`, `border`, or `box-shadow` to `.ios-device` — keeps Figma imports clean with zero mockup-shell layers.
2. **Mandatory Inline `/* Figma Variable: ... */` Comments**: Every `:root` CSS variable (colors, spacing, radii) must annotate its exact Figma Variable path (e.g., `/* Figma Variable: color/text/title */`) and every text class its official Text Style (`F23s`–`F10s`) so Figma MCP / Antigravity can bind real Figma Variables 1:1.
3. **Official Native iOS Chrome SVGs & Figma Nodes**: Always use the official SVGs in `assets/ios-chrome/` (color-adjustable via `currentColor`) and tag them with native component node IDs in `设计规范_c` (`K3PpdnqVjZ1AlHTyPLLDCe`):
   - Top iOS Status Bar (`assets/ios-chrome/ios-status-bar.svg`): `data-figma-native-chrome="7088-8806"`
   - Bottom Home Indicator (`assets/ios-chrome/ios-home-indicator.svg`): `data-figma-native-chrome="7088-8807"`

## What's Included

- `DESIGN_SYSTEM.md`: Core design system rules (Light Mode only, flat `375x812` viewport / `750rpx`, PingFang SC + SF Pro with 18 official Text Styles `F23s`–`F10s`, Phosphor Icons `regular` default + `fill` focal anchors, 5pt spacing grid, exact Figma Variables & CSS tokens, official Awehome brand logos, and visual-first UX restraint).
- `references/PRODUCT_MEMORY.md`: Internal AWE product & team preference memory (auto-loaded on first skill invocation — covers flat Figma-ready HTML output, Figma Variable annotation rules, native iOS chrome nodes, tailored copy tone, visual state cues, preference sheets, and streaming AI/IM interaction ergonomics).
- `assets/awe-tokens.css`: Ready-to-use CSS custom properties mapped 1:1 to Figma Variables.
- `assets/ios-chrome/`: Official native iOS Status Bar (`ios-status-bar.svg`, node `7088-8806`) and Bottom Home Indicator (`ios-home-indicator.svg`, node `7088-8807`) SVGs.
- `assets/logos/`: Official Awehome / 集好家 RGB brand logo assets (standard + reversed white variants).
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS prototypes.

## Quick Validation

```bash
python3 scripts/audit_ui.py path/to/your-page.html
```
