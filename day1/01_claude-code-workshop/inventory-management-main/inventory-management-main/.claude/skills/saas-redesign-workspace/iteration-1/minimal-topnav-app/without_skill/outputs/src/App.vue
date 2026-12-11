<template>
  <div class="shell" :class="{ 'nav-open': navOpen }">
    <aside class="sidebar" aria-label="Primary">
      <div class="sidebar-top">
        <div class="workspace">
          <span class="ws-logo" aria-hidden="true">T</span>
          <div class="ws-text">
            <span class="brand">Taskboard</span>
            <span class="ws-name">Workspace: Acme Team</span>
          </div>
        </div>

        <nav class="nav">
          <span class="nav-section">Menu</span>
          <router-link
            v-for="item in navItems"
            :key="item.to"
            :to="item.to"
            class="nav-link"
            @click="navOpen = false"
          >
            <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path v-for="(d, i) in item.icon" :key="i" :d="d" />
            </svg>
            <span>{{ item.label }}</span>
          </router-link>
        </nav>
      </div>

      <div class="sidebar-bottom">
        <UserMenu />
      </div>
    </aside>

    <div class="backdrop" @click="navOpen = false"></div>

    <div class="content">
      <header class="mobile-bar">
        <button class="icon-btn" aria-label="Open navigation" @click="navOpen = true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16" /></svg>
        </button>
        <span class="brand">Taskboard</span>
      </header>
      <main class="main">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import UserMenu from './components/UserMenu.vue'

const navOpen = ref(false)

const navItems = [
  { to: '/', label: 'Home', icon: ['M3 10.5 12 3l9 7.5', 'M5 9.5V21h14V9.5', 'M10 21v-6h4v6'] },
  { to: '/projects', label: 'Projects', icon: ['M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z'] },
  { to: '/settings', label: 'Settings', icon: ['M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z', 'M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z'] }
]
</script>

<style>
:root {
  /* Design tokens */
  --color-bg: #f8fafc;
  --color-surface: #ffffff;
  --color-sidebar: #f4f5f7;
  --color-border: #e2e8f0;
  --color-border-strong: #cbd5e1;
  --color-text: #0f172a;
  --color-text-muted: #64748b;
  --color-text-subtle: #94a3b8;
  --color-primary: #4f46e5;
  --color-primary-hover: #4338ca;
  --color-primary-soft: #eef2ff;
  --color-hover: #e9ebef;
  --color-success: #15803d;
  --color-success-bg: #dcfce7;
  --color-warning: #a16207;
  --color-warning-bg: #fef9c3;
  --color-neutral: #475569;
  --color-neutral-bg: #f1f5f9;

  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;

  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
  --shadow-md: 0 4px 16px rgba(15, 23, 42, 0.08), 0 1px 3px rgba(15, 23, 42, 0.06);

  --sidebar-width: 240px;
  --font-sans: 'Inter', ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
}

*, *::before, *::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: var(--font-sans);
  font-size: 14px;
  line-height: 1.5;
  background: var(--color-bg);
  color: var(--color-text);
  -webkit-font-smoothing: antialiased;
}

/* Layout shell */
.shell { display: flex; min-height: 100vh; }

.sidebar {
  position: fixed;
  inset: 0 auto 0 0;
  width: var(--sidebar-width);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: var(--color-sidebar);
  border-right: 1px solid var(--color-border);
  padding: var(--space-3);
  z-index: 30;
}

.workspace {
  display: flex;
  align-items: center;
  gap: var(--space-3);
  padding: var(--space-2);
  margin-bottom: var(--space-4);
}
.ws-logo {
  width: 32px; height: 32px; flex-shrink: 0;
  display: grid; place-items: center;
  border-radius: var(--radius-md);
  background: var(--color-primary);
  color: #fff;
  font-weight: 700;
}
.ws-text { display: flex; flex-direction: column; min-width: 0; }
.brand { font-weight: 600; font-size: 15px; letter-spacing: -0.01em; }
.ws-name { font-size: 12px; color: var(--color-text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.nav { display: flex; flex-direction: column; gap: 2px; }
.nav-section {
  font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--color-text-subtle);
  padding: var(--space-2) var(--space-3) var(--space-1);
}
.nav-link {
  display: flex; align-items: center; gap: var(--space-3);
  padding: 7px var(--space-3);
  border-radius: var(--radius-sm);
  color: var(--color-text-muted);
  text-decoration: none;
  font-weight: 500;
  transition: background 0.12s, color 0.12s;
}
.nav-link:hover { background: var(--color-hover); color: var(--color-text); }
.nav-link.router-link-exact-active { background: var(--color-surface); color: var(--color-text); box-shadow: var(--shadow-sm); }
.nav-link.router-link-exact-active .nav-icon { color: var(--color-primary); }
.nav-link:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 1px; }
.nav-icon { width: 18px; height: 18px; flex-shrink: 0; }

.sidebar-bottom { border-top: 1px solid var(--color-border); padding-top: var(--space-3); }

.content { flex: 1; min-width: 0; margin-left: var(--sidebar-width); }
.main { max-width: 1120px; margin: 0 auto; padding: var(--space-8); }

.mobile-bar { display: none; }
.backdrop { display: none; }

@media (max-width: 860px) {
  .sidebar { transform: translateX(-100%); transition: transform 0.2s ease; box-shadow: var(--shadow-md); }
  .nav-open .sidebar { transform: translateX(0); }
  .nav-open .backdrop { display: block; position: fixed; inset: 0; background: rgba(15, 23, 42, 0.3); z-index: 20; }
  .content { margin-left: 0; }
  .mobile-bar {
    display: flex; align-items: center; gap: var(--space-3);
    height: 56px; padding: 0 var(--space-4);
    background: var(--color-surface);
    border-bottom: 1px solid var(--color-border);
    position: sticky; top: 0; z-index: 10;
  }
  .main { padding: var(--space-5) var(--space-4); }
}

.icon-btn {
  display: grid; place-items: center;
  width: 36px; height: 36px;
  border: none; border-radius: var(--radius-sm);
  background: transparent; color: var(--color-text);
  cursor: pointer;
}
.icon-btn:hover { background: var(--color-hover); }

/* Shared page primitives */
h1 { font-size: 24px; font-weight: 600; letter-spacing: -0.02em; margin: 0 0 var(--space-6); }
h3 { font-size: 15px; font-weight: 600; margin: 0 0 var(--space-3); }

.panel {
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: var(--space-5);
  margin-bottom: var(--space-5);
  box-shadow: var(--shadow-sm);
}

table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 10px var(--space-3); border-bottom: 1px solid var(--color-border); font-size: 14px; }
th { font-size: 12px; font-weight: 500; color: var(--color-text-muted); text-transform: uppercase; letter-spacing: 0.04em; background: var(--color-bg); }
tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: #fafbfc; }

.btn {
  display: inline-flex; align-items: center; gap: var(--space-2);
  background: var(--color-primary);
  color: #fff;
  border: none;
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  font: inherit; font-weight: 500;
  cursor: pointer;
  box-shadow: var(--shadow-sm);
  transition: background 0.12s;
}
.btn:hover { background: var(--color-primary-hover); }
.btn:focus-visible { outline: 2px solid var(--color-primary); outline-offset: 2px; }
</style>
