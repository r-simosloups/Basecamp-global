<template>
  <div>
    <header class="topbar">
      <span class="brand">Taskboard</span>
      <nav>
        <router-link to="/">Home</router-link>
        <router-link to="/projects">Projects</router-link>
        <router-link to="/settings">Settings</router-link>
      </nav>
      <UserMenu />
    </header>
    <div class="subheader">Workspace: Acme Team</div>
    <main>
      <router-view />
    </main>
  </div>
</template>

<script setup>
import UserMenu from './components/UserMenu.vue'
</script>

<style>
body { margin: 0; font-family: Arial, sans-serif; background: #fafafa; color: #222; }
.topbar { height: 64px; display: flex; align-items: center; gap: 30px; padding: 0 22px; background: #fff; border-bottom: 1px solid #ddd; position: sticky; top: 0; z-index: 10; }
.brand { font-weight: bold; font-size: 21px; }
.topbar nav { display: flex; gap: 14px; flex: 1; }
.topbar nav a { color: #555; text-decoration: none; padding: 7px 11px; }
.topbar nav a.router-link-exact-active { color: #0b5fff; border-bottom: 2px solid #0b5fff; }
.subheader { position: sticky; top: 64px; background: #eef2f7; padding: 9px 22px; font-size: 13px; color: #444; z-index: 9; }
main { padding: 18px 26px; }
.panel { background: #fff; border: 1px solid #ddd; border-radius: 3px; padding: 15px; margin-bottom: 17px; }
h1 { font-size: 27px; margin: 0 0 13px; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 6px 9px; border-bottom: 1px solid #eee; font-size: 14px; }
.btn { background: #0b5fff; color: #fff; border: none; padding: 7px 13px; border-radius: 3px; cursor: pointer; }
</style>
