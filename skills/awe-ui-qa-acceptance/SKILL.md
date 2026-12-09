---
name: awe-ui-qa-acceptance
description: Perform design-to-dev UI acceptance and visual/code QA for AWE / Awehome (集好家全球租) after frontend engineers or coding agents convert finalized interactive HTML prototypes into WeChat Mini Program (native WXML/WXSS) or App (Flutter with ScreenUtil) implementations. Use whenever the user asks for UI acceptance, UI QA, design fidelity review, pixel/token audit, comparing converted Mini Program or App code/screenshots against an AWE HTML prototype, or says "UI验收", "走查", "还原度检查", "验收页面", "对比设计稿", or "检查前端转出来的页面".
---
# AWE UI QA & Acceptance (`awe-ui-qa-acceptance`)

Complementary acceptance skill to `awe-ios-design-system`. Audits frontend implementations — **WeChat Mini Program (native `WXML/WXSS`)** or **App (`Flutter` + `flutter_screenutil`)** — converted from finalized interactive AWE HTML prototypes, catching visual drift, token mismatches, legacy style pollution, missing interactive states, and HTML-to-platform translation bugs before release.

## When to Use

- A frontend engineer or coding agent has converted a finalized AWE HTML prototype into **WeChat Mini Program (`WXML/WXSS`)** or **Flutter (`Dart`)** code and needs UI acceptance.
- The user provides simulator/device screenshots or converted source code alongside the reference HTML file for fidelity comparison.
- A designer or PM wants a structured P0/P1/P2 acceptance report with copy-pasteable fix instructions for the frontend coding agent.

## Workflow

### Step 1: Lock Target Page, Interactive State, and Platform

Because AWE HTML prototypes are interactive (containing multiple tabs, modals, drawers, empty states, sub-pages, and role toggles), never start auditing blindly.

1. Confirm the exact **reference HTML file** and **target page / state(s)** in scope for this delivery (for example: default tab vs. switched tab, modal open vs. closed, search results vs. empty state, internal advisor view vs. normal user view).
2. Confirm the **target platform** and unit scale:
   - **WeChat Mini Program (Native `WXML / WXSS`, `750rpx` canvas)**: `1px` in the `375x812` HTML prototype maps strictly to `2rpx` (`1:2`).
   - **App (`Flutter` + `flutter_screenutil`, `375` design width)**: `1px` in the HTML prototype maps `1:1` using `.w` scaling (e.g., `15px` -> `15.w`).
3. If the engineer submitted code or screenshots without specifying which sub-page or state was implemented, ask one concise clarifying question before grading.

### Step 2: Run the 6-Dimension Acceptance Audit

Inspect the provided code and/or screenshots across all 6 dimensions against the finalized HTML prototype, `DESIGN_SYSTEM.md`, and `references/PLATFORM_ADAPTERS.md`.

#### 1. Layout, 5pt Spacing Grid, and Safe-Area Chrome

- **Strict 5pt Spacing Grid**: Verify all margins, paddings, and gaps map to `1, 5, 10, 15, 20, 25, 30, 35` (`2, 10, 20, 30, 40, 50, 60, 70rpx` in Mini Program; `1.w, 5.w, 10.w, 15.w, 20.w, 25.w, 30.w, 35.w` in Flutter). Flag invented spacing values (`4, 6, 8, 12` or `8, 12, 16, 24rpx`).
- **Allowed Radii**: Verify corners match `2, 4, 6, 8, 12, 16` (`4, 8, 12, 16, 24, 32rpx` / `.w` / `.r`) or full pill (`9999px` / `50%`).
- **Platform Chrome & Safe Areas**: Verify WeChat Mini Program top-right capsule (`87x32pt` / `174x64rpx`) has zero overlap with nav bar buttons (using `wx.getMenuButtonBoundingClientRect()` dynamically rather than hardcoded pixels). Verify bottom bars respect real device safe areas (`env(safe-area-inset-bottom)` / Flutter `SafeArea`) rather than shipping hardcoded static `7088-8806` / `7088-8807` SVGs or `.mp-capsule` mockups from the HTML file.
- **Zero Preview-Shell Bleed**: Confirm the engineer stripped HTML preview wrappers (desktop `#E5E7EB` backdrop, `20px` outer body padding, `.ios-device` fixed `375x812` box, and any outside-artboard preview switcher bar such as `.preview-role-bar`).

#### 2. Color Tokens, Legacy Token Isolation, and Light-Mode Lock

- Verify exact brand and neutral tokens (`#FF304D` brand, `#333333` title/primary, `#666666` secondary, `#999999` explain, `#F3F3F5` page bg, `#FFFFFF` card white, `#F5F5F5` nested subtle surface, `#E6E6E6` hairline divider, `#FFE5E7` brand soft fill).
- **Mini Program Legacy Token Guard**: Confirm WXSS uses the **new Figma token set** in `style.wxss` (`--color-*`, `--spacing-*`, `--corners-*`, `.F10r~.F23s`) and does **NOT** accidentally use legacy top-of-file tokens (`--awe--color--brand--4: #e54750`, 4pt `--awe--space--size--*`, `.O1/.B1/.C1`).
- Confirm **Light Mode only**: no unintended dark-mode color inversion when the device is in system Dark Mode.
- Confirm **zero double-encoding**: no `1px` borders around avatars, no top/bottom strokes on tinted full-bleed strips.

