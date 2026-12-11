# Sidebar and app shell reference

A working starting point. Adapt it to the project: component API style, i18n function, where the widgets come from. It assumes the tokens from `design-tokens.md`.

## AppSidebar.vue

```vue
<template>
  <aside
    class="sidebar"
    :class="{ 'is-collapsed': collapsed, 'is-overlay': overlay }"
  >
    <div class="sidebar-brand">
      <div class="brand-mark" aria-hidden="true">{{ brandInitial }}</div>
      <div v-if="!collapsed" class="brand-text">
        <span class="brand-name">{{ brandName }}</span>
        <span v-if="brandSubtitle" class="brand-subtitle">{{ brandSubtitle }}</span>
      </div>
    </div>

    <nav class="sidebar-nav" aria-label="Main">
      <template v-for="group in groups" :key="group.label || 'main'">
        <p v-if="group.label && !collapsed" class="nav-group-label">{{ group.label }}</p>
        <ul class="nav-list">
          <li v-for="item in group.items" :key="item.to">
            <router-link
              :to="item.to"
              class="nav-item"
              :exact-active-class="item.exact ? 'is-active' : ''"
              :active-class="item.exact ? '' : 'is-active'"
              :title="collapsed ? item.label : undefined"
              @click="$emit('navigate')"
            >
              <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor"
                   stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path v-for="d in icons[item.icon] || icons.dot" :key="d" :d="d" />
              </svg>
              <span v-if="!collapsed" class="nav-label">{{ item.label }}</span>
            </router-link>
          </li>
        </ul>
      </template>
    </nav>

    <div class="sidebar-footer">
      <slot name="footer" :collapsed="collapsed" />
      <button
        type="button"
        class="collapse-toggle"
        :aria-label="collapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        :aria-expanded="!collapsed"
        @click="$emit('toggle-collapse')"
      >
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" aria-hidden="true">
          <path :d="collapsed ? 'M9 6l6 6-6 6' : 'M15 6l-6 6 6 6'" />
        </svg>
      </button>
    </div>
  </aside>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  brandName: { type: String, required: true },
  brandSubtitle: { type: String, default: '' },
  // [{ label?: string, items: [{ to, label, icon, exact? }] }]
  groups: { type: Array, required: true },
  collapsed: { type: Boolean, default: false },
  // true while the rail is temporarily expanded over the content (small screens)
  overlay: { type: Boolean, default: false }
})
defineEmits(['toggle-collapse', 'navigate'])

const brandInitial = computed(() => props.brandName.charAt(0).toUpperCase())

// 24x24 stroke icons (Lucide-style paths, no dependency). Add more as needed.
const icons = {
  dot: ['M12 12h.01'],
  home: ['M3 10.5 12 3l9 7.5', 'M5 9.5V21h14V9.5'],
  dashboard: ['M3 3h7v9H3z', 'M14 3h7v5h-7z', 'M14 12h7v9h-7z', 'M3 16h7v5H3z'],
  box: ['M21 8 12 3 3 8v8l9 5 9-5z', 'M3 8l9 5 9-5', 'M12 13v8'],
  cart: ['M3 3h2l2.4 12.4a2 2 0 0 0 2 1.6h8.2a2 2 0 0 0 2-1.6L21 7H6', 'M9 21h.01', 'M18 21h.01'],
  wallet: ['M3 7a2 2 0 0 1 2-2h14v4', 'M3 7v10a2 2 0 0 0 2 2h16V9H5a2 2 0 0 1-2-2z', 'M17 14h.01'],
  trending: ['M3 17l6-6 4 4 8-8', 'M14 7h7v7'],
  chart: ['M3 3v18h18', 'M8 16v-5', 'M13 16V8', 'M18 16v-9'],
  file: ['M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z', 'M14 3v6h6'],
  users: ['M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2', 'M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8', 'M22 21v-2a4 4 0 0 0-3-3.87', 'M16 3.13a4 4 0 0 1 0 7.75'],
  settings: ['M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6', 'M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-2.82 1.17V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-2.82-1.17l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 3.6 15H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.17-2.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 3.6V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 2.82 1.17l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 20.4 9H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z'],
  alert: ['M12 9v4', 'M12 17h.01', 'M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z']
}
</script>

<style scoped>
.sidebar {
  position: sticky; top: 0; height: 100vh;
  width: var(--sidebar-width);
  display: flex; flex-direction: column;
  background: var(--sidebar-bg); color: var(--sidebar-text);
  border-right: 1px solid var(--sidebar-border);
  transition: width var(--transition);
  z-index: var(--z-sidebar);
}
.sidebar.is-collapsed { width: var(--sidebar-width-collapsed); }

.sidebar-brand { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-5) var(--space-4); min-height: 64px; }
.brand-mark { flex: none; width: 36px; height: 36px; border-radius: var(--radius-md); background: var(--color-primary); color: #fff; display: grid; place-items: center; font-weight: var(--weight-bold); }
.brand-text { display: flex; flex-direction: column; min-width: 0; }
.brand-name { color: var(--sidebar-text-active); font-weight: var(--weight-semibold); font-size: var(--text-sm); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.brand-subtitle { font-size: var(--text-xs); opacity: 0.7; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.sidebar-nav { flex: 1; overflow-y: auto; padding: var(--space-2) var(--space-3); }
.nav-group-label { margin: var(--space-4) var(--space-3) var(--space-2); font-size: var(--text-xs); text-transform: uppercase; letter-spacing: 0.06em; opacity: 0.55; }
.nav-list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-1); }
.nav-item {
  display: flex; align-items: center; gap: var(--space-3);
  height: 40px; padding: 0 var(--space-3); border-radius: var(--radius-md);
  color: inherit; text-decoration: none; font-size: var(--text-sm); font-weight: var(--weight-medium);
  transition: background var(--transition), color var(--transition);
  position: relative;
}
.nav-item:hover { background: var(--sidebar-item-hover); color: var(--sidebar-text-active); }
.nav-item.is-active { background: var(--sidebar-item-active); color: var(--sidebar-text-active); }
.nav-item.is-active::before { content: ""; position: absolute; left: calc(-1 * var(--space-3)); top: 8px; bottom: 8px; width: 3px; border-radius: 0 3px 3px 0; background: var(--color-primary); }
.is-collapsed .nav-item { justify-content: center; padding: 0; }
.nav-icon { flex: none; width: 20px; height: 20px; }

.sidebar-footer { border-top: 1px solid var(--sidebar-border); padding: var(--space-3); display: flex; flex-direction: column; gap: var(--space-2); overflow: visible; }
.collapse-toggle { align-self: flex-end; width: 32px; height: 32px; display: grid; place-items: center; border: 0; border-radius: var(--radius-md); background: transparent; color: inherit; cursor: pointer; }
.collapse-toggle:hover { background: var(--sidebar-item-hover); }
.collapse-toggle svg { width: 18px; height: 18px; }
.is-collapsed .collapse-toggle { align-self: center; }

/* Small screens: the rail is the resting state; expanding floats over the content. */
@media (max-width: 1023px) {
  .sidebar.is-overlay {
    position: fixed; left: 0; top: 0;
    width: var(--sidebar-width);
    box-shadow: var(--shadow-lg);
  }
}
</style>
```

