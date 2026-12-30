# mylecturetime DESIGN.md

> Auto-generated design system — reverse-engineered via static analysis by skillui.
> Frameworks: None detected
> Colors: 20 · Fonts: 1 · Components: 8
> Icon library: not detected · State: not detected
> Primary theme: dark · Dark mode toggle: no · Motion: subtle

## Visual Reference

**Match this design exactly** — study colors, fonts, spacing, and component shapes before writing any UI code.

![mylecturetime Homepage](../screenshots/homepage.png)

---

## 1. Visual Theme & Atmosphere

This is a **dark-themed** interface with a cool tone. Depth is expressed through layered shadows and subtle surface color variation. Typography uses **Roboto** throughout — a clean, modern choice that maintains consistency. Spacing follows a **4px base grid** (compact density), with scale: 2, 4, 6, 8, 10, 12, 14, 16px. Motion is subtle — smooth transitions (150-300ms) ease state changes without drawing attention.

---

## 2. Color Palette & Roles

| Token | Hex | Role | Use |
|---|---|---|---|
| background | `#004d26` | background | Page background, darkest surface |
| theme-color | `#0b3d24` | surface | Card and panel backgrounds |
| text-primary | `#ffffff` | text-primary | Headings and body text |
| text-muted | `#444444` | text-muted | Captions, placeholders, secondary info |
| border | `#1a1a1a` | border | Dividers, card borders, outlines |
| danger | `#fdeadd` | danger | Error states, destructive actions |
| success | `#087044` | success | Success states, positive indicators |
| warning | `#b8860b` | warning | Warning states, caution indicators |
| info | `#111827` | info | Informational highlights |
| unknown | `#eef1ee` | unknown | Palette color |
| unknown | `#6b7280` | unknown | Palette color |
| unknown | `#c2510a` | unknown | Palette color |
| unknown | `#e85d04` | unknown | Palette color |
| unknown | `#111111` | unknown | Palette color |
| unknown | `#d4edda` | unknown | Palette color |
| unknown | `#000000` | unknown | Palette color |
| unknown | `#c9a227` | unknown | Palette color |
| unknown | `#333333` | unknown | Palette color |
| unknown | `#006633` | unknown | Palette color |
| unknown | `#aaaaaa` | unknown | Palette color |


---

## 3. Typography Rules

**Font Stack:**
- **Roboto** — Heading 1, Heading 2, Heading 3, Body, Caption

| Role | Font | Size | Weight |
|---|---|---|---|
| Heading 1 | Roboto | 2.35rem | 700 |
| Heading 2 | Roboto | 36px | 700 |
| Heading 3 | Roboto | 28px | 700 |
| Body | Roboto | .95rem | 400 |
| Caption | Roboto | 1.05rem | 400 |

**Typographic Rules:**
- Use **Roboto** for all text — do not mix font families
- Maintain consistent hierarchy: no more than 3-4 font sizes per screen
- Headings use bold (600-700), body uses regular (400)
- Line height: 1.5 for body text, 1.2 for headings
- Use color and opacity for secondary hierarchy, not additional font sizes


---

## 4. Component Stylings

### Layout (1)

**Footer** — `html`

### Navigation (1)

**Navigation** — `html`

### Data Display (3)

**Card** — `html`
- Variants: `body`, `title`, `dept`, `foot`

**Badge** — `html`

**List** — `html`

### Data Input (2)

**Button** — `html`
- Variants: `noun`

**Input** — `html`
- State: :focus, :placeholder

### Media (1)

**Image** — `html`



---

## 5. Layout Principles

- **Base spacing unit:** 4px
- **Spacing scale:** 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24
- **Border radius:** 8px, 10px, 12px, 14px, 16px, 20px, 22px, 999px
- **Max content width:** 991.98px

**Spacing as Meaning:**
| Spacing | Use |
|---|---|
| 4-8px | Tight: related items within a group |
| 12-16px | Medium: between groups |
| 24-32px | Wide: between sections |
| 48px+ | Vast: major section breaks |


---

## 6. Depth & Elevation

### Raised — cards, buttons, interactive elements

- `0 2px 8px rgba(0,0,0,0.08)`
- `0 0 0 3px rgba(232,93,4,.15)`

### Floating — dropdowns, popovers, modals

- `0 4px 14px rgba(0,0,0,.06)`
- `0 2px 10px rgba(11,61,36,.10)`

### Z-Index Scale

`100`



---

## 7. Animation & Motion

This project uses **subtle motion**. Transitions smooth state changes without demanding attention.

### Motion Guidelines

- Duration: 150-300ms for micro-interactions, 300-500ms for page transitions
- Easing: `ease-out` for enters, `ease-in` for exits
- Always respect `prefers-reduced-motion`


---

## 8. Do's and Don'ts

### Do's

- Use `#004d26` as the primary page background
- Use **Roboto** for all UI text
- Follow the **4px** spacing grid for all margins, padding, and gaps
- Use the defined shadow tokens for elevation — see Section 6
- Use border-radius from the scale: 8px, 10px, 12px, 14px, 16px
- Reuse existing components from Section 4 before creating new ones

### Don'ts

- Don't introduce colors outside this palette — extend the design tokens first
- Don't mix font families — use Roboto consistently
- Don't use arbitrary spacing values — stick to multiples of 4px
- Don't create custom box-shadow values outside the system tokens
- Don't use arbitrary border-radius values — pick from the defined scale
- Don't duplicate component patterns — check Section 4 first
- Don't use backdrop-blur or blur effects

### Anti-Patterns (detected from codebase)

- No blur or backdrop-blur effects
- No zebra striping on tables/lists


---

## 9. Responsive Behavior

| Name | Value | Source |
|---|---|---|
| md | 767.98px | css |
| lg | 900px | css |
| lg | 991.98px | css |

**Approach:** Use `@media (min-width: ...)` queries matching the breakpoints above.


---

## 10. Agent Prompt Guide

Use these as starting points when building new UI:

### Build a Card

```
Background: #0b3d24
Border: 1px solid #1a1a1a
Radius: 16px
Padding: 16px
Font: Roboto
Use shadow tokens from Section 6.
```

### Build a Button

```
Primary: bg var(--accent), text white
Ghost: bg transparent, border #1a1a1a
Padding: 8px 16px
Radius: 16px
Hover: opacity 0.9 or lighter shade
Focus: ring with var(--accent)
```

### Build a Page Layout

```
Background: #004d26
Max-width: 991.98px, centered
Grid: 4px base
Responsive: mobile-first, breakpoints from Section 9
```

### Build a Stats Card

```
Surface: #0b3d24
Label: #444444 (muted, 12px, uppercase)
Value: #ffffff (primary, 24-32px, bold)
Status: use success/warning/danger from Section 2
```

### Build a Form

```
Input bg: #004d26
Input border: 1px solid #1a1a1a
Focus: border-color var(--accent)
Label: #444444 12px
Spacing: 16px between fields
Radius: 16px
```

### General Component

```
1. Read DESIGN.md Sections 2-6 for tokens
2. Colors: only from palette
3. Font: Roboto, type scale from Section 3
4. Spacing: 4px grid
5. Components: match patterns from Section 4
6. Elevation: shadow tokens
```
