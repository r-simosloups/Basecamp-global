<template>
  <aside
    id="app-sidebar"
    class="sidebar"
    :class="{ 'is-collapsed': collapsed, 'is-open': mobileOpen }"
  >
    <div class="sidebar-brand">
      <div class="brand-mark" aria-hidden="true">{{ brandInitial }}</div>
      <div v-if="!collapsed" class="brand-text">
        <span class="brand-name">{{ brandName }}</span>
        <span v-if="brandSubtitle" class="brand-subtitle">{{ brandSubtitle }}</span>
      </div>
    </div>

    <nav class="sidebar-nav" :aria-label="navLabel">
      <div v-for="group in groups" :key="group.id" class="nav-group">
        <p v-if="group.label && !collapsed" class="nav-group-label">{{ group.label }}</p>
        <div v-else-if="group.label" class="nav-group-divider" aria-hidden="true"></div>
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
              <svg
                class="nav-icon"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="1.75"
                stroke-linecap="round"
                stroke-linejoin="round"
                aria-hidden="true"
              >
                <path v-for="d in (icons[item.icon] || icons.dot)" :key="d" :d="d" />
              </svg>
              <span v-if="!collapsed" class="nav-label">{{ item.label }}</span>
            </router-link>
          </li>
        </ul>
      </div>
    </nav>

    <div class="sidebar-footer">
      <slot name="footer" :collapsed="collapsed" />
      <button
        type="button"
        class="collapse-toggle"
        :aria-label="collapsed ? expandLabel : collapseLabel"
        :title="collapsed ? expandLabel : collapseLabel"
        :aria-expanded="!collapsed"
        aria-controls="app-sidebar"
        @click="$emit('toggle-collapse')"
      >
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path :d="collapsed ? 'M9 6l6 6-6 6' : 'M15 6l-6 6 6 6'" />
        </svg>
      </button>
    </div>
  </aside>
</template>

<script>
import { computed } from 'vue'

// 24x24 stroke icons (no icon dependency)
const icons = {
  dot: ['M12 12h.01'],
  dashboard: ['M3 3h7v9H3z', 'M14 3h7v5h-7z', 'M14 12h7v9h-7z', 'M3 16h7v5H3z'],
  box: ['M21 8 12 3 3 8v8l9 5 9-5z', 'M3 8l9 5 9-5', 'M12 13v8'],
  cart: ['M3 3h2l2.4 12.4a2 2 0 0 0 2 1.6h8.2a2 2 0 0 0 2-1.6L21 7H6', 'M9 21h.01', 'M18 21h.01'],
  wallet: ['M3 7a2 2 0 0 1 2-2h14v4', 'M3 7v10a2 2 0 0 0 2 2h16V9H5a2 2 0 0 1-2-2z', 'M17 14h.01'],
  trending: ['M3 17l6-6 4 4 8-8', 'M14 7h7v7'],
  chart: ['M3 3v18h18', 'M8 16v-5', 'M13 16V8', 'M18 16v-9']
}

export default {
  name: 'AppSidebar',
  props: {
    brandName: { type: String, required: true },
    brandSubtitle: { type: String, default: '' },
    // [{ id, label?, items: [{ to, label, icon, exact? }] }]
    groups: { type: Array, required: true },
    collapsed: { type: Boolean, default: false },
    mobileOpen: { type: Boolean, default: false },
    navLabel: { type: String, default: 'Main' },
    collapseLabel: { type: String, default: 'Collapse sidebar' },
    expandLabel: { type: String, default: 'Expand sidebar' }
  },
  emits: ['toggle-collapse', 'navigate'],
  setup(props) {
    const brandInitial = computed(() => props.brandName.charAt(0).toUpperCase())
    return { brandInitial, icons }
  }
}
</script>

<style scoped>
.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  width: var(--sidebar-width);
  display: flex;
  flex-direction: column;
  background: var(--sidebar-bg);
  color: var(--sidebar-text);
  border-right: 1px solid var(--sidebar-border);
  transition: width var(--transition);
  z-index: var(--z-sidebar);
}

.sidebar.is-collapsed {
  width: var(--sidebar-width-collapsed);
}