## Shell in the root layout (App.vue)

```vue
<template>
  <div class="app-shell">
    <AppSidebar
      :brand-name="t('nav.companyName')"
      :brand-subtitle="t('nav.subtitle')"
      :groups="navGroups"
      :collapsed="isRail"
      :overlay="overlayOpen"
      @toggle-collapse="toggleSidebar"
      @navigate="overlayOpen = false"
    >
      <template #footer="{ collapsed: c }">
        <!-- moved from the old header; keep the same props/events -->
        <LanguageSwitcher :compact="c" />
        <ProfileMenu :compact="c" placement="top" @show-profile-details="..." />
      </template>
    </AppSidebar>

    <div v-if="overlayOpen" class="sidebar-backdrop" @click="overlayOpen = false" />

    <div class="app-main">
      <!-- global filter bar, if any, goes here -->
      <main class="main-content"><router-view /></main>
    </div>
  </div>
</template>
```

Script essentials (adapt to `setup()` or `<script setup>`):

```js
const STORAGE_KEY = 'sidebar-collapsed'
const smallQuery = window.matchMedia('(max-width: 1023px)')

const collapsed = ref(localStorage.getItem(STORAGE_KEY) === '1') // desktop preference, persisted
const isSmall = ref(smallQuery.matches)                           // tablet + phone
const overlayOpen = ref(false)                                    // rail temporarily expanded

// Small screens always rest as the icon rail; desktop follows the saved preference.
const isRail = computed(() => (isSmall.value ? !overlayOpen.value : collapsed.value))

const toggleSidebar = () => {
  if (isSmall.value) {
    // Expand over the content without touching the saved desktop preference.
    overlayOpen.value = !overlayOpen.value
  } else {
    collapsed.value = !collapsed.value
    localStorage.setItem(STORAGE_KEY, collapsed.value ? '1' : '0')
  }
}

const syncViewport = () => {
  isSmall.value = smallQuery.matches
  if (!isSmall.value) overlayOpen.value = false
}
const onKey = (e) => { if (e.key === 'Escape') overlayOpen.value = false }

onMounted(() => {
  smallQuery.addEventListener('change', syncViewport)
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => {
  smallQuery.removeEventListener('change', syncViewport)
  window.removeEventListener('keydown', onKey)
})

// Labels must be computed so they react to locale changes.
const navGroups = computed(() => [
  { items: [
    { to: '/', label: t('nav.overview'), icon: 'dashboard', exact: true },
    { to: '/inventory', label: t('nav.inventory'), icon: 'box' }
  ] }
])
```

