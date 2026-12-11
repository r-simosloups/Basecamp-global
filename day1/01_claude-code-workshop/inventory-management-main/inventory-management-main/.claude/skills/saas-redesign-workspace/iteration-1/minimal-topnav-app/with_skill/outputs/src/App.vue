<template>
  <div class="app-shell">
    <AppSidebar
      brand-name="Taskboard"
      brand-subtitle="Acme Team"
      :groups="navGroups"
      :collapsed="collapsed && !isMobile"
      :mobile-open="mobileOpen"
      @toggle-collapse="toggleCollapsed"
      @navigate="mobileOpen = false"
    >
      <template #footer="{ collapsed: c }">
        <UserMenu placement="top" :compact="c" />
      </template>
    </AppSidebar>

    <div v-if="mobileOpen" class="sidebar-backdrop" @click="mobileOpen = false" />

    <div class="app-main">
      <header class="mobile-topbar">
        <button
          type="button"
          class="menu-button"
          aria-label="Open navigation"
          :aria-expanded="mobileOpen"
          @click="mobileOpen = true"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75"
               stroke-linecap="round" aria-hidden="true">
            <path d="M4 6h16M4 12h16M4 18h16" />
          </svg>
        </button>
        <span class="mobile-brand">Taskboard</span>
      </header>
      <div class="subheader">Workspace: Acme Team</div>
      <main class="main-content">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import AppSidebar from './components/AppSidebar.vue'
import UserMenu from './components/UserMenu.vue'

const navGroups = [
  {
    items: [
      { to: '/', label: 'Home', icon: 'home', exact: true },
      { to: '/projects', label: 'Projects', icon: 'folder' },
      { to: '/settings', label: 'Settings', icon: 'settings' }
    ]
  }
]

const STORAGE_KEY = 'sidebar-collapsed'
const collapsed = ref(localStorage.getItem(STORAGE_KEY) === '1')
const mobileOpen = ref(false)
const mobileMq = window.matchMedia('(max-width: 767px)')
const tabletMq = window.matchMedia('(max-width: 1023px)')
const isMobile = ref(mobileMq.matches)

const toggleCollapsed = () => {
  collapsed.value = !collapsed.value
  localStorage.setItem(STORAGE_KEY, collapsed.value ? '1' : '0')
}

// Tablet widths auto-collapse to the icon rail without overwriting the saved preference.
const sync = () => {
  isMobile.value = mobileMq.matches
  if (!mobileMq.matches) mobileOpen.value = false
  if (tabletMq.matches && !mobileMq.matches) collapsed.value = true
  else if (!tabletMq.matches) collapsed.value = localStorage.getItem(STORAGE_KEY) === '1'
}
const onKey = (e) => { if (e.key === 'Escape') mobileOpen.value = false }

onMounted(() => {
  sync()
  mobileMq.addEventListener('change', sync)
  tabletMq.addEventListener('change', sync)
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => {
  mobileMq.removeEventListener('change', sync)
  tabletMq.removeEventListener('change', sync)
  window.removeEventListener('keydown', onKey)
})
</script>

<style>
:root {
  /* Spacing - 4px base */
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 0.75rem;
  --space-4: 1rem;
  --space-5: 1.25rem;
  --space-6: 1.5rem;
  --space-8: 2rem;
  --space-10: 2.5rem;

  /* Typography */
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.125rem;
  --text-2xl: 1.5rem;
  --text-3xl: 1.875rem;
  --weight-regular: 400;
  --weight-medium: 500;
  --weight-semibold: 600;
  --weight-bold: 700;
  --leading-tight: 1.25;
  --leading-normal: 1.5;

  /* Neutrals (slate) */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-surface-muted: #f1f5f9;
  --color-border: #e2e8f0;
  --color-border-strong: #cbd5e1;
  --color-text: #0f172a;
  --color-text-secondary: #475569;
  --color-text-muted: #64748b;

  /* Accent - mapped from the app's existing brand blue (#0b5fff) */
  --color-primary: #0b5fff;
  --color-primary-hover: #0049d6;
  --color-primary-soft: #eef4ff;
  --color-focus: rgba(11, 95, 255, 0.35);

  /* Status */
  --color-success: #047857;  --color-success-soft: #ecfdf5;
  --color-warning: #b45309;  --color-warning-soft: #fffbeb;
  --color-neutral: #475569;  --color-neutral-soft: #f1f5f9;

  /* Sidebar (light variant, Notion/Linear style) */
  --sidebar-bg: #fbfcfd;
  --sidebar-text: var(--color-text-secondary);
  --sidebar-text-active: var(--color-primary);
  --sidebar-item-hover: var(--color-surface-muted);
  --sidebar-item-active: var(--color-primary-soft);
  --sidebar-border: var(--color-border);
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

  /* Sizing */
  --control-height: 36px;
  --content-max-width: 1200px;
}

*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: var(--font-sans);
  font-size: var(--text-sm);
  line-height: var(--leading-normal);
  background: var(--color-bg);
  color: var(--color-text);
  -webkit-font-smoothing: antialiased;
}

