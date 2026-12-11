<template>
  <div class="app-shell">
    <AppSidebar
      :brand-name="t('nav.companyName')"
      :brand-subtitle="t('nav.subtitle')"
      :groups="navGroups"
      :collapsed="collapsed && !isMobile"
      :mobile-open="mobileOpen"
      :nav-label="t('nav.mainNavigation')"
      :collapse-label="t('nav.collapseSidebar')"
      :expand-label="t('nav.expandSidebar')"
      @toggle-collapse="toggleCollapsed"
      @navigate="mobileOpen = false"
    >
      <template #footer="{ collapsed: isRail }">
        <LanguageSwitcher :compact="isRail" placement="top" />
        <ProfileMenu
          :compact="isRail"
          placement="top"
          @show-profile-details="showProfileDetails = true"
          @show-tasks="showTasks = true"
        />
      </template>
    </AppSidebar>

    <div v-if="mobileOpen" class="sidebar-backdrop" @click="mobileOpen = false"></div>

    <div class="app-main">
      <header class="mobile-topbar">
        <button
          type="button"
          class="menu-button"
          :aria-label="t('nav.openNavigation')"
          :aria-expanded="mobileOpen"
          aria-controls="app-sidebar"
          @click="mobileOpen = true"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" aria-hidden="true">
            <path d="M4 6h16M4 12h16M4 18h16" />
          </svg>
        </button>
        <span class="mobile-brand">{{ t('nav.companyName') }}</span>
      </header>
      <FilterBar />
      <main class="main-content">
        <router-view />
      </main>
    </div>

    <ProfileDetailsModal
      :is-open="showProfileDetails"
      @close="showProfileDetails = false"
    />

    <TasksModal
      :is-open="showTasks"
      :tasks="tasks"
      @close="showTasks = false"
      @add-task="addTask"
      @delete-task="deleteTask"
      @toggle-task="toggleTask"
    />
  </div>
</template>

<script>
import { ref, onMounted, onBeforeUnmount, computed } from 'vue'
import { api } from './api'
import { useAuth } from './composables/useAuth'
import { useI18n } from './composables/useI18n'
import FilterBar from './components/FilterBar.vue'
import ProfileMenu from './components/ProfileMenu.vue'
import ProfileDetailsModal from './components/ProfileDetailsModal.vue'
import TasksModal from './components/TasksModal.vue'
import LanguageSwitcher from './components/LanguageSwitcher.vue'
import AppSidebar from './components/AppSidebar.vue'

const SIDEBAR_STORAGE_KEY = 'sidebar-collapsed'
const MOBILE_QUERY = '(max-width: 767px)'
const TABLET_QUERY = '(max-width: 1023px)'