Shell CSS (global, not scoped):

```css
.app-shell { display: grid; grid-template-columns: auto 1fr; min-height: 100vh; background: var(--color-bg); }
.app-main { min-width: 0; display: flex; flex-direction: column; }
.main-content { flex: 1; width: 100%; max-width: var(--content-max-width); margin: 0 auto; padding: var(--space-8); }
.sidebar-backdrop { position: fixed; inset: 0; background: rgba(15, 23, 42, 0.45); z-index: calc(var(--z-sidebar) - 1); }

/* Small screens: the grid always reserves the rail's width, so the content never
   reflows when the sidebar expands - the expanded sidebar is position: fixed on top. */
@media (max-width: 1023px) {
  .app-shell { grid-template-columns: var(--sidebar-width-collapsed) 1fr; }
  .main-content { padding: var(--space-6); }
}
@media (max-width: 767px) {
  .main-content { padding: var(--space-4); }
}
```

Two details make the rail work on phones:
- The rail is only 72px wide, so content tables and grids must already cope with roughly 300px of width (`overflow-x: auto` on table containers, single-column grids below 768px).
- On touch screens there is no hover, so `title` tooltips don't appear. The icons have to be recognizable on their own; choose distinct ones, and the overlay is one tap away when someone needs the labels.

## Moving header widgets into the sidebar footer
- Dropdown menus anchored with `top: 100%` must switch to `bottom: 100%` (open upward) or `left: 100%` (open to the right of a collapsed rail). Add a `placement` prop, or a sidebar-context class, rather than changing their behavior globally if they're used elsewhere.
- Widgets designed for a light header may have dark text. On a dark sidebar, give them `color: inherit` or sidebar-specific overrides.
- In the collapsed rail, show only the widget's avatar or icon; the label returns when expanded. A `compact` prop works, or hide the text with CSS under `.is-collapsed`.
- If a widget sits in a sticky filter bar that was offset by the header height, that bar now sticks at `top: 0` at every width (there is no top bar any more).
