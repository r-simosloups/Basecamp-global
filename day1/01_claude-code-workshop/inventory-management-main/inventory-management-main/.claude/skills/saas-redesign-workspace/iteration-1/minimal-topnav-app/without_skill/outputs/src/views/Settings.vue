<template>
  <div>
    <h1>Settings</h1>
    <div class="panel form">
      <label class="field">
        <span class="field-label">Workspace name</span>
        <input v-model="name" />
      </label>
      <label class="check"><input type="checkbox" v-model="emails" /> Email notifications</label>
      <div class="actions">
        <button class="btn" @click="saved = true">Save</button>
        <span v-if="saved" class="ok">Saved</span>
      </div>
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const name = ref('Acme Team'); const emails = ref(true); const saved = ref(false)
</script>
<style scoped>
.form { max-width: 560px; }
.field { display: flex; flex-direction: column; gap: var(--space-2); margin-bottom: var(--space-5); }
.field-label { font-size: 13px; font-weight: 500; color: var(--color-text); }
input:not([type]) {
  font: inherit;
  padding: 8px var(--space-3);
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-sm);
  background: var(--color-surface);
  color: var(--color-text);
  transition: border-color 0.12s, box-shadow 0.12s;
}
input:not([type]):focus { outline: none; border-color: var(--color-primary); box-shadow: 0 0 0 3px var(--color-primary-soft); }
.check { display: flex; align-items: center; gap: var(--space-2); font-size: 14px; margin-bottom: var(--space-5); cursor: pointer; }
.check input { width: 16px; height: 16px; accent-color: var(--color-primary); margin: 0; }
.actions { display: flex; align-items: center; gap: var(--space-3); padding-top: var(--space-4); border-top: 1px solid var(--color-border); }
.ok { color: var(--color-success); font-weight: 500; }
</style>