export default {
  name: 'App',
  components: {
    FilterBar,
    ProfileMenu,
    ProfileDetailsModal,
    TasksModal,
    LanguageSwitcher,
    AppSidebar
  },
  setup() {
    const { currentUser } = useAuth()
    const { t } = useI18n()
    const showProfileDetails = ref(false)
    const showTasks = ref(false)
    const apiTasks = ref([])

    // Sidebar layout state
    const collapsed = ref(localStorage.getItem(SIDEBAR_STORAGE_KEY) === '1')
    const mobileOpen = ref(false)
    const isMobile = ref(window.matchMedia(MOBILE_QUERY).matches)

    const toggleCollapsed = () => {
      collapsed.value = !collapsed.value
      localStorage.setItem(SIDEBAR_STORAGE_KEY, collapsed.value ? '1' : '0')
    }

    // Labels are computed so they react to locale changes
    const navGroups = computed(() => [
      {
        id: 'operations',
        label: t('nav.groupOperations'),
        items: [
          { to: '/', label: t('nav.overview'), icon: 'dashboard', exact: true },
          { to: '/inventory', label: t('nav.inventory'), icon: 'box' },
          { to: '/orders', label: t('nav.orders'), icon: 'cart' }
        ]
      },
      {
        id: 'analytics',
        label: t('nav.groupAnalytics'),
        items: [
          { to: '/spending', label: t('nav.finance'), icon: 'wallet' },
          { to: '/demand', label: t('nav.demandForecast'), icon: 'trending' },
          { to: '/reports', label: t('nav.reports'), icon: 'chart' }
        ]
      }
    ])

    let mobileMq = null
    let tabletMq = null
    const syncViewport = () => {
      isMobile.value = mobileMq.matches
      if (!mobileMq.matches) mobileOpen.value = false
      // Tablet widths default to the icon rail without overwriting the saved preference
      if (tabletMq.matches && !mobileMq.matches) collapsed.value = true
    }
    const onKeydown = (e) => {
      if (e.key === 'Escape') mobileOpen.value = false
    }

    // Merge mock tasks from currentUser with API tasks
    const tasks = computed(() => {
      return [...currentUser.value.tasks, ...apiTasks.value]
    })

    const loadTasks = async () => {
      try {
        apiTasks.value = await api.getTasks()
      } catch (err) {
        console.error('Failed to load tasks:', err)
      }
    }

    const addTask = async (taskData) => {
      try {
        const newTask = await api.createTask(taskData)
        // Add new task to the beginning of the array
        apiTasks.value.unshift(newTask)
      } catch (err) {
        console.error('Failed to add task:', err)
      }
    }

    const deleteTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const isMockTask = currentUser.value.tasks.some(t => t.id === taskId)

        if (isMockTask) {
          // Remove from mock tasks
          const index = currentUser.value.tasks.findIndex(t => t.id === taskId)
          if (index !== -1) {
            currentUser.value.tasks.splice(index, 1)
          }
        } else {
          // Remove from API tasks
          await api.deleteTask(taskId)
          apiTasks.value = apiTasks.value.filter(t => t.id !== taskId)
        }
      } catch (err) {
        console.error('Failed to delete task:', err)
      }
    }

    const toggleTask = async (taskId) => {
      try {
        // Check if it's a mock task (from currentUser)
        const mockTask = currentUser.value.tasks.find(t => t.id === taskId)

        if (mockTask) {
          // Toggle mock task status
          mockTask.status = mockTask.status === 'pending' ? 'completed' : 'pending'
        } else {
          // Toggle API task
          const updatedTask = await api.toggleTask(taskId)
          const index = apiTasks.value.findIndex(t => t.id === taskId)
          if (index !== -1) {
            apiTasks.value[index] = updatedTask
          }
        }
      } catch (err) {
        console.error('Failed to toggle task:', err)
      }
    }

    onMounted(() => {
      loadTasks()
      mobileMq = window.matchMedia(MOBILE_QUERY)
      tabletMq = window.matchMedia(TABLET_QUERY)
      syncViewport()
      mobileMq.addEventListener('change', syncViewport)
      tabletMq.addEventListener('change', syncViewport)
      window.addEventListener('keydown', onKeydown)
    })

    onBeforeUnmount(() => {
      mobileMq?.removeEventListener('change', syncViewport)
      tabletMq?.removeEventListener('change', syncViewport)
      window.removeEventListener('keydown', onKeydown)
    })

    return {
      t,
      collapsed,
      mobileOpen,
      isMobile,
      navGroups,
      toggleCollapsed,
      showProfileDetails,
      showTasks,
      tasks,
      addTask,
      deleteTask,
      toggleTask
    }
  }
}
</script>

<style>
/* ==========================================================================
   Design tokens - single source for spacing, type, color, radii and depth.
   Palette follows the project design system (slate neutrals, blue accent,
   green/blue/yellow/red status).
   ========================================================================== */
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
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Consolas, 'Liberation Mono', monospace;
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.125rem;
  --text-xl: 1.25rem;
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
  --color-neutral: #3730a3;  --color-neutral-soft: #eef2ff;

  /* Sidebar (dark) */
  --sidebar-bg: #0f172a;
  --sidebar-text: #cbd5e1;
  --sidebar-text-muted: #94a3b8;
  --sidebar-text-active: #ffffff;
  --sidebar-item-hover: rgba(255, 255, 255, 0.06);
  --sidebar-item-active: rgba(255, 255, 255, 0.10);
  --sidebar-border: rgba(255, 255, 255, 0.08);
  --sidebar-focus: rgba(147, 197, 253, 0.7);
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
  --mobile-topbar-height: 56px;
  --content-max-width: 1440px;
}

/* ==========================================================================
   Base
   ========================================================================== */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: var(--font-sans);
  background: var(--color-bg);
  color: var(--color-text);
  font-size: var(--text-sm);
  line-height: var(--leading-normal);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

:focus-visible {
  outline: 2px solid transparent;
  box-shadow: 0 0 0 3px var(--color-focus);
}

/* ==========================================================================
   App shell: sidebar | main
   ========================================================================== */
.app-shell {
  display: grid;
  grid-template-columns: auto 1fr;
  min-height: 100vh;
  background: var(--color-bg);
}

.app-main {
  min-width: 0;
  display: flex;
  flex-direction: column;
}

.main-content {
  flex: 1;
  width: 100%;
  max-width: var(--content-max-width);
  margin: 0 auto;
  padding: var(--space-8);
}

.mobile-topbar {
  display: none;
}

.sidebar-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.45);
  z-index: calc(var(--z-sidebar) - 1);
}

@media (max-width: 1023px) {
  .main-content {
    padding: var(--space-6);
  }
}

