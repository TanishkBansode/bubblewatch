---
name: BubbleWatch
description: Monochrome graphite quantitative research observatory where color is reserved strictly for data and regime states.
colors:
  canvas-obsidian: "#090a0c"
  surface-graphite: "#101216"
  surface-recessed: "#0c0e11"
  surface-hover: "#16191f"
  hairline-subtle: "#1f2329"
  hairline-strong: "#2f353f"
  ink-primary: "#f3f4f6"
  ink-secondary: "#9ca3af"
  ink-faint: "#6b7280"
  chrome-action: "#e5e7eb"
  chrome-action-hover: "#ffffff"
  chrome-on-action: "#090a0c"
  signal-cold: "#38bdf8"
  signal-ok: "#10b981"
  signal-warn: "#f59e0b"
  signal-danger: "#ef4444"
typography:
  display:
    fontFamily: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: "clamp(20px, 2.5vw, 26px)"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: "12px"
    fontWeight: 600
    lineHeight: 1.35
    letterSpacing: "0.08em"
  title:
    fontFamily: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: "13.5px"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.01em"
  body:
    fontFamily: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: "13.5px"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0em"
  mono-metric:
    fontFamily: "'Geist Mono', ui-monospace, Menlo, Monaco, Consolas, monospace"
    fontSize: "22px"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.02em"
    fontFeature: "'tnum' 1"
  label:
    fontFamily: "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
    fontSize: "11.5px"
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: "0.05em"
rounded:
  sm: "4px"
  md: "6px"
  lg: "8px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "20px"
  xl: "24px"
components:
  button-primary:
    backgroundColor: "{colors.chrome-action}"
    textColor: "{colors.chrome-on-action}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "7px 14px"
    height: "36px"
  button-primary-hover:
    backgroundColor: "{colors.chrome-action-hover}"
    textColor: "{colors.chrome-on-action}"
  button-control:
    backgroundColor: "{colors.surface-recessed}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "6px 11px"
    height: "34px"
  button-control-active:
    backgroundColor: "{colors.chrome-action}"
    textColor: "{colors.chrome-on-action}"
  card-container:
    backgroundColor: "{colors.surface-graphite}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  card-inner:
    backgroundColor: "{colors.surface-recessed}"
    rounded: "{rounded.md}"
    padding: "12px 14px"
  input-field:
    backgroundColor: "{colors.surface-recessed}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.body}"
    rounded: "{rounded.sm}"
    padding: "7px 11px"
    height: "36px"
---

# Design System: BubbleWatch

## Overview

**Creative North Star: "The Monochrome Quant Observatory"**

BubbleWatch is an open-source quantitative research desk monitoring AI equity cycles, credit spreads, SEC EDGAR cash-flow strain, econometric bubble tests, and out-of-sample probabilistic risk. Its interface must read like a serious empirical research instrument—calm, flat, monochrome graphite and crisp hairline rules—never a SaaS marketing site or a neon-glowing AI template.

All structural chrome, navigation, interactive controls, and typographic hierarchy live strictly in neutral obsidian, graphite, and ivory-white ink. Chromatic color is withheld from the interface shell so that when color appears—in a regime chip, a threshold breach, an alert callout, or a chart line—it carries immediate analytical meaning.

Every edit follows **Strict Subtraction**: prefer removing clutter, cutting redundant copy, and tightening alignment over adding badges, explanatory paragraphs, or unrequested widgets.

**Key Characteristics:**
- Neutral monochrome graphite surfaces (`#090a0c` → `#101216` → `#0c0e11`) separated by `1px` hairline borders.
- Color strictly reserved for quantitative data series and regime states (`cold`, `ok`, `warn`, `danger`).
- Zero drop shadows, zero glowing blurs, zero decorative gradients.
- Self-hosted `Geist` and `Geist Mono` with `tabular-nums` on every number, date, and table column.
- Terse, factual UX copy with zero promotional filler and zero unrequested features.

## Colors

A strictly neutral dark graphite and high-contrast ink palette, paired with four semantic signal hues used exclusively for empirical data and regime status. *(Legacy `#6366f1` indigo chrome in older CSS is deprecated and must not be used for new or updated UI.)*

### Neutral (UI Chrome, Surfaces & Text)
- **Obsidian Canvas** (`#090a0c`): Root page background (`--bg`). Neutral graphite-black without blue/indigo tint.
- **Graphite Surface** (`#101216`): Primary card and header container background (`--card`).
- **Recessed Cell** (`#0c0e11`): Nested panels, table containers, code blocks, and inactive controls (`--card-inner`).
- **Graphite Hover** (`#16191f`): Subtle surface step for interactive hover states (`--card-hover`).
- **Subtle Hairline** (`#1f2329`): Default `1px` borders, table row rules, and section dividers (`--line`).
- **Strong Hairline** (`#2f353f`): Control borders, sticky table header dividers, and active input frames (`--line-strong`).
- **Primary Ink** (`#f3f4f6`): Headings, primary values, active nav items, and prose (`--fg`).
- **Secondary Ink** (`#9ca3af`): Labels, table headers, captions, and inactive nav links (`--dim`).
- **Faint Ink** (`#6b7280`): Timestamps, footer metadata, and tertiary annotations (`--faint`).
- **Ivory Action** (`#e5e7eb`, hover `#ffffff`, ink `#090a0c`): Primary button fill and pressed control state (`[aria-pressed="true"]`). Replaces purple/indigo accents across all non-data chrome.

