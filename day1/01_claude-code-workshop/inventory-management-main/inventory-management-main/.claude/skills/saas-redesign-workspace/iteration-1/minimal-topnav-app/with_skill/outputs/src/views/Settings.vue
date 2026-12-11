<template>
  <div>
    <h1>Settings</h1>
    <div class="panel">
      <label>Workspace name <input v-model="name" /></label>
      <label><input type="checkbox" v-model="emails" /> Email notifications</label>
      <button class="btn" @click="saved = true">Save</button>
      <span v-if="saved" class="ok">Saved</span>
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const name = ref('Acme Team'); const emails = ref(true); const saved = ref(false)
</script>
<style scoped>
label { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space-2); margin-bottom: var(--space-4); font-size: var(--text-sm); font-weight: var(--weight-medium); color: var(--color-text); }
input:not([type]) { margin-left: var(--space-2); width: 280px; max-width: 100%; font-weight: var(--weight-regular); }
.ok { margin-left: var(--space-3); color: var(--color-success); font-weight: var(--weight-medium); }
</style>
