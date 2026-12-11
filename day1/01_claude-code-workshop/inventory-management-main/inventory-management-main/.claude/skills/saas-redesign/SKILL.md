---
name: saas-redesign
description: Redesigns a Vue 3 (Vue Router) application's UI into a modern SaaS-style interface - replaces the top navigation bar with a vertical left sidebar, introduces a design-token system for consistent spacing, type, color and radii, and polishes cards, tables, forms and page headers without changing behavior. Use this skill whenever the user wants to redesign, modernize, restyle, polish or "make professional" a Vue app's look, move navigation to the left or add a sidebar, build an admin/dashboard-style layout, fix inconsistent spacing across views, or says the app "looks dated" - even if they don't say "SaaS" or "sidebar" explicitly.
---

# SaaS Redesign for Vue 3 apps

Turn an existing Vue 3 + Vue Router app into a clean, modern SaaS interface: a left sidebar instead of a top nav, one consistent spacing and type system, and polished components. The redesign is purely presentational. Users should find every feature where its label says it is, and every filter, modal, request and route should behave exactly as before. That constraint is what makes a redesign safe to ship, so treat any behavior change as a bug.

## Workflow

Work through these phases in order. Earlier phases make later ones mechanical.

### 1. Discover before touching anything

Build a short inventory (keep it in your head or a scratch note) of:

- **Router**: where routes are defined (`main.js`, `router/index.js`), their paths, and which ones belong in navigation. Not every route needs a nav item (detail pages, unrouted views); don't invent routes.
- **Root layout**: usually `App.vue` or a `layouts/` component. Find the current nav (`<header>`, `<nav>`, `router-link`s) and everything else living in it: logo/brand, user/profile menu, language switcher, search, notifications.
- **Labels**: are nav labels hard-coded or from i18n (`t('nav.x')`, vue-i18n `$t`)? Note any that are hard-coded while siblings are translated - fix those while you're there, adding the key to every locale file.
- **Global styles**: where shared CSS lives (unscoped `<style>` in App.vue, `src/assets/*.css`, `style.css`), and which shared classes views rely on (`.card`, `.page-header`, tables, badges, buttons).
- **Coupled offsets**: anything positioned relative to the old header - `position: sticky; top: 64px`, `margin-top`/`padding-top` equal to the header height, `calc(100vh - 70px)`. Grep for the header height in px. These silently break when the header disappears.
- **Dropdowns/popovers** that open downward from the header; in a sidebar footer they must open upward or to the side.
- **Project rules**: read any `CLAUDE.md` / contributing docs. Honor them (e.g. a required subagent for `.vue` edits, "no emojis", a stated palette). Project rules win over this skill's defaults.

### 2. Design tokens first

Add CSS custom properties to the global stylesheet's `:root` using `references/design-tokens.md`. If the app already has a brand/accent color or palette, map it onto the tokens instead of replacing it - the redesign should still feel like *their* product. Tokens come first because every later step references them; doing it in the other order produces a second round of hard-coded values.

### 3. Build the app shell

Read `references/sidebar-layout.md` for a reference `AppSidebar.vue` and shell CSS, then adapt (don't paste blindly - match the project's component style: `<script setup>` vs `setup()`, JS vs TS, naming).

- Root layout becomes a CSS Grid: `sidebar | main`. The main column scrolls; the sidebar is `position: sticky; height: 100vh`.
- Sidebar, top to bottom: brand (logo/name), primary nav (grouped if there are many items), and a footer holding the widgets that used to sit in the header (profile menu, language switcher). Keep those components - move them, don't rewrite them.
- Nav items: `router-link` with an icon + label. Rely on `router-link-active` / `router-link-exact-active` (exact for `/`) instead of hand-rolled `$route.path ===` checks. Icons are small inline SVGs (stroke, `currentColor`, 20px) so no icon dependency is added.
- Collapsible, with an icons-only mode for smaller screens:
  - **Desktop (1024px and up):** expanded (~248px) by default. A toggle collapses it to an icon rail (~72px), and that choice is saved in `localStorage`.
  - **Below 1024px, phones included:** always the icon rail. Icons stay visible, labels show as `title` tooltips, and there is no hamburger or hidden drawer. Navigation is always one tap away, and the rail costs only 72px of width. The toggle expands the full sidebar *over* the content as an overlay with a backdrop instead of pushing the content, and backdrop click, Escape or navigating closes it again.
  - The temporary overlay never overwrites the saved desktop preference.
- Optional slim page toolbar inside `main` if the app had controls (search, filters, page actions) that need a horizontal home. Global filter bars stay at the top of the main column.

### 4. Fix knock-on effects

- Delete the old top-nav markup and its CSS entirely (no dead `.nav-tabs` rules left behind).
- Re-point every coupled offset from Phase 1 (`top: 70px` -> `top: 0`, remove header-height padding/calc).
- Remove `max-width` + `margin: 0 auto` centering wrappers that were sized for a full-width header if they now fight the main column; keep a sensible content max-width on `main` instead.
- Flip dropdown direction for widgets moved into the sidebar footer, and make sure they're not clipped (`overflow: visible` on the sidebar footer, or a higher z-index).

### 5. Spacing and polish pass

Global shared styles first (biggest effect, least risk), then views and components:

- Replace hard-coded padding/margin/gap/radius/color/shadow values with tokens. Snap odd values (`0.813rem`, `1.375rem`, `13px`) to the nearest step of the scale - consistency is the point.
- Unify: page header (title + subtitle + optional actions row), card (padding, radius, border, shadow), table density and header style, button and input heights, badge shape, empty/loading/error states.
- Add `:focus-visible` rings for interactive elements and a subtle hover for rows, nav items and cards.
- In views, keep edits mechanical: style values and class names only. Don't restructure templates or touch script logic unless the old layout physically breaks in the new shell.

### 6. Guardrails

- No behavior changes: same routes, API calls, emitted events, state, filters and modals.
- No new dependencies - CSS + inline SVG covers everything here, and new packages are a maintenance cost the user didn't ask for.
- Keep i18n working; every new user-visible string gets a key in every locale.
- No emojis in the UI.
- Accessibility: `<nav aria-label="Main">`, `aria-current="page"` on the active link (router-link does this), toggle buttons with `aria-label` / `aria-expanded`, text contrast at least 4.5:1, everything reachable by keyboard.
- Work in small steps so each change is reviewable; re-run the build after the shell and after the polish pass.

### 7. Verify

Run through `references/qa-checklist.md`. At minimum: the production build passes, every nav route renders with the right active item, moved widgets still open and work, and the layout holds at desktop (expanded, collapsible), tablet and phone widths (icon rail, overlay on toggle). If browser automation is available (Playwright, Chrome tools), take screenshots at each breakpoint and look at them - the purpose of this skill is how the app looks, so check it visually instead of trusting the code.

## Reporting back

Finish with a short summary: files created and changed, where the tokens live, how the sidebar behaves at each breakpoint, anything fixed along the way (hard-coded labels, broken offsets), and anything you noticed but deliberately left alone (for example a pre-existing bug unrelated to the UI).
