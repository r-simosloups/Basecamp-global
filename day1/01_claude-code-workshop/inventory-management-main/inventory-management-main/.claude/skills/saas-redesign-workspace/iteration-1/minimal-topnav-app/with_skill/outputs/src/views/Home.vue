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
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: var(--space-4); margin-bottom: var(--space-6); }
.stats .panel { margin-bottom: 0; padding: var(--space-5); transition: border-color var(--transition), box-shadow var(--transition); }
.stats .panel:hover { border-color: var(--color-border-strong); box-shadow: var(--shadow-sm); }
.lbl { color: var(--color-text-muted); font-size: var(--text-xs); font-weight: var(--weight-medium); text-transform: uppercase; letter-spacing: 0.05em; }
.val { font-size: var(--text-3xl); font-weight: var(--weight-semibold); letter-spacing: -0.02em; line-height: var(--leading-tight); margin-top: var(--space-2); color: var(--color-text); }
p { margin: 0; padding: var(--space-3) 0; border-top: 1px solid var(--color-border); color: var(--color-text-secondary); }
h3 + p { border-top: 0; padding-top: 0; }
</style>
