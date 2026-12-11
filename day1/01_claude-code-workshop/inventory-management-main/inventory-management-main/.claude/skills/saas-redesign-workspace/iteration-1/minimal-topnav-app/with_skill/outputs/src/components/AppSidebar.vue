<template>
  <aside class="sidebar" :class="{ 'is-collapsed': collapsed, 'is-open': mobileOpen }">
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

    <div class="sidebar-footer" :class="{ 'is-collapsed': collapsed }">
      <slot name="footer" :collapsed="collapsed" />
      <button
        type="button"
        class="collapse-toggle"
        :aria-label="collapsed ? 'Expand sidebar' : 'Collapse sidebar'"
        :aria-expanded="!collapsed"
        @click="$emit('toggle-collapse')"
      >
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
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
  mobileOpen: { type: Boolean, default: false }
})
defineEmits(['toggle-collapse', 'navigate'])

const brandInitial = computed(() => props.brandName.charAt(0).toUpperCase())

// 24x24 stroke icons (no dependency)
const icons = {
  dot: ['M12 12h.01'],
  home: ['M3 10.5 12 3l9 7.5', 'M5 9.5V21h14V9.5'],
  folder: ['M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'],
  settings: ['M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6', 'M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-2.82 1.17V21a2 2 0 1 1-4 0v-.09a1.65 1.65 0 0 0-2.82-1.17l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 3.6 15H3a2 2 0 1 1 0-4h.09a1.65 1.65 0 0 0 1.17-2.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 3.6V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 2.82 1.17l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 20.4 9H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z']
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

.sidebar-brand { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-4); min-height: 64px; box-sizing: border-box; }
.is-collapsed .sidebar-brand { justify-content: center; padding: var(--space-4) 0; }
.brand-mark { flex: none; width: 32px; height: 32px; border-radius: var(--radius-md); background: var(--color-primary); color: #fff; display: grid; place-items: center; font-weight: var(--weight-bold); font-size: var(--text-sm); }
.brand-text { display: flex; flex-direction: column; min-width: 0; }
.brand-name { color: var(--color-text); font-weight: var(--weight-semibold); font-size: var(--text-sm); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.brand-subtitle { font-size: var(--text-xs); color: var(--color-text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.sidebar-nav { flex: 1; overflow-y: auto; padding: var(--space-2) var(--space-3); }
.nav-group-label { margin: var(--space-4) var(--space-3) var(--space-2); font-size: var(--text-xs); text-transform: uppercase; letter-spacing: 0.06em; color: var(--color-text-muted); }
.nav-list { list-style: none; margin: 0; padding: 0; display: grid; gap: var(--space-1); }
.nav-item {
  display: flex; align-items: center; gap: var(--space-3);
  height: 36px; padding: 0 var(--space-3); border-radius: var(--radius-md);
  color: inherit; text-decoration: none; font-size: var(--text-sm); font-weight: var(--weight-medium);
  transition: background var(--transition), color var(--transition);
}
.nav-item:hover { background: var(--sidebar-item-hover); color: var(--color-text); }
.nav-item.is-active { background: var(--sidebar-item-active); color: var(--sidebar-text-active); }
.is-collapsed .nav-item { justify-content: center; padding: 0; }
.nav-icon { flex: none; width: 20px; height: 20px; }

.sidebar-footer { border-top: 1px solid var(--sidebar-border); padding: var(--space-3); display: flex; align-items: center; justify-content: space-between; gap: var(--space-2); overflow: visible; }
.sidebar-footer.is-collapsed { flex-direction: column; }
.collapse-toggle { flex: none; width: 32px; height: 32px; display: grid; place-items: center; border: 0; border-radius: var(--radius-md); background: transparent; color: var(--color-text-muted); cursor: pointer; padding: 0; }
.collapse-toggle:hover { background: var(--sidebar-item-hover); color: var(--color-text); }
.collapse-toggle svg { width: 18px; height: 18px; }

@media (max-width: 767px) {
  .sidebar { position: fixed; left: 0; top: 0; width: var(--sidebar-width); transform: translateX(-100%); transition: transform var(--transition); box-shadow: var(--shadow-lg); }
  .sidebar.is-open { transform: translateX(0); }
  .sidebar.is-collapsed { width: var(--sidebar-width); }
  .collapse-toggle { display: none; }
}
</style>