/* App shell */
.app-shell { display: grid; grid-template-columns: auto 1fr; min-height: 100vh; }
.app-main { min-width: 0; display: flex; flex-direction: column; }
.main-content { flex: 1; width: 100%; max-width: var(--content-max-width); margin: 0 auto; padding: var(--space-8); }
.mobile-topbar { display: none; }
.sidebar-backdrop { position: fixed; inset: 0; background: rgba(15, 23, 42, 0.45); z-index: calc(var(--z-sidebar) - 1); }

/* Workspace bar (was the sticky subheader under the top nav) */
.subheader {
  position: sticky; top: 0; z-index: var(--z-sticky);
  display: flex; align-items: center; height: 48px; padding: 0 var(--space-8);
  background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(8px);
  border-bottom: 1px solid var(--color-border);
  font-size: var(--text-sm); color: var(--color-text-muted);
}

/* Shared content styles */
h1 {
  font-size: var(--text-2xl); font-weight: var(--weight-semibold);
  letter-spacing: -0.02em; line-height: var(--leading-tight);
  margin: 0 0 var(--space-6);
}
h3 { font-size: var(--text-lg); font-weight: var(--weight-semibold); margin: 0 0 var(--space-3); }

.panel {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-xs);
  padding: var(--space-6);
  margin-bottom: var(--space-6);
}

table { width: 100%; border-collapse: collapse; font-size: var(--text-sm); }
th {
  text-align: left; padding: var(--space-3) var(--space-4);
  font-size: var(--text-xs); font-weight: var(--weight-medium); color: var(--color-text-muted);
  text-transform: uppercase; letter-spacing: 0.05em;
  background: var(--color-surface-muted); border-bottom: 1px solid var(--color-border);
}
td { text-align: left; padding: var(--space-3) var(--space-4); border-bottom: 1px solid var(--color-border); color: var(--color-text-secondary); }
tbody tr:last-child td { border-bottom: 0; }
tbody tr { transition: background var(--transition); }
tbody tr:hover { background: var(--color-surface-muted); }

.btn {
  display: inline-flex; align-items: center; height: var(--control-height);
  padding: 0 var(--space-4); border: none; border-radius: var(--radius-md);
  background: var(--color-primary); color: #fff; cursor: pointer;
  font: inherit; font-weight: var(--weight-medium);
  transition: background var(--transition);
}
.btn:hover { background: var(--color-primary-hover); }

input:not([type]), input[type="text"] {
  height: var(--control-height); padding: 0 var(--space-3);
  border: 1px solid var(--color-border); border-radius: var(--radius-md);
  background: var(--color-surface); color: var(--color-text); font: inherit;
  transition: border-color var(--transition);
}
input:not([type]):hover, input[type="text"]:hover { border-color: var(--color-border-strong); }
input[type="checkbox"] { accent-color: var(--color-primary); width: 16px; height: 16px; }

:focus-visible { outline: 2px solid transparent; box-shadow: 0 0 0 3px var(--color-focus); border-radius: var(--radius-sm); }
input:focus-visible { border-color: var(--color-primary); border-radius: var(--radius-md); }

@media (max-width: 1023px) {
  .main-content { padding: var(--space-6); }
  .subheader { padding: 0 var(--space-6); }
}
@media (max-width: 767px) {
  .app-shell { grid-template-columns: 1fr; }
  .mobile-topbar {
    display: flex; align-items: center; gap: var(--space-3);
    position: sticky; top: 0; z-index: var(--z-sticky);
    height: 56px; padding: 0 var(--space-4);
    background: var(--color-surface); border-bottom: 1px solid var(--color-border);
  }
  .menu-button { width: 36px; height: 36px; padding: 0; display: grid; place-items: center; border: 0; background: transparent; color: var(--color-text); border-radius: var(--radius-md); cursor: pointer; }
  .menu-button:hover { background: var(--color-surface-muted); }
  .menu-button svg { width: 22px; height: 22px; }
  .mobile-brand { font-weight: var(--weight-semibold); }
  .subheader { top: 56px; padding: 0 var(--space-4); height: 40px; }
  .main-content { padding: var(--space-4); }
}
</style>