@media (max-width: 767px) {
  .app-shell {
    grid-template-columns: 1fr;
  }

  .mobile-topbar {
    display: flex;
    align-items: center;
    gap: var(--space-3);
    position: sticky;
    top: 0;
    z-index: var(--z-sticky);
    height: var(--mobile-topbar-height);
    padding: 0 var(--space-4);
    background: var(--color-surface);
    border-bottom: 1px solid var(--color-border);
  }

  .menu-button {
    width: var(--control-height);
    height: var(--control-height);
    display: grid;
    place-items: center;
    border: 0;
    background: transparent;
    color: var(--color-text);
    border-radius: var(--radius-md);
    cursor: pointer;
  }

  .menu-button:hover {
    background: var(--color-surface-muted);
  }

  .menu-button svg {
    width: 22px;
    height: 22px;
  }

  .mobile-brand {
    font-weight: var(--weight-semibold);
    font-size: var(--text-sm);
    color: var(--color-text);
  }

  .main-content {
    padding: var(--space-4);
  }
}

/* ==========================================================================
   Shared page components
   ========================================================================== */
.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  flex-wrap: wrap;
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}

.page-header h2 {
  font-size: var(--text-2xl);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
  line-height: var(--leading-tight);
  letter-spacing: -0.02em;
  margin-bottom: var(--space-1);
}

.page-header p {
  color: var(--color-text-muted);
  font-size: var(--text-sm);
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: var(--space-4);
  margin-bottom: var(--space-6);
}

.stat-card {
  background: var(--color-surface);
  padding: var(--space-5);
  border-radius: var(--radius-lg);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-xs);
  transition: border-color var(--transition), box-shadow var(--transition);
}

.stat-card:hover {
  border-color: var(--color-border-strong);
  box-shadow: var(--shadow-sm);
}

.stat-label {
  color: var(--color-text-muted);
  font-size: var(--text-xs);
  font-weight: var(--weight-medium);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-bottom: var(--space-2);
}

.stat-value {
  font-size: var(--text-3xl);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
  line-height: var(--leading-tight);
  letter-spacing: -0.02em;
}

.stat-card.warning .stat-value {
  color: var(--color-warning);
}

.stat-card.success .stat-value {
  color: var(--color-success);
}

.stat-card.danger .stat-value {
  color: var(--color-danger);
}

.stat-card.info .stat-value {
  color: var(--color-info);
}

.card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  padding: var(--space-6);
  border: 1px solid var(--color-border);
  box-shadow: var(--shadow-xs);
  margin-bottom: var(--space-6);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: var(--space-4);
  margin-bottom: var(--space-4);
  padding-bottom: var(--space-4);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  font-size: var(--text-lg);
  font-weight: var(--weight-semibold);
  color: var(--color-text);
  letter-spacing: -0.01em;
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: var(--text-sm);
}

thead {
  background: var(--color-surface-muted);
}

th {
  text-align: left;
  padding: var(--space-3) var(--space-4);
  font-weight: var(--weight-medium);
  color: var(--color-text-muted);
  font-size: var(--text-xs);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-bottom: 1px solid var(--color-border);
  white-space: nowrap;
}

td {
  padding: var(--space-3) var(--space-4);
  border-bottom: 1px solid var(--color-border);
  color: var(--color-text-secondary);
  font-size: var(--text-sm);
}

tbody tr {
  transition: background-color var(--transition);
}

tbody tr:hover {
  background: var(--color-surface-muted);
}

tbody tr:last-child td {
  border-bottom: 0;
}

.badge {
  display: inline-flex;
  align-items: center;
  padding: 2px var(--space-2);
  border-radius: var(--radius-full);
  font-size: var(--text-xs);
  font-weight: var(--weight-medium);
  line-height: var(--leading-normal);
  text-transform: capitalize;
  white-space: nowrap;
}

.badge.success,
.badge.increasing {
  background: var(--color-success-soft);
  color: var(--color-success);
}

.badge.warning,
.badge.medium {
  background: var(--color-warning-soft);
  color: var(--color-warning);
}

.badge.danger,
.badge.decreasing,
.badge.high {
  background: var(--color-danger-soft);
  color: var(--color-danger);
}

.badge.info,
.badge.low {
  background: var(--color-info-soft);
  color: var(--color-info);
}

.badge.stable {
  background: var(--color-neutral-soft);
  color: var(--color-neutral);
}

.loading {
  text-align: center;
  padding: var(--space-12);
  color: var(--color-text-muted);
  font-size: var(--text-sm);
}

.error {
  background: var(--color-danger-soft);
  border: 1px solid #fecaca;
  color: var(--color-danger);
  padding: var(--space-4);
  border-radius: var(--radius-md);
  margin: var(--space-4) 0;
  font-size: var(--text-sm);
}
</style>
