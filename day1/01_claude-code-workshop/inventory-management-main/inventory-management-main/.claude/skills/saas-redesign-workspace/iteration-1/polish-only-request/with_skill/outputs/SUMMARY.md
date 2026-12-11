# SaaS redesign: summary

The task was to make the Vue ops dashboard (`client/`) look like a modern SaaS product and make spacing consistent. I followed the `saas-redesign` skill. The changes are presentational only: routes, API calls, filters, modals, emitted events and script logic are the same as before. `npm run build` passes and `package.json` is unchanged, so no new dependencies.

## App shell (top nav replaced by a left sidebar)
- **New `client/src/components/AppSidebar.vue`**: a dark slate sidebar with:
  - the brand mark, company name and subtitle
  - grouped nav: **Operations** (Overview, Inventory, Orders, Demand Forecast) and **Analytics** (Finance, Reports), each with an inline SVG icon
  - a footer holding the language switcher, the profile menu and a collapse toggle
  - active state via `router-link` active classes, with exact matching for `/`
  - `<nav aria-label>`, plus `aria-label` and `aria-expanded` on the toggles
- **`App.vue`**:
  - the old `.top-nav` markup and CSS are removed
  - the layout is a CSS Grid (`sidebar | main`); content max-width is 1440px
  - collapse state is saved in `localStorage` (`sidebar-collapsed`)
  - Escape closes the mobile drawer
- **Behavior at each width**:
  - Desktop: the sidebar is expanded (248px).
  - 1023px and below: it shows an icon rail (72px) with `title` tooltips, and the toggle can expand it.
  - 767px and below: it becomes an off-canvas drawer, opened from a slim top bar. Backdrop click, Escape or navigating closes it.
- **`ProfileMenu.vue` and `LanguageSwitcher.vue`** were moved, not rewritten. They gained two optional presentational props:
  - `variant="sidebar"`: dark styling, and the menu opens upward.
  - `compact`: avatar or icon only, and the menu opens to the right of the rail.
  - Their events and logic are unchanged, and `aria-expanded` was added.
- **`FilterBar.vue`**:
  - The coupled `top: 70px` offset is fixed: the bar now sticks at `top: 0`, or below the 56px top bar on mobile.
  - It has a translucent white background, matches the content width, uses consistent 32px selects with a custom chevron, and wraps into two columns on mobile.

## Design tokens and spacing consistency
- The tokens live in `App.vue` `:root`. They cover:
  - a 4px spacing scale (`--space-1`...`--space-12`)
  - a type scale and weights
  - slate neutrals that match the CLAUDE.md palette (#0f172a / #64748b / #e2e8f0), with the existing blue as primary
  - status colors, radii, shadows, z-layers and control height
- Shared classes were rebuilt on tokens: `.page-header`, `.card`, `.card-header`, `.stat-card`, tables, `.badge` (every variant kept: success, warning, danger, info, high, medium, low, increasing, decreasing, stable), `.loading`, `.error` and focus rings.
  - Tables now run to the card edges and use a muted uppercase header.
- **Main cause of the spacing drift, now removed**: views redefined shared classes locally with different values.
  - Reports had its own card, table, stat, badge, loading and error styles.
  - Inventory had its own page header and card header, which doubled the card padding.
  - Dashboard had its own page header.
  - Spending had its own table th/td and chart-card margin.
- **Token pass on all view and modal `<style>` blocks**:
  - Padding, margin and gap values were snapped to the scale (for example 0.813rem, 0.625rem and 1.75rem).
  - Font sizes and radii were snapped to tokens, and slate hex colors became variables.
  - Templates and scripts were checked to be byte-identical to the originals.
- **Targeted polish**:
  - Dashboard KPI cards now match stat cards, and section titles are quieter.
  - The chart grid has a uniform 24px gap and stacks on narrower screens.
  - The off-palette purple gradient on the task input and button was replaced with the primary blue.
  - Demand trend cards match the card style.
  - Grids that could overflow at 375px are fixed.

## i18n
- Added `nav.reports`: the Reports nav label was hard-coded in English. Also added the sidebar strings (`mainNavigation`, `groupOperations`, `groupAnalytics`, `expandSidebar`, `collapseSidebar`, `openNavigation`) and `filters.resetAll`, the reset button title that was hard-coded. All are in both `en.js` and `ja.js`.

## Not changed, noted
- The body text of the Reports page (titles, table headers) is still hard-coded in English. This was already the case; I did not translate the page.
- `Backlog.vue` has no route and uses inline styles; I left it alone.
- No browser automation was available (the Playwright MCP was disconnected), so there are no breakpoint screenshots. Check visually at 1440, 1024 and 375px.
