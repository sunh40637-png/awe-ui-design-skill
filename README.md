# AWE iOS & Mini Program UI Design Skill (`awe-ios-design-system`)

Internal design system skill for **AWE / Awehome (集好家全球租)** product teams. Guides AI agents to generate consistent, high-craft mobile UI prototypes in **standalone HTML/CSS** (default, with authentic WeChat Mini Program capsule chrome) and **Figma** specs.

## What's Included

- `DESIGN_SYSTEM.md`: Core design system rules (Light Mode only, `375x812` logical viewport / `750rpx`, PingFang SC + SF Pro with 18 official Text Styles `F23s`–`F10s`, Phosphor Icons `regular` default + `fill` focal anchors, 5pt spacing grid, exact Figma Variables & CSS tokens, official Awehome brand logos, and visual-first UX restraint).
- `references/PRODUCT_MEMORY.md`: Internal AWE product & team preference memory (auto-loaded on first skill invocation — covers default HTML + WeChat Mini Program Capsule output, tailored copy tone, visual state cues, preference sheets, and streaming AI/IM interaction ergonomics).
- `assets/awe-tokens.css`: Ready-to-use CSS custom properties mapped 1:1 to Figma Variables.
- `assets/logos/`: Official Awehome / 集好家 RGB brand logo assets (standard + reversed white variants).
- `references/tokens-primitive.json` & `references/tokens-semantic.json`: Structured Figma Variable catalogs (80 primitive + 69 semantic tokens).
- `scripts/audit_ui.py`: Automated compliance validator for generated HTML/CSS prototypes.

## Quick Validation

```bash
python3 scripts/audit_ui.py path/to/your-page.html
```
