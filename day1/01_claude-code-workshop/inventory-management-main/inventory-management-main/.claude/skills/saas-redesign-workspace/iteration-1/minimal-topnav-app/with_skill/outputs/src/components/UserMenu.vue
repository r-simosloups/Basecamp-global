<template>
  <div class="user-menu" :class="[`placement-${placement}`, { compact }]">
    <button
      type="button"
      class="avatar"
      aria-label="Account menu"
      aria-haspopup="menu"
      :aria-expanded="open"
      @click="open = !open"
    >JD</button>
    <div v-if="open" class="dropdown" role="menu">
      <a href="#" role="menuitem" @click.prevent="emitAction('profile')">Profile</a>
      <a href="#" role="menuitem" @click.prevent="emitAction('logout')">Log out</a>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
defineProps({
  // 'bottom' opens below the trigger (header use); 'top' opens upward (sidebar footer)
  placement: { type: String, default: 'bottom' },
  // collapsed sidebar rail: open to the right so the menu is not clipped
  compact: { type: Boolean, default: false }
})
const open = ref(false)
const emitAction = (a) => { open.value = false; console.log('user action', a) }
</script>

<style scoped>
.user-menu { position: relative; }
.avatar {
  width: 32px; height: 32px; padding: 0; border-radius: var(--radius-full); border: none;
  background: var(--color-primary); color: #fff; cursor: pointer;
  font-size: var(--text-xs); font-weight: var(--weight-semibold);
  transition: background var(--transition);
}
.avatar:hover { background: var(--color-primary-hover); }
.dropdown {
  position: absolute; right: 0; top: 100%; margin-top: var(--space-2);
  min-width: 160px; padding: var(--space-1);
  background: var(--color-surface); border: 1px solid var(--color-border);
  border-radius: var(--radius-md); box-shadow: var(--shadow-md);
  z-index: var(--z-dropdown);
}
.placement-top .dropdown { top: auto; bottom: 100%; left: 0; right: auto; margin-top: 0; margin-bottom: var(--space-2); }
.placement-top.compact .dropdown { bottom: 0; left: 100%; margin: 0 0 0 var(--space-3); }
.dropdown a {
  display: block; padding: var(--space-2) var(--space-3); border-radius: var(--radius-sm);
  color: var(--color-text); text-decoration: none; font-size: var(--text-sm);
}
.dropdown a:hover { background: var(--color-surface-muted); }
</style>