### Semantic Data & Regime Signals (Data Only)
- **Cold / Regime Low** (`#38bdf8`, subtle tint `rgba(56, 189, 248, 0.12)`): Calm/subdued regime chips and cool benchmark series.
- **Up / Healthy** (`#10b981`, subtle tint `rgba(16, 185, 129, 0.12)`): Positive skill scores, normal/healthy readings, passing diagnostics.
- **Warn / Elevated** (`#f59e0b`, subtle tint `rgba(245, 158, 11, 0.12)`): Elevated tension states, methodological caveats, and research notice borders.
- **Danger / Hot** (`#ef4444`, subtle tint `rgba(239, 68, 68, 0.12)`): Explosive bubble thresholds (BSADF/LPPLS triggers), stress regimes, and critical disclaimers.

### Named Rules
**The Earned Color Rule.** Chrome never wears chromatic color. Navigation active indicators, focus rings (`#e5e7eb`), primary buttons, tab underlines, and logos stay strictly monochrome. Color is earned solely by market data, regime classifications, and risk alerts.

## Typography

**Display & Body Font:** `'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif` (self-hosted `geist-sans.woff2`)
**Numeric, Code & Telemetry Font:** `'Geist Mono', ui-monospace, Menlo, Monaco, Consolas, monospace` (self-hosted `geist-mono.woff2`)

**Character:** Swiss-precision neo-grotesque paired with a matching geometric monospace. Tight display tracking (`-0.02em`) anchors section headers, while mandatory `tabular-nums` keeps dense econometric tables and live readouts aligned to the pixel.

### Hierarchy
- **Display / Page Title (`h1`)** (`700`, `clamp(20px, 2.5vw, 26px)`, `line-height: 1.2`, `letter-spacing: -0.02em`): Page identity only. Left-aligned, sentence/title case, single color.
- **Section Heading (`h2`)** (`600`, `12px`, `line-height: 1.35`, `letter-spacing: 0.08em`, uppercase, `#9ca3af`): Card section headers. Use sparingly—one per card, no stacked eyebrow + heading pairs.
- **Subheading (`h3`)** (`600`, `13.5px`, `line-height: 1.4`): Sub-panel and summary titles.
- **Body / Prose** (`400`, `13.5px`, `line-height: 1.6`): Explanatory prose on Method, Guide, Plain-English, and Legal pages; constrain reading columns to `65–72ch`.
- **Mono Metric** (`600`–`700`, `22px` KPI / `54px` headline thermometer, `Geist Mono`, `tabular-nums`): All numeric KPIs, dates, p-values, and table numeric columns (`td.num`, `th.num`).
- **Label / Control** (`500`–`600`, `11.5px`–`13px`): Navigation links, tab triggers, buttons, and form labels.

### Named Rules
**The Zero-Fluff Copy Rule.** Labels name what the number or control is in plain quantitative terms. Never pad headings with marketing taglines, fake adjectives, or redundant one-sentence descriptions repeating the card title.

## Layout

- **Container:** Centered `.wrap` with `max-width: 1240px`, body padding `16px 16px 56px`.
- **Rhythm:** `16px`–`20px` vertical gaps between top-level cards; `12px`–`16px` grid gaps inside multi-column sections.
- **Grids:**
  - `.grid`: `repeat(auto-fit, minmax(230px, 1fr))` for homogeneous KPI or gauge cards.
  - `.grid-2`: Two equal `1fr` columns, collapsing cleanly to `1fr` at `max-width: 820px`.
- **Charts:** Wrap every Chart.js canvas in `.chartwrap` with explicit height (`265px` minimum on standard charts) and uncluttered top/bottom margins so axes, legends, and tooltips never collide with adjacent text.
- **Tables:** Always wrap in `.table-wrapper` (`overflow-x: auto; container-type: inline-size`) with sticky `thead th` headers and right-aligned monospace numeric cells.

## Elevation & Depth

**Flat-by-default.** BubbleWatch does not use drop shadows, ambient glows, or frosted-glass `backdrop-filter` chrome for cards or controls.

Depth is communicated strictly through:
1. **Tonal stepping:** `#090a0c` canvas → `#101216` card → `#0c0e11` recessed inner cell.
2. **Hairline borders:** `1px solid #1f2329` at rest, stepping to `#2f353f` on active controls or interactive focus.

### Named Rules
**The Flat-By-Default Rule.** Zero `box-shadow` on cards, gauges, simulators, or bars. The sole exception is the mobile popover menu (`box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65)`) where a floating layer overlaps page content.

## Shapes