.sidebar-brand {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  min-height: 64px;
  padding: var(--space-4) var(--space-5);
  border-bottom: 1px solid var(--sidebar-border);
}

.is-collapsed .sidebar-brand {
  justify-content: center;
  padding: var(--space-4) 0;
}

.brand-mark {
  flex: none;
  width: 32px;
  height: 32px;
  border-radius: var(--radius-md);
  background: var(--color-primary);
  color: #ffffff;
  display: grid;
  place-items: center;
  font-weight: var(--weight-bold);
  font-size: var(--text-sm);
}

.brand-text {
  display: flex;
  flex-direction: column;
  min-width: 0;
  line-height: var(--leading-tight);
}

.brand-name {
  color: var(--sidebar-text-active);
  font-weight: var(--weight-semibold);
  font-size: var(--text-sm);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.brand-subtitle {
  margin-top: 2px;
  font-size: var(--text-xs);
  color: var(--sidebar-text-muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar-nav {
  flex: 1;
  overflow-y: auto;
  padding: var(--space-2) var(--space-3) var(--space-4);
}

.nav-group-label {
  margin: var(--space-5) var(--space-3) var(--space-2);
  font-size: var(--text-xs);
  font-weight: var(--weight-semibold);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--sidebar-text-muted);
}

.nav-group-divider {
  height: 1px;
  margin: var(--space-4) var(--space-2) var(--space-3);
  background: var(--sidebar-border);
}

.nav-list {
  list-style: none;
  display: grid;
  gap: var(--space-1);
}

.nav-item {
  position: relative;
  display: flex;
  align-items: center;
  gap: var(--space-3);
  height: 40px;
  padding: 0 var(--space-3);
  border-radius: var(--radius-md);
  color: inherit;
  text-decoration: none;
  font-size: var(--text-sm);
  font-weight: var(--weight-medium);
  transition: background var(--transition), color var(--transition);
}

.nav-item:hover {
  background: var(--sidebar-item-hover);
  color: var(--sidebar-text-active);
}

.nav-item.is-active {
  background: var(--sidebar-item-active);
  color: var(--sidebar-text-active);
}

.nav-item.is-active::before {
  content: '';
  position: absolute;
  left: calc(-1 * var(--space-3));
  top: var(--space-2);
  bottom: var(--space-2);
  width: 3px;
  border-radius: 0 3px 3px 0;
  background: var(--color-primary);
}

.nav-item:focus-visible {
  outline: none;
  box-shadow: 0 0 0 2px var(--sidebar-focus);
}

.is-collapsed .nav-item {
  justify-content: center;
  padding: 0;
}

.nav-icon {
  flex: none;
  width: 20px;
  height: 20px;
}

.nav-label {
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sidebar-footer {
  display: flex;
  flex-direction: column;
  gap: var(--space-2);
  padding: var(--space-3);
  border-top: 1px solid var(--sidebar-border);
  overflow: visible;
}

.collapse-toggle {
  align-self: flex-end;
  width: 32px;
  height: 32px;
  display: grid;
  place-items: center;
  border: 0;
  border-radius: var(--radius-md);
  background: transparent;
  color: inherit;
  cursor: pointer;
  transition: background var(--transition), color var(--transition);
}

.collapse-toggle:hover {
  background: var(--sidebar-item-hover);
  color: var(--sidebar-text-active);
}

.collapse-toggle:focus-visible {
  outline: none;
  box-shadow: 0 0 0 2px var(--sidebar-focus);
}

.collapse-toggle svg {
  width: 18px;
  height: 18px;
}

.is-collapsed .collapse-toggle {
  align-self: center;
}

@media (max-width: 767px) {
  .sidebar {
    position: fixed;
    left: 0;
    top: 0;
    width: var(--sidebar-width);
    transform: translateX(-100%);
    transition: transform var(--transition);
    box-shadow: var(--shadow-lg);
  }

  .sidebar.is-open {
    transform: translateX(0);
  }

  .sidebar.is-collapsed {
    width: var(--sidebar-width);
  }

  .collapse-toggle {
    display: none;
  }
}
</style>
