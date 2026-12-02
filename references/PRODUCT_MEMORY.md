# AWE Product & Team Design Memory (`PRODUCT_MEMORY.md`)

> Internal team reference loaded automatically on first invocation of `awe-ios-design-system`. Captures AWE / Awehome (集好家全球租) product conventions, default deliverable format, copy tone, and micro-interaction preferences so internal designers get consistent, high-craft outputs without repeating context.

## 1. Product Context & Default Output

- **Product**: **AWE / Awehome (集好家全球租)** — overseas student rental platform (WeChat Mini Program & iOS App) covering UK, AU, US, CA, and SG student apartments, roommate matching (`拼室友`), IM advisor chat, free housing request forms, and AI housing assistant (`AI 找房`).
- **Default Deliverable**:
  - Always generate a **standalone, offline-ready HTML/CSS interactive prototype (`375 x 812` logical viewport)** by default unless the user explicitly asks for Figma specs only.
  - **Default to WeChat Mini Program Chrome**: Always include the authentic **`87 x 32px` WeChat Mini Program Capsule (`··· | ◎`)** in the top-right of the `44px` navigation bar, keeping its safe zone clear and aligning left-side controls (`<` Back, concise City label) and any adjacent circular action button (such as a `32 x 32px` History icon `8px` to the left of the capsule with matching `0.5px` capsule border) on the exact same `32px` vertical centerline.

## 2. Copy, Tone & Naming Preferences

- **Natural, Tailored, Zero-Noise Copy**:
  - Prefer warm, personal, concise 4-character labels over rigid system phrasing (e.g. **`我的偏好`** instead of `找房需求`).
  - Omit redundant geographic qualifiers in navigation bars when city alone is clear (e.g. **`伦敦`** instead of `伦敦 · 英国`).
  - Match local rental currency and domain conventions automatically (e.g. London weekly rent `£199/周起`, `En-suite`, `Studio`, `50 周+`).
- **Show, Don't Tell (Visual State Cues Over Status Copy)**:
  - Never add noisy text badges (`建议填写`, `已选 3 项`, `当前`, `问 AI →`) when a restrained visual cue communicates the state cleanly:
    - Unfilled preference pill -> subtle **`7px` brand-red unread dot** only; once filled -> dot disappears and the pill calmly returns to standard chip weight (never keep heavy dark borders or bold fills competing for attention after completion).
    - Current conversation in History Sidebar -> soft **`#F2F3F5` rounded background + Semibold `#141518` text** only (no extra red dot or `当前` tag).
- **Proactive Copy & Punctuation Hygiene**:
  - Fix obvious typos (`用户`→`用于`, `qq.con`→`qq.com`, `Al`→`AI`, `Ensuite`→`En-suite`), OCR garble, and half-width Chinese punctuation directly in generated UI.
  - Briefly list all copy adjustments after delivering the screen and ask if any item needs reverting; if the user moves on without replying, treat as implicitly accepted.

## 3. Core UX & Interaction Standards

- **Onboarding / Preference Sheets**:
  - Support default-open onboarding sheets that fold cleanly into a bottom-left entry chip.
  - Dynamic left button: **`暂不填写`** when no fields are selected, switching automatically to **`重置`** whenever any selection/input exists so users can clear back to empty and restore the unfilled visual dot.
- **Mobile AI & IM Chat Ergonomics**:
  - **Streaming Output**: Thinking indicator -> chunk/character streaming with blinking cursor -> Send button switches to **Stop (`■`)** while streaming.
  - **Feedback & Timestamps**: Progressive centered timestamps (`刚刚`, `HH:mm`, `昨天 HH:mm`, `MM/DD HH:mm`) in SF Pro `tabular-nums`; restrained post-reply action bar (mutually exclusive **点赞 / 点踩**, **复制**, **重新生成**).
  - **Rich In-Chat Cards**:
    - Apartment Card: cover image, apartment name, street address, star rating + review count, weekly starting price (`#FF304D`), tappable to enter detail.
    - Advisor Card: borderless rounded-square East-Asian advisor avatar, nickname, served student count, star rating, and direct contact CTA.
  - **Safety & Input Polish**: Two-step confirmation modal when clicking `+ 新建对话` over an active conversation with messages; full-width auto-expanding multi-line `<textarea>` (1–4 lines) with **hidden mobile scrollbars** (`scrollbar-width: none` / `::-webkit-scrollbar { display: none }`).
- **Visual Craft & Density**:
  - Context-adaptive outer gutters: `10px` (`spacing 2a`) on IM chats, feeds, notifications, and dense forms; `15px` (`spacing 3a`) on airy settings/reading pages.
  - Borderless rounded-square avatars (`corners-8`, no `1px` `imag_stroke`); zero top/bottom borders on tinted full-bleed strips.
