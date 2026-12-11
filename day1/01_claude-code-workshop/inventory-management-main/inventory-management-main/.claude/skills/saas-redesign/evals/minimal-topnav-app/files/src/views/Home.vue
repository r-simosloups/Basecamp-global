<template>
  <div>
    <h1>Home</h1>
    <div class="stats">
      <div class="panel" v-for="s in stats" :key="s.label"><div class="lbl">{{ s.label }}</div><div class="val">{{ s.value }}</div></div>
    </div>
    <div class="panel"><h3>Recent activity</h3><p v-for="a in activity" :key="a">{{ a }}</p></div>
  </div>
</template>
<script setup>
const stats = [{ label: 'Open tasks', value: 42 }, { label: 'Due today', value: 7 }, { label: 'Completed this week', value: 19 }]
const activity = ['Maria closed "Fix login bug"', 'Sam created project "Q1 Launch"', 'Lee commented on "API docs"']
</script>
<style scoped>
.stats { display: flex; gap: 15px; }
.stats .panel { flex: 1; }
.lbl { color: #777; font-size: 13px; }
.val { font-size: 31px; font-weight: bold; margin-top: 5px; }
</style>
