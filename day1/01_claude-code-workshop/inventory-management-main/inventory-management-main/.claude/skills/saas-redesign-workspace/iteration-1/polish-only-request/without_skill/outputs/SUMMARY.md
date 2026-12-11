# Summary: Ops dashboard polish (without skill)

Goal: make the Vue client look like a modern SaaS product and make spacing consistent across pages. This is a visual-only change. Routes, data flow, filters and component logic are untouched. The layout keeps its top navigation (no structural redesign).

## Design tokens (client/src/App.vue)
- Added a `:root` token set: a 4px-based spacing scale (`--space-1` to `--space-12`), layout rhythm tokens (`--page-padding-x/y`, `--section-gap`, `--grid-gap`, `--card-padding`, `--header-height`, `--content-max-width`), a type scale, slate neutrals, status colors, radii, shadows and a focus ring.
- Rewrote every global style (page header, section title, stat cards, cards, tables, badges, loading/error/empty states) to use these tokens.
- Every page now uses the same spacing: 32px page padding, 32px under the page header, 24px between sections and between cards in a grid, 24px inside cards.
- Tables placed directly in a card now run edge to edge with an even 24px inset. Badges are now pill-shaped with soft tinted borders, and numbers use tabular figures.
- Responsive: under 900px, padding and gaps shrink using the same tokens.

## Header and filters
- The top bar is now 64px, frosted white, with a brand mark. Nav tabs are quieter, and the active tab is shown with a neutral pill.
- FilterBar: white surface, custom select chevrons, 32px controls, a matching reset button, and its sticky offset now uses `--header-height`.
- LanguageSwitcher and ProfileMenu buttons are now 36px tall to line up with the rest of the header.

## Per-view cleanup (removing conflicting local overrides)
- **Inventory**: removed the local page-header, card-header, card-title and loading/error overrides that made this page look different. The search box is restyled with tokens.
- **Reports**: removed its own `.card`, `.stat-card`, `.badge`, table, loading and error styles (different radius, shadow and padding). It now inherits the shared ones. The bar chart is flat primary, with no gradient.
- **Dashboard**: removed the page-header override and dead CSS (unused task, line-chart and donut styles). KPI cards now match stat cards. Removed the double padding in chart cards, and grid gaps are now consistent. Health metrics are shown as tiles. PO buttons are primary/secondary.
- **Spending**: replaced 1.5rem, 1.75rem and 2rem gaps with tokens. Removed the double margins in grids. The 4px colored left borders are replaced by small color keys that match the chart legend. The transactions table is edge to edge and uses the shared table styles.
- **Demand**: trend cards now use the same card padding, radius, shadow and grid gap as other cards (the thick left borders are removed).
- **Orders / Backlog**: tokenized colors and spacing. In Backlog, the inline-styled empty state became `.empty-state` and its check-mark glyph was dropped, following the no-emoji/glyph UI rule.
- **Modals**: header, body and footer padding is now consistent across all modals (it was a mix of 1.5rem and 2rem), and the radius uses tokens.

## Verification
- `npm run build` succeeds. The `dist/` folder was removed afterwards.
- Pre-existing issue, not changed: `Dashboard.vue` uses `<PurchaseOrderModal>`, but that component is neither imported nor present in `components/`.
