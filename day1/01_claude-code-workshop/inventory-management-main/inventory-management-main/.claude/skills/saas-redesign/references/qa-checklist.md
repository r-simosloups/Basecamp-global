# QA checklist

Work through it before reporting done. Note any item you couldn't check (for example, no browser automation available) instead of skipping it silently.

## Build and code
- [ ] Production build passes (`npm run build` or the project's equivalent) with no new warnings.
- [ ] `package.json` dependencies are unchanged.
- [ ] No old top-nav markup or CSS remains (grep for the old class names).
- [ ] No hard-coded header-height offsets remain (grep for the old height in px, `top: <n>px`, `calc(100vh - <n>px)`).
- [ ] Every new user-visible string is in every locale file; no label is hard-coded while its siblings are translated.
- [ ] No emojis were added to templates.
- [ ] Shared styles use tokens; the remaining hard-coded values are deliberate.

## Navigation
- [ ] Every route that was in the old nav is in the sidebar, in a sensible order, and no route was invented.
- [ ] Exactly one item is active on each route; `/` is active only on `/` (exact match).
- [ ] Labels switch when the language changes (if the app has i18n).

## Moved widgets
- [ ] The profile/user menu opens, isn't clipped, and each of its actions still works.
- [ ] The language switcher (or any other moved widget) works, in both expanded and collapsed states.
- [ ] Modals opened from those widgets still open above the sidebar.

## Pages
- [ ] Every route renders without console errors.
- [ ] Global filters (if any) still update data; a sticky filter bar sticks in the right place.
- [ ] Cards, tables, KPI tiles and page headers look consistent across pages.
- [ ] Loading, empty and error states still show.

## Responsive
- [ ] Desktop (1440px): expanded sidebar; the toggle collapses it to the icon rail; content not stretched edge to edge on wide screens.
- [ ] The desktop collapsed preference survives a reload.
- [ ] Tablet (1023px and below) and phone (375px): the sidebar rests as the icon rail (no hamburger, nothing hidden); `title` tooltips show labels on hover.
- [ ] On small screens the toggle expands the sidebar *over* the content with a backdrop; the content doesn't reflow; backdrop click, Escape and navigation close it.
- [ ] Opening and closing the overlay on a small screen doesn't change the saved desktop preference.
- [ ] Phone (375px): no horizontal page scroll next to the rail; wide tables scroll inside their own container.

## Accessibility
- [ ] The sidebar is a `<nav aria-label>` and the active link has `aria-current="page"`.
- [ ] Toggle and menu buttons have `aria-label` and `aria-expanded`.
- [ ] Tab order is sensible and focus rings are visible.
- [ ] Text contrast is at least 4.5:1, including muted text on the sidebar background.

## Visual check
- [ ] Screenshots taken at 1440, 1024 and 375 (with browser automation if available) and actually looked at.
