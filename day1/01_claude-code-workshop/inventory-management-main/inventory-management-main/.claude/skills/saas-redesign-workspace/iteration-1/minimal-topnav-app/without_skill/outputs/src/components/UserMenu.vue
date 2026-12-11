<template>
  <div class="user-menu" ref="root">
    <button class="trigger" :aria-expanded="open" aria-haspopup="menu" @click="open = !open">
      <span class="avatar">JD</span>
      <span class="who">
        <span class="name">John Doe</span>
        <span class="role">Acme Team</span>
      </span>
      <svg class="chev" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m7 15 5-5 5 5" /></svg>
    </button>
    <div v-if="open" class="dropdown" role="menu">
      <a href="#" role="menuitem" @click.prevent="emitAction('profile')">Profile</a>
      <a href="#" role="menuitem" @click.prevent="emitAction('logout')">Log out</a>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
const open = ref(false)
const root = ref(null)
const emitAction = (a) => { open.value = false; console.log('user action', a) }

const onDocClick = (e) => { if (open.value && root.value && !root.value.contains(e.target)) open.value = false }
onMounted(() => document.addEventListener('click', onDocClick))
onBeforeUnmount(() => document.removeEventListener('click', onDocClick))
</script>

<style scoped>
.user-menu { position: relative; }
.trigger {
  width: 100%;
  display: flex; align-items: center; gap: var(--space-3);
  padding: var(--space-2);
  border: none; border-radius: var(--radius-sm);
  background: transparent;
  font: inherit; color: var(--color-text);
  text-align: left;
  cursor: pointer;
}
.trigger:hover { background: var(--color-hover); }
.avatar {
  width: 32px; height: 32px; flex-shrink: 0;
  display: grid; place-items: center;
  border-radius: 50%;
  background: var(--color-primary); color: #fff;
  font-size: 12px; font-weight: 600;
}
.who { display: flex; flex-direction: column; flex: 1; min-width: 0; line-height: 1.3; }
.name { font-weight: 500; font-size: 13px; }
.role { font-size: 12px; color: var(--color-text-muted); }
.chev { color: var(--color-text-subtle); }
.dropdown {
  position: absolute; bottom: 100%; left: 0; right: 0;
  margin-bottom: var(--space-2);
  padding: var(--space-1);
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-md);
}
.dropdown a {
  display: block;
  padding: 7px var(--space-3);
  border-radius: var(--radius-sm);
  color: var(--color-text);
  text-decoration: none;
}
.dropdown a:hover { background: var(--color-neutral-bg); }
</style>
