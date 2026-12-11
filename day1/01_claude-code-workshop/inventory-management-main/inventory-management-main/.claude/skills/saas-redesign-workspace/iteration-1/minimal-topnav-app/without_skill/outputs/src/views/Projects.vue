<template>
  <div>
    <div class="page-header">
      <h1>Projects</h1>
      <button class="btn" @click="add">New project</button>
    </div>
    <div class="panel table-panel">
      <table>
        <thead><tr><th>Name</th><th>Owner</th><th>Status</th></tr></thead>
        <tbody><tr v-for="p in projects" :key="p.id"><td class="name">{{ p.name }}</td><td>{{ p.owner }}</td><td><span :class="['tag', p.status]">{{ p.status }}</span></td></tr></tbody>
      </table>
    </div>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const projects = ref([
  { id: 1, name: 'Q1 Launch', owner: 'Sam', status: 'active' },
  { id: 2, name: 'API docs', owner: 'Lee', status: 'paused' },
  { id: 3, name: 'Mobile app', owner: 'Maria', status: 'done' }
])
let next = 4
const add = () => projects.value.push({ id: next++, name: 'Untitled ' + next, owner: 'You', status: 'active' })
</script>
<style scoped>
.page-header { display: flex; align-items: center; justify-content: space-between; gap: var(--space-4); margin-bottom: var(--space-6); }
.page-header h1 { margin: 0; }
.table-panel { padding: 0; overflow: hidden; }
.table-panel th:first-child, .table-panel td:first-child { padding-left: var(--space-5); }
.table-panel th:last-child, .table-panel td:last-child { padding-right: var(--space-5); }
.name { font-weight: 500; }
.tag { display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 12px; font-weight: 500; text-transform: capitalize; }
.tag.active { background: var(--color-success-bg); color: var(--color-success); }
.tag.paused { background: var(--color-warning-bg); color: var(--color-warning); }
.tag.done { background: var(--color-neutral-bg); color: var(--color-neutral); }
</style>
