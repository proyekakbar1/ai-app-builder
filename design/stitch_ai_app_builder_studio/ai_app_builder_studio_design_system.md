---
name: "AI App Builder Studio"
description: "Dark-first SaaS design system with deep navy surfaces, electric blue and violet accents, and crisp technical typography."
---

## Overview

AI App Builder Studio is a modern, high-precision software development workspace designed for builders, entrepreneurs, and engineering teams creating web apps, APIs, and Android applications from natural language. The interface pairs a deep navy canvas with high-contrast electric blue and violet accents, restrained rounded containers, and subtle hairline borders to keep the focus on code, prompts, and live build status.

## Colors

The palette is anchored in deep navy surfaces (`#0D1322` base, `#080E1D` recessed panels, `#151B2B` and `#191F2F` elevated cards) paired with electric blue (`#2563EB` container, `#B4C5FF` accent text) for primary actions and violet (`#6001D1` container, `#D2BBFF` accent text) for AI-assisted workflows. Status hues (`success`, `warning`, `error`) are reserved strictly for build, deployment, and validation states.

```yaml
colors:
  primary: "#B4C5FF"
  on-primary: "#002A78"
  primary-container: "#2563EB"
  on-primary-container: "#EEEFFF"
  secondary: "#D2BBFF"
  on-secondary: "#3F008E"
  secondary-container: "#6001D1"
  on-secondary-container: "#C9AEFF"
  tertiary: "#FFB596"
  on-tertiary: "#581E00"
  tertiary-container: "#BC4800"
  on-tertiary-container: "#FFEDE6"
  error: "#FFB3AD"
  on-error: "#68000A"
  error-container: "#930013"
  on-error-container: "#FFDAD7"
  background: "#0D1322"
  on-background: "#DDE2F8"
  surface: "#0D1322"
  surface-dim: "#0D1322"
  surface-bright: "#33394A"
  surface-container-lowest: "#080E1D"
  surface-container-low: "#151B2B"
  surface-container: "#191F2F"
  surface-container-high: "#242A3A"
  surface-container-highest: "#2F3445"
  on-surface: "#DDE2F8"
  surface-variant: "#434655"
  on-surface-variant: "#C3C6D7"
  outline: "#8D90A0"
  outline-variant: "#434655"
  inverse-surface: "#DDE2F8"
  inverse-on-surface: "#2A3040"
  inverse-primary: "#0053DB"
  shadow: "#000000"
  scrim: "#000000"
  success: "#4EDEA3"
  on-success: "#003824"
  success-container: "#005236"
  on-success-container: "#6FFBBE"
  warning: "#FFB95F"
  on-warning: "#472A00"
  warning-container: "#653E00"
  on-warning-container: "#FFDDB8"
```

## Typography

**Wix Madefor Display** brings geometric clarity to page titles and section headings, **Instrument Sans** delivers crisp legibility across dense SaaS controls and mobile cards, and **Source Code Pro** provides clean alignment for code editors, terminal logs, and API endpoints.

```yaml
typography:
  display-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Wix Madefor Display"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Wix Madefor Display"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Wix Madefor Display"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.15px
  headline-sm:
    fontFamily: "Wix Madefor Display"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.25px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.3px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop views use a collapsible left navigation rail (`240px` expanded, `72px` collapsed) alongside a fluid main workspace (`1280px+`) built on an 8px spacing grid with 4px micro-steps. Mobile views (`390px`) collapse navigation into a compact top bar and a fixed bottom navigation dock with 48px touch targets.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 40px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy is established through tonal layering (`surface` -> `surface-container-low` -> `surface-container` -> `surface-container-high`) and crisp 1px `outline-variant` borders rather than heavy drop shadows or glassmorphism. Recessed code editors, terminal logs, and prompt inputs sit on `surface-container-lowest` (`#080E1D`).

## Shapes

Cards, panels, and editors use moderate rounded corners (`12px` for cards, `8px` for buttons and inputs, `9999px` for status pills and avatars) to feel engineered yet approachable.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 20px
  full: 9999px
```

## Motion & Micro-interaction

Transitions are crisp and functional: interactive hover/focus states complete in 120ms, while drawer and panel reveals take 220ms with an ease-out curve. Avoid decorative looping animations; reserve motion for active build spinners and progress bars.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

Copy is direct, technical, and action-oriented in sentence case ("Generate Application", "Sync to GitHub", "Download APK"). Avoid marketing superlatives. Error states explain the exact failure and offer a single clear recovery action; empty states pair a concise explanation with a primary creation CTA.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Modal** → `@components/modal.html` — `modal-standard`, `modal-alert`, `modal-drawer`
