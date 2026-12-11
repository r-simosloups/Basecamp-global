# Design tokens

Paste into the global stylesheet's `:root`, then map the app's existing brand color onto `--color-primary*` if it has one. The values are a neutral slate base with one blue accent - a safe, professional SaaS default.

```css
:root {
  /* Spacing - 4px base. Use only these steps. */
  --space-0: 0;
  --space-1: 0.25rem;  /* 4  */
  --space-2: 0.5rem;   /* 8  */
  --space-3: 0.75rem;  /* 12 */
  --space-4: 1rem;     /* 16 */
  --space-5: 1.25rem;  /* 20 */
  --space-6: 1.5rem;   /* 24 */
  --space-8: 2rem;     /* 32 */
  --space-10: 2.5rem;  /* 40 */
  --space-12: 3rem;    /* 48 */

  /* Typography */
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace;
  --text-xs: 0.75rem;    /* 12 - labels, table headers, badges */
  --text-sm: 0.875rem;   /* 14 - body in dense UI, table cells, nav */
  --text-base: 1rem;     /* 16 - body */
  --text-lg: 1.125rem;   /* 18 - card titles */
  --text-xl: 1.25rem;    /* 20 */
  --text-2xl: 1.5rem;    /* 24 - page titles */
  --text-3xl: 1.875rem;  /* 30 - KPI values */
  --weight-regular: 400;
  --weight-medium: 500;
  --weight-semibold: 600;
  --weight-bold: 700;
  --leading-tight: 1.25;
  --leading-normal: 1.5;

  /* Neutrals (slate) */
  --color-bg: #f8fafc;          /* app canvas */
  --color-surface: #ffffff;     /* cards, sidebar (light variant) */
  --color-surface-muted: #f1f5f9; /* hover, table header, inputs */
  --color-border: #e2e8f0;
  --color-border-strong: #cbd5e1;
  --color-text: #0f172a;
  --color-text-secondary: #475569;
  --color-text-muted: #64748b;

  /* Accent */
  --color-primary: #2563eb;
  --color-primary-hover: #1d4ed8;
  --color-primary-soft: #eff6ff;
  --color-focus: rgba(37, 99, 235, 0.35);

  /* Status (text on soft background) */
  --color-success: #047857;  --color-success-soft: #ecfdf5;
  --color-warning: #b45309;  --color-warning-soft: #fffbeb;
  --color-danger:  #b91c1c;  --color-danger-soft:  #fef2f2;
  --color-info:    #1d4ed8;  --color-info-soft:    #eff6ff;

  /* Sidebar (dark variant; switch to surface/text for a light sidebar) */
  --sidebar-bg: #0f172a;
  --sidebar-text: #cbd5e1;
  --sidebar-text-active: #ffffff;
  --sidebar-item-hover: rgba(255, 255, 255, 0.06);
  --sidebar-item-active: rgba(255, 255, 255, 0.10);
  --sidebar-border: rgba(255, 255, 255, 0.08);
  --sidebar-width: 248px;
  --sidebar-width-collapsed: 72px;

  /* Shape and depth */
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-full: 999px;
  --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.05);
  --shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 4px 12px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 12px 32px rgba(15, 23, 42, 0.12);

  /* Motion and layers */
  --transition: 150ms ease;
  --z-sticky: 20;
  --z-sidebar: 40;
  --z-dropdown: 50;
  --z-modal: 100;

  /* Sizing */
  --control-height: 36px;
  --content-max-width: 1440px;
}
```

## Choosing a sidebar variant
- **Dark sidebar, light canvas** (the default above): strongest separation between nav and content. Suits data-heavy dashboards.
- **Light sidebar**: set `--sidebar-bg: var(--color-surface)`, `--sidebar-text: var(--color-text-secondary)`, `--sidebar-text-active: var(--color-primary)`, `--sidebar-item-active: var(--color-primary-soft)`, `--sidebar-item-hover: var(--color-surface-muted)`, `--sidebar-border: var(--color-border)`. Calmer; suits content apps.

If the project states a palette (CLAUDE.md, a brand file), use it over these defaults.

## Shared component recipes
Apply these to the app's existing shared classes. Keep the class names; change the values.

```css
body { font-family: var(--font-sans); background: var(--color-bg); color: var(--color-text); font-size: var(--text-sm); line-height: var(--leading-normal); -webkit-font-smoothing: antialiased; }

.page-header { display: flex; justify-content: space-between; align-items: flex-end; gap: var(--space-4); margin-bottom: var(--space-6); }
.page-header h1, .page-header h2 { font-size: var(--text-2xl); font-weight: var(--weight-semibold); letter-spacing: -0.02em; margin: 0 0 var(--space-1); }
.page-header p { color: var(--color-text-muted); font-size: var(--text-sm); margin: 0; }

.card { background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-lg); box-shadow: var(--shadow-xs); padding: var(--space-6); margin-bottom: var(--space-6); }
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: var(--space-4); }
.card-title { font-size: var(--text-lg); font-weight: var(--weight-semibold); margin: 0; }

.stat-card { /* KPI tile */ background: var(--color-surface); border: 1px solid var(--color-border); border-radius: var(--radius-lg); padding: var(--space-5); box-shadow: var(--shadow-xs); transition: box-shadow var(--transition), border-color var(--transition); }
.stat-card:hover { border-color: var(--color-border-strong); box-shadow: var(--shadow-sm); }
.stat-label { font-size: var(--text-xs); font-weight: var(--weight-medium); color: var(--color-text-muted); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: var(--space-2); }
.stat-value { font-size: var(--text-3xl); font-weight: var(--weight-semibold); letter-spacing: -0.02em; }

table { width: 100%; border-collapse: collapse; font-size: var(--text-sm); }
th { text-align: left; padding: var(--space-3) var(--space-4); font-size: var(--text-xs); font-weight: var(--weight-medium); color: var(--color-text-muted); text-transform: uppercase; letter-spacing: 0.05em; background: var(--color-surface-muted); border-bottom: 1px solid var(--color-border); }
td { padding: var(--space-3) var(--space-4); border-bottom: 1px solid var(--color-border); color: var(--color-text-secondary); }
tbody tr:hover { background: var(--color-surface-muted); }

.badge { display: inline-flex; align-items: center; padding: 2px var(--space-2); border-radius: var(--radius-full); font-size: var(--text-xs); font-weight: var(--weight-medium); }
.badge.success { background: var(--color-success-soft); color: var(--color-success); }
.badge.warning { background: var(--color-warning-soft); color: var(--color-warning); }
.badge.danger  { background: var(--color-danger-soft);  color: var(--color-danger); }
.badge.info    { background: var(--color-info-soft);    color: var(--color-info); }

button, .btn { height: var(--control-height); padding: 0 var(--space-4); border-radius: var(--radius-md); font-size: var(--text-sm); font-weight: var(--weight-medium); }
select, input { height: var(--control-height); padding: 0 var(--space-3); border: 1px solid var(--color-border); border-radius: var(--radius-md); background: var(--color-surface); font-size: var(--text-sm); }

:focus-visible { outline: 2px solid transparent; box-shadow: 0 0 0 3px var(--color-focus); border-radius: var(--radius-sm); }
```

Badges in the source app may encode meaning through their color names (`.badge.high`, `.badge.increasing`). Keep every existing variant and map each one to the closest status pair; don't drop any.