#### 3. Typography (`F23s-F10s`) and Numeric Alignment

- Verify only two weights are used: `400` (Regular) and `600` (Semibold). Flag `500` (Medium) or `700` (Bold) unless inherited from a verified platform class.
- Verify unified `line-height: 1.5` (`150%`) and `F17s` (`17.w` / `34rpx`, Semibold) on page navigation titles.
- **Mini Program `px` vs `rpx` Drift Check**: Flag accidental usage of `style.wxss` classes that still contain raw `px` (`.F10s`, `.F15s`, `.F15r`, `.F16r`, `.F18r`) where responsive `rpx` is expected.
- Verify `tabular-nums` / `FontFeature.tabularFigures()` on prices, counts, ratings, and timestamps.

#### 4. Icons, Media, and Platform-Specific Translation Traps

- **Icons**: Confirm Phosphor Icons (`regular` default, `fill` for focal anchors) were converted into local SVG/iconfont/PNG/pure-WXSS assets. Flag external CDN font links (`cdn.jsdelivr.net/...`) in production code.
- **Mini Program `app.wxss` Pollution Checks**:
  - Check every `<image>` icon/avatar has explicit `width`/`height` (otherwise `app.wxss` `image { width: 100%; height: 100%; }` stretches it).
  - Check every `<input>` explicitly overrides `app.wxss` global `input` / `input:focus` rules (`height: 88rpx`, `#cad` focus background).
  - Check padded `<view>` containers declare `box-sizing: border-box`.
  - Check modal overlays include `catchtouchmove="noop"` to prevent background scroll-through.
- **Images & Scrollbars**: Confirm `aspectFill` / `BoxFit.cover` prevents distortion, single-photo items in multi-photo galleries stay fixed-size instead of stretching full-width, and scrollbars are hidden (`<scroll-view enhanced show-scrollbar="{{false}}">`).

#### 5. Interactive States, Edge States, and Role-Gated Visibility

- Verify all in-scope interactive states from the HTML prototype exist in code: active/pressed feedback (`hover-class` / `InkWell`), tab switching, live search filtering + keyword highlight + clear button + empty state, modal/drawer open/close + backdrop tap, dynamic action loops (`暂不填写 <-> 重置`), and single-line/multi-line ellipsis truncation.
- **Permission / Role Gating**: Where the prototype specifies internal-only UI (such as advisor-only material quality tabs `普通素材 | 优质素材`), verify the production code strictly gates it behind real employee/advisor role checks so normal users never see it.

#### 6. Copy and Punctuation Fidelity

- Verify Chinese/English copy, full-width Chinese punctuation, currency symbols, and units match the finalized HTML prototype with zero typos or clipped labels.

### Step 3: Grade Findings and Issue Verdict

Classify every finding by severity:

- **P0 (Blocker - 必须打回修复)**: Wrong page or state implemented, layout broken or clipped, capsule overlap, HTML preview shell or outside-artboard switcher shipped to production, internal advisor-only UI leaked to normal users, broken icons/images (or `app.wxss` `image`/`input` blowout), Dark Mode inversion bug.
- **P1 (Major - 上线前需修复)**: Wrong semantic color or legacy `--awe--*` (`#e54750` / 4pt) token used, non-5pt spacing drift (`>= 3pt` / `6rpx`), wrong font weight (`500`/`700`), `px`/`rpx` unit mismatch in Mini Program, missing interactive/empty/pressed state, visible scrollbars, hardcoded static iOS chrome SVGs instead of native safe areas.
- **P2 (Minor - 建议优化)**: `1-2pt` micro-alignment polish, missing `tabular-nums`, subtle hairline or transition polish.

Assign one clear overall verdict:

- **不通过**: Any P0 issue exists.
- **有条件通过**: Zero P0 issues, one or more P1/P2 issues to fix before release.
- **通过验收**: Zero P0 and zero P1 issues.

### Step 4: Output the Actionable Acceptance Report

Present the report concisely in Chinese (unless requested in English) with:

1. **验收结论与范围**: Verdict, target HTML file, locked page/state(s), target platform (`原生小程序 WXML/WXSS` or `Flutter ScreenUtil`), and issue counts (`P0 / P1 / P2`).
2. **问题清单表**: Markdown table with columns `编号 | 严重度 | 维度 | 实装现状 vs HTML 设计稿 | 修复建议（精确值/代码）`.
3. **给前端 Agent 的一键修复指令**: A short, copy-pasteable prompt block bundling all P0/P1 fixes so the frontend engineer can paste it straight back to their coding agent for immediate remediation.

## Gotchas

- Never audit a converted screen without first confirming which interactive state or sub-page of the HTML prototype it represents.
- Never demand pixel-identical hardcoded iOS status bar (`7088-8806`), home indicator (`7088-8807`), or `.mp-capsule` SVGs in production Mini Program or Flutter code; production code must use real platform safe-area APIs and native navigation chrome.
- Always check whether the frontend coding agent blindly copied HTML preview scaffolding (desktop gray backdrop, fixed `375x812` wrapper, external CDN Phosphor CSS, or outside-artboard role toggles) into production files.
