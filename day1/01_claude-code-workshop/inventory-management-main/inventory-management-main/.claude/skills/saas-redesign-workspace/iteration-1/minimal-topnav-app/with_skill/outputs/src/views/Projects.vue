<template>
  <div>
    <h1>Projects</h1>
    <div class="panel">
      <button class="btn" @click="add">New project</button>
      <table style="margin-top: var(--space-4)">
        <thead><tr><th>Name</th><th>Owner</th><th>Status</th></tr></thead>
        <tbody><tr v-for="p in projects" :key="p.id"><td>{{ p.name }}</td><td>{{ p.owner }}</td><td><span :class="['tag', p.status]">{{ p.status }}</span></td></tr></tbody>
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
.tag { display: inline-flex; align-items: center; padding: 2px var(--space-2); border-radius: var(--radius-full); font-size: var(--text-xs); font-weight: var(--weight-medium); text-transform: capitalize; }
.tag.active { background: var(--color-success-soft); color: var(--color-success); }
.tag.paused { background: var(--color-warning-soft); color: var(--color-warning); }
.tag.done { background: var(--color-neutral-soft); color: var(--color-neutral); }
td:first-child { color: var(--color-text); font-weight: var(--weight-medium); }
</style>
