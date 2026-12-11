<template>
  <div>
    <h1>Projects</h1>
    <div class="panel">
      <button class="btn" @click="add">New project</button>
      <table style="margin-top: 11px">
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
.tag { padding: 2px 7px; border-radius: 3px; font-size: 12px; }
.tag.active { background: #dff5e1; color: #1d7a2c; }
.tag.paused { background: #fff3cd; color: #8a6d00; }
.tag.done { background: #e5e7eb; color: #444; }
</style>
