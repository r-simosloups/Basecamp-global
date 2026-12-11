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
label { display: block; margin-bottom: 11px; font-size: 14px; }
input:not([type]) { margin-left: 8px; padding: 5px; border: 1px solid #ccc; }
.ok { margin-left: 10px; color: #1d7a2c; }
</style>