Restrained, crisp rectangular geometry:
- **Cards & Containers:** `8px` (`--radius-lg`) — tight enough to feel engineered, never bubbly.
- **Inner Panels & Tables:** `6px` (`--radius`) — nested cleanly inside `8px` cards.
- **Buttons, Inputs & Small Tags:** `4px` (`--radius-sm`) — crisp, tool-like affordances.
- **Data Status Chips:** `4px` subtle rectangular tag (`--radius-sm`) rather than pill badges, keeping status indicators compact and aligned with tabular data.
- **Progress / Thermometer Bars:** Crisp `4px`–`8px` flat track with solid regime-colored fill or discrete segments rather than rainbow multi-stop gradients.

## Components

### Buttons & Controls
Tactile, flat, monochrome controls with instant contrast shift.
- **Primary Action (`.btn-guide`):** Ivory `#e5e7eb` fill, `#090a0c` ink, `4px` radius, `36px` min height, `7px 14px` padding; `#ffffff` on hover.
- **Toggle / Filter Control (`.btn-ctl`):** `#0c0e11` fill, `1px solid #2f353f`, `#9ca3af` text, `4px` radius, `34px` min height. Pressed (`[aria-pressed="true"]`) flips to `#e5e7eb` fill with `#090a0c` ink.
- **Focus State:** `2px solid #e5e7eb` with `outline-offset: 2px` (`:focus-visible`).

### Status Chips (`.chip`)
Compact inline regime indicators.
- **Shape:** `4px` radius, `2px 8px` padding, `11.5px` weight `600`, `1px solid` semantic border.
- **Variants:** Default neutral (`#16191f` / `#2f353f`), `.cold`, `.ok`, `.warn`, `.hot`. Never apply decorative `.primary` purple/indigo chips.

### Cards & Subpanels (`.card`, `.subpanel`)
Flat analytical containers with zero shadows.
- **Card:** `#101216` background, `1px solid #1f2329`, `8px` radius, `20px` padding.
- **Inner Subpanel:** `#0c0e11` background, `1px solid #1f2329`, `6px` radius, `12px 14px` padding.

### Inputs & Selects (`.text-input`)
Recessed monochrome fields.
- **Style:** `#0c0e11` background, `1px solid #2f353f`, `4px` radius, `36px` min height, `7px 11px` padding, `#f3f4f6` text.
- **Focus:** Border shifts to `#e5e7eb` with visible `2px` focus ring.

### Navigation (`.site-header`, `.site-menu`)
Single-row responsive bar that automatically collapses into a native `popover="auto"` menu when links overflow.
- **Logo Mark:** Monochrome geometric dot (`#e5e7eb` with subtle `#1f2329` ring—no glowing halo).
- **Active Link (`[aria-current="page"]`):** `#f3f4f6` text with a crisp `2px solid #e5e7eb` bottom underline (desktop) or `3px solid #e5e7eb` left rule (mobile popover).
- **No decorative badges:** Do not add "NEW", "LIVE", or "BETA" pills inside navigation links.

### Data Tables (`.table-wrapper`)
High-clarity sortable research tables.
- **Header:** Sticky `#13161c`, `10.5px` uppercase `#9ca3af`, `1px solid #2f353f` bottom border, `36px` min click target for sort buttons, `#f3f4f6` on active `[aria-sort]`.
- **Cells:** `8px 10px` padding, `1px solid #1f2329` row rule, hover tint `rgba(255, 255, 255, 0.025)`, numeric columns strictly right-aligned in `Geist Mono` with `tabular-nums`.

## Do's and Don'ts

### Do:
- **Do** run a read-only critique/audit (`impeccable critique` or `web-design-guidelines`) and present a surgical plan *before* editing when given an open-ended request like "make it better".
- **Do** subtract before adding: trim verbose prose, remove redundant labels, and consolidate duplicated styles.
- **Do** keep all non-data UI chrome strictly monochrome (`#090a0c`–`#f3f4f6`), reserving `#38bdf8` / `#10b981` / `#f59e0b` / `#ef4444` exclusively for data series, regime states, and alerts.
- **Do** use `Geist Mono` + `font-variant-numeric: tabular-nums` for every metric, timestamp, p-value, and numeric table column.
- **Do** preserve `prefers-reduced-motion: reduce`, `:focus-visible`, `@media (forced-colors: active)`, and `>= 36px` interactive hit targets.
- **Do** visually verify desktop and mobile screenshots of rendered pages (`web/*.html` or local server) after UI edits.

### Don't:
- **Don't** add unrequested features, widgets, extra KPI cards, tooltips, modals, or "NEW" badges.
- **Don't** write AI text slop: no marketing hype ("AI-powered insights", "institutional-grade clarity"), no filler intros explaining what a chart already shows, and no restated captions.
- **Don't** use `#6366f1` indigo, purple gradients, aurora blurs, glowing halos, `backdrop-filter` glass cards, or decorative `box-shadow`s.
- **Don't** generate generic SaaS tropes: centered hero marketing copy, 3-column icon-topped feature grids, gradient headline text, or `→` arrows appended to links/buttons.
- **Don't** edit Python pipeline/econometric logic when asked to improve UI or copy.
