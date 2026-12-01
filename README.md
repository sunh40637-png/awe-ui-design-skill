# AWE iOS UI Design Skill (`awe-ios-design-system`)

A standardized design system skill for AI agents generating **AWE (集好家全球租)** iOS mobile UI designs in **Figma** and **HTML/CSS**.

## What's Included

- `SKILL.md`: Complete agent skill specification (Light Mode only, `375x812` iOS viewport, PingFang SC + SF Pro typography, Phosphor Icons `regular`, 5pt spacing grid, exact Figma Variables & CSS tokens, official Awehome brand logos, Apple HIG native controls, and restrained UX principles).
- `assets/awe-tokens.css`: Ready-to-use CSS custom properties mapped 1:1 to Figma Variables.
- `assets/logos/`: Official Awehome / 集好家 RGB brand logo assets (standard + reversed white variants).
- `references/tokens-primitive.json` & `references/tokens-semantic.json`: Structured Figma Variable catalogs (80 primitive + 69 semantic tokens).
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS prototypes.

## Quick Validation

```bash
python3 scripts/audit_ui.py path/to/your-page.html
```
